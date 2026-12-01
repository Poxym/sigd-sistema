"""Sesión del usuario, módulos a los que tiene acceso, acceso por correo y códigos de activación y recuperación."""
import math
import re
import secrets
from dataclasses import dataclass
from datetime import date, datetime
from typing import Callable

from django.conf import settings
from django.contrib.auth.hashers import check_password, make_password
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.utils import timezone
from django.utils.crypto import constant_time_compare, salted_hmac

from .correo import redactar_codigo
from .dominio_acceso import (
    DURACION_CODIGO,
    ESPERA_REENVIO,
    INTENTOS_MAXIMOS,
    LONGITUD_CODIGO,
    REENVIOS_MAXIMOS,
    CodigoExpirado,
    CodigoIncorrecto,
    ContrasenaInvalida,
    CredencialesInvalidas,
    DesafioEmitido,
    DesafioInvalido,
    IntentosAgotados,
    Proposito,
    ReenvioNoPermitido,
)
from .models import DesafioVerificacion, Usuario
from .repositorios import (
    RepositorioDesafios,
    RepositorioDesafiosDjango,
    RepositorioUsuarios,
    RepositorioUsuariosDjango,
)

# Qué módulos ve cada rol. Tomado de las cuentas del prototipo v17 (USERS/mods).
# PENDIENTE: confirmar códigos de rol con el cliente (enum AccionPermiso «por definir»).
MODULOS_POR_ROL = {
    "DOCENTE": ["plan", "informe"],
    "JEFE_CARRERA": ["plan", "informe", "reportes"],
    "VICERRECTORIA": ["reportes"],
    "RECTORIA": ["reportes"],
    "SECRETARIA_ACADEMICA": ["reportes"],
    "REPRESENTANTE_INSTITUCIONAL": ["reportes"],
    "ADMINISTRADOR": ["admin"],
}
ORDEN_MODULOS = ["admin", "plan", "informe", "reportes"]


@dataclass
class PerfilSesion:
    id: str
    nombre: str
    correo: str
    numero_empleado: str
    roles: list[str]
    modulos: list[str]


class ServicioSesion:
    def __init__(self, usuarios: RepositorioUsuarios):
        self.usuarios = usuarios

    def perfil(self, usuario, hoy: date | None = None) -> PerfilSesion:
        roles = self.usuarios.codigos_de_rol_vigentes(usuario.id, hoy or date.today())
        modulos = {m for r in roles for m in MODULOS_POR_ROL.get(r, [])}
        return PerfilSesion(
            id=usuario.id,
            nombre=usuario.nombre_completo(),
            correo=usuario.correo,
            numero_empleado=usuario.numero_empleado,
            roles=roles,
            modulos=[m for m in ORDEN_MODULOS if m in modulos],
        )


# ---------------------------------------------------------------- acceso por correo con código


def generar_codigo_seguro() -> str:
    """Código numérico de 6 dígitos con ``secrets`` (no ``random``)."""
    return f"{secrets.randbelow(10**LONGITUD_CODIGO):0{LONGITUD_CODIGO}d}"


def enmascarar_correo(correo: str) -> str:
    """``ana.ramirez@unistmo.example`` → ``an***@unistmo.example``."""
    local, arroba, dominio = correo.partition("@")
    if not arroba:
        return "***"
    return f"{local[:2] if len(local) > 2 else local[:1]}***@{dominio}"


def hash_codigo(desafio_id: str, codigo: str) -> str:
    """HMAC-SHA256 con SECRET_KEY, «salado» con el id del desafío (mismo código ≠ mismo hash)."""
    return salted_hmac(_SAL_CODIGO, f"{desafio_id}:{codigo}", algorithm="sha256").hexdigest()


_SAL_CODIGO = "sigd.identidad.codigo_verificacion"
_FORMATO_CODIGO = re.compile(rf"^\d{{{LONGITUD_CODIGO}}}$")

MSJ_CREDENCIALES = "Correo o contraseña incorrectos."
MSJ_DESAFIO_INVALIDO = "La verificación ya no es válida. Vuelve a empezar."
MSJ_EXPIRADO = "El código venció. Pide uno nuevo."
MSJ_AGOTADOS = f"Agotaste los {INTENTOS_MAXIMOS} intentos. Vuelve a empezar para recibir un código nuevo."


class ServicioAcceso:
    """Acceso por correo + contraseña, y códigos por correo para activar la cuenta y para
    recuperar la contraseña.

    Reglas: docs/LOGIN_CONTRATO.md. Lo externo llega por constructor para poder probarlo:
    repositorios, reloj (``datetime`` con zona) y generador de códigos. El correo sale con
    ``send_mail`` (en pruebas queda en ``django.core.mail.outbox``).
    """

    def __init__(
        self,
        usuarios: RepositorioUsuarios,
        desafios: RepositorioDesafios,
        reloj: Callable[[], datetime] = timezone.now,
        generar_codigo: Callable[[], str] = generar_codigo_seguro,
    ):
        self.usuarios = usuarios
        self.desafios = desafios
        self.reloj = reloj
        self.generar_codigo = generar_codigo

    # ------------------------------------------------------------ casos de uso

    def iniciar_acceso(self, correo: str, password: str) -> Usuario:
        """Correo + contraseña correctos → el usuario (la API inicia la sesión). Sin código.

        Una cuenta sin activar no tiene contraseña utilizable: aquí responde como credenciales
        incorrectas (se activa en «Activar mi cuenta»).
        """
        correo = _normalizar(correo)
        usuario = self.usuarios.buscar_por_correo_activo(correo) if correo else None
        if usuario is None:
            make_password(password)  # mismo tiempo de respuesta exista o no la cuenta
            raise CredencialesInvalidas(MSJ_CREDENCIALES)
        if not check_password(password, usuario.password):
            raise CredencialesInvalidas(MSJ_CREDENCIALES)
        return usuario

    def reenviar_codigo(self, desafio_id: str) -> DesafioEmitido:
        ahora = self.reloj()
        desafio = self._abierto(desafio_id)
        if desafio.bloqueado or desafio.intentos_restantes <= 0:
            raise IntentosAgotados(MSJ_AGOTADOS)
        if desafio.reenvios_restantes <= 0:
            raise ReenvioNoPermitido(
                "Ya no puedes pedir más códigos para esta solicitud. Vuelve a empezar.", segundos=0
            )
        disponible = desafio.enviado_en + ESPERA_REENVIO
        if ahora < disponible:
            segundos = math.ceil((disponible - ahora).total_seconds())
            raise ReenvioNoPermitido(f"Espera {segundos} segundos para pedir otro código.", segundos=segundos)

        usuario = self.usuarios.buscar(desafio.usuario_id) if desafio.usuario_id else None
        desafio.reenvios_restantes -= 1
        codigo = self._preparar(desafio, ahora, usuario)
        self.desafios.guardar(desafio)
        self._enviar(desafio, usuario, codigo)
        return self._emitido(desafio)

    def solicitar_recuperacion(self, correo: str) -> DesafioEmitido:
        correo = _normalizar(correo)
        usuario = self.usuarios.buscar_por_correo_activo(correo) if correo else None
        # Sin cuenta: desafío «vacío» con la misma respuesta y sin correo (no revela qué cuentas existen).
        return self._emitir(Proposito.RECUPERACION, correo, usuario)

    def solicitar_activacion(self, correo: str) -> DesafioEmitido:
        """Activar cuenta, paso 1: la persona escribe su correo y, si la cuenta fue dada de alta y
        todavía no tiene contraseña, le llega un código.

        Responde igual si la cuenta no existe, si ya está activada o si está dada de baja (desafío
        «vacío», sin correo): no revela qué cuentas existen ni cuáles faltan por activar.
        """
        correo = _normalizar(correo)
        usuario = self.usuarios.buscar_por_correo_activo(correo) if correo else None
        if usuario is not None and usuario.has_usable_password():
            usuario = None  # ya activada: para entrar se usa el acceso o «¿Olvidaste tu contraseña?»
        return self._emitir(Proposito.ACTIVACION, correo, usuario)

    def activar_cuenta(self, desafio_id: str, codigo: str, password: str) -> None:
        """Activar cuenta, paso 2: código del correo + contraseña nueva. No inicia sesión: después
        la persona entra con su correo y la contraseña que creó."""
        self._cambiar_contrasena(desafio_id, codigo, password, Proposito.ACTIVACION)

    def restablecer_contrasena(self, desafio_id: str, codigo: str, password_nueva: str) -> None:
        self._cambiar_contrasena(desafio_id, codigo, password_nueva, Proposito.RECUPERACION)

    # ------------------------------------------------------------ internos

    def _cambiar_contrasena(self, desafio_id: str, codigo: str, password_nueva: str, proposito: str) -> None:
        """Código correcto + contraseña válida → guarda la contraseña (activación o recuperación)."""
        desafio = self._comprobar_codigo(desafio_id, codigo, proposito)
        usuario = self.usuarios.buscar(desafio.usuario_id)
        if usuario is None or not usuario.is_active:
            raise DesafioInvalido(MSJ_DESAFIO_INVALIDO)
        if proposito == Proposito.ACTIVACION and usuario.has_usable_password():
            raise DesafioInvalido(MSJ_DESAFIO_INVALIDO)  # alguien la activó (o recuperó) mientras tanto
        # Se valida antes de gastar el desafío: con una contraseña débil el código sigue sirviendo.
        try:
            validate_password(password_nueva, user=usuario)
        except ValidationError as e:
            raise ContrasenaInvalida("La contraseña nueva no cumple los requisitos.", mensajes=list(e.messages))
        ahora = self.reloj()
        if not self.desafios.marcar_usado(desafio.id, ahora):
            raise DesafioInvalido(MSJ_DESAFIO_INVALIDO)
        self.usuarios.guardar_contrasena(usuario, password_nueva)
        # Cualquier otro código pendiente (activación o recuperación) deja de servir.
        self.desafios.invalidar_abiertos(usuario.id, ahora)

    def _emitir(self, proposito: str, correo: str, usuario: Usuario | None) -> DesafioEmitido:
        ahora = self.reloj()
        if usuario is not None:
            self.desafios.invalidar_abiertos(usuario.id, ahora, proposito)
        desafio = DesafioVerificacion(
            usuario_id=usuario.id if usuario else None,
            proposito=proposito,
            correo=correo,
            creado_en=ahora,
            reenvios_restantes=REENVIOS_MAXIMOS,
        )
        codigo = self._preparar(desafio, ahora, usuario)
        self.desafios.guardar(desafio)
        self._enviar(desafio, usuario, codigo)
        return self._emitido(desafio)

    def _preparar(self, desafio: DesafioVerificacion, ahora: datetime, usuario: Usuario | None) -> str:
        """Código nuevo: reinicia vencimiento e intentos. Devuelve el código en claro (solo para el correo)."""
        codigo = self.generar_codigo()
        # Un desafío sin usuario guarda un hash vacío: ninguna comparación puede coincidir.
        desafio.codigo_hash = hash_codigo(desafio.id, codigo) if usuario is not None else ""
        desafio.enviado_en = ahora
        desafio.expira_en = ahora + DURACION_CODIGO
        desafio.intentos_restantes = INTENTOS_MAXIMOS
        desafio.bloqueado = False
        return codigo

    def _enviar(self, desafio: DesafioVerificacion, usuario: Usuario | None, codigo: str) -> None:
        if usuario is None:
            return
        asunto, cuerpo = redactar_codigo(desafio.proposito, codigo, usuario.nombres)
        # Si el correo no sale, que se note: el usuario no recibiría su código.
        send_mail(asunto, cuerpo, settings.DEFAULT_FROM_EMAIL, [usuario.correo])

    def _abierto(self, desafio_id: str, proposito: str | None = None) -> DesafioVerificacion:
        desafio = self.desafios.buscar(str(desafio_id or ""))
        if desafio is None or desafio.usado_en is not None or (proposito and desafio.proposito != proposito):
            raise DesafioInvalido(MSJ_DESAFIO_INVALIDO)
        return desafio

    def _comprobar_codigo(self, desafio_id: str, codigo: str, proposito: str) -> DesafioVerificacion:
        desafio = self._abierto(desafio_id, proposito)
        if desafio.bloqueado or desafio.intentos_restantes <= 0:
            raise IntentosAgotados(MSJ_AGOTADOS)
        if self.reloj() >= desafio.expira_en:
            raise CodigoExpirado(MSJ_EXPIRADO)
        codigo = (codigo or "").strip()
        correcto = (
            bool(desafio.codigo_hash)
            and _FORMATO_CODIGO.match(codigo) is not None
            and constant_time_compare(hash_codigo(desafio.id, codigo), desafio.codigo_hash)
        )
        if not correcto:
            restantes = self.desafios.consumir_intento(desafio.id)
            if restantes <= 0:
                raise IntentosAgotados(MSJ_AGOTADOS)
            raise CodigoIncorrecto(
                f"El código no es correcto. Te {'queda' if restantes == 1 else 'quedan'} "
                f"{restantes} {'intento' if restantes == 1 else 'intentos'}.",
                intentos_restantes=restantes,
            )
        return desafio

    @staticmethod
    def _emitido(desafio: DesafioVerificacion) -> DesafioEmitido:
        return DesafioEmitido(
            desafio_id=desafio.id,
            proposito=str(desafio.proposito),
            correo_enmascarado=enmascarar_correo(desafio.correo),
            expira_en=desafio.expira_en,
            intentos_restantes=desafio.intentos_restantes,
            reenviar_desde=desafio.enviado_en + ESPERA_REENVIO,
            reenvios_restantes=desafio.reenvios_restantes,
        )


def _normalizar(correo: str) -> str:
    return (correo or "").strip().lower()


def crear_servicio_acceso() -> ServicioAcceso:
    """Fábrica con los repositorios Django."""
    return ServicioAcceso(RepositorioUsuariosDjango(), RepositorioDesafiosDjango())
