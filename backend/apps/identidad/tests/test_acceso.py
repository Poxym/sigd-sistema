"""Acceso por correo con código de verificación y recuperación de contraseña (docs/LOGIN_CONTRATO.md)."""
from datetime import datetime, timedelta, timezone as tz

from django.contrib.auth.hashers import make_password
from django.test import SimpleTestCase, TestCase, override_settings

from ..correo import EnviadorCorreoMemoria
from ..dominio_acceso import (
    CodigoExpirado,
    CodigoIncorrecto,
    ContrasenaInvalida,
    CredencialesInvalidas,
    DesafioInvalido,
    IntentosAgotados,
    Proposito,
    ReenvioNoPermitido,
)
from ..models import DesafioVerificacion, Usuario
from ..repositorios import (
    RepositorioDesafiosDjango,
    RepositorioDesafiosMemoria,
    RepositorioUsuariosDjango,
    RepositorioUsuariosMemoria,
)
from ..servicios import ServicioAcceso, enmascarar_correo

CLAVE = "Unistmo#2026"
VALIDADORES = [
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator", "OPTIONS": {"min_length": 10}},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


class Reloj:
    """Reloj controlable: ``avanzar(segundos=…)``."""

    def __init__(self):
        self.ahora = datetime(2026, 11, 30, 18, 0, tzinfo=tz.utc)

    def __call__(self):
        return self.ahora

    def avanzar(self, **delta):
        self.ahora += timedelta(**delta)


class Codigos:
    """Generador predecible: 111111, 222222, …"""

    def __init__(self):
        self.n = 0

    def __call__(self):
        self.n += 1
        return str(self.n % 10) * 6

    @property
    def ultimo(self):
        return str(self.n % 10) * 6


class ServicioAccesoTest(SimpleTestCase):
    """Reglas del servicio con repositorios y correo en memoria: sin base de datos."""

    def setUp(self):
        self.ana = Usuario(id="u1", correo="ana.ramirez@unistmo.example", nombres="Ana", numero_empleado="209")
        self.ana.password = make_password(CLAVE)
        inactivo = Usuario(id="u2", correo="baja@unistmo.example", nombres="Baja", numero_empleado="300", is_active=False)
        inactivo.password = make_password(CLAVE)
        self.usuarios = RepositorioUsuariosMemoria([self.ana, inactivo])
        self.desafios = RepositorioDesafiosMemoria()
        self.correo = EnviadorCorreoMemoria()
        self.reloj = Reloj()
        self.codigos = Codigos()
        self.s = ServicioAcceso(self.usuarios, self.desafios, self.correo, reloj=self.reloj, generar_codigo=self.codigos)

    def _acceso(self):
        return self.s.iniciar_acceso("Ana.Ramirez@unistmo.example ", CLAVE)

    # ---- iniciar

    def test_iniciar_acceso_envia_codigo_y_devuelve_desafio(self):
        d = self._acceso()
        self.assertEqual(d.proposito, "ACCESO")
        self.assertEqual(d.correo_enmascarado, "an***@unistmo.example")
        self.assertEqual(d.intentos_restantes, 3)
        self.assertEqual(d.reenvios_restantes, 3)
        self.assertEqual(d.expira_en, self.reloj.ahora + timedelta(minutes=15))
        self.assertEqual(d.reenviar_desde, self.reloj.ahora + timedelta(seconds=60))
        [m] = self.correo.enviados
        self.assertEqual(m.destinatario, "ana.ramirez@unistmo.example")
        self.assertEqual(m.asunto, "SIGD · Tu código de verificación")
        self.assertIn("111111", m.cuerpo)
        self.assertIn("15 minutos", m.cuerpo)
        self.assertIn("Si no fuiste tú, ignora este mensaje", m.cuerpo)

    def test_credenciales_invalidas_con_mensaje_unico(self):
        mensajes = set()
        for correo, clave in [
            ("nadie@unistmo.example", CLAVE),  # no existe
            ("baja@unistmo.example", CLAVE),  # inactiva
            ("ana.ramirez@unistmo.example", "otra"),  # contraseña incorrecta
        ]:
            with self.assertRaises(CredencialesInvalidas) as e:
                self.s.iniciar_acceso(correo, clave)
            mensajes.add(e.exception.mensaje)
        self.assertEqual(len(mensajes), 1)
        self.assertEqual(self.correo.enviados, [])

    def test_codigo_no_se_guarda_en_claro(self):
        d = self._acceso()
        guardado = self.desafios.obtener(d.desafio_id)
        self.assertNotIn("111111", guardado.codigo_hash)
        self.assertEqual(len(guardado.codigo_hash), 64)  # HMAC-SHA256 en hexadecimal

    def test_nuevo_acceso_invalida_el_anterior(self):
        viejo = self._acceso()
        self._acceso()
        with self.assertRaises(DesafioInvalido):
            self.s.verificar_acceso(viejo.desafio_id, "111111")

    # ---- verificar

    def test_codigo_correcto_devuelve_usuario_y_gasta_el_desafio(self):
        d = self._acceso()
        self.assertEqual(self.s.verificar_acceso(d.desafio_id, "111111").id, "u1")
        with self.assertRaises(DesafioInvalido):
            self.s.verificar_acceso(d.desafio_id, "111111")

    def test_codigo_incorrecto_baja_intentos(self):
        d = self._acceso()
        with self.assertRaises(CodigoIncorrecto) as e:
            self.s.verificar_acceso(d.desafio_id, "000000")
        self.assertEqual(e.exception.detalle, {"intentos_restantes": 2})
        with self.assertRaises(CodigoIncorrecto) as e:
            self.s.verificar_acceso(d.desafio_id, "12")  # formato inválido también cuenta
        self.assertEqual(e.exception.detalle["intentos_restantes"], 1)
        self.assertEqual(self.s.verificar_acceso(d.desafio_id, "111111").id, "u1")

    def test_tres_errores_bloquean(self):
        d = self._acceso()
        for _ in range(2):
            with self.assertRaises(CodigoIncorrecto):
                self.s.verificar_acceso(d.desafio_id, "000000")
        with self.assertRaises(IntentosAgotados):
            self.s.verificar_acceso(d.desafio_id, "000000")
        with self.assertRaises(IntentosAgotados):  # ni con el correcto
            self.s.verificar_acceso(d.desafio_id, "111111")
        with self.assertRaises(IntentosAgotados):  # ni reenviando
            self.reloj.avanzar(seconds=61)
            self.s.reenviar_codigo(d.desafio_id)

    def test_expira_a_los_15_minutos(self):
        d = self._acceso()
        self.reloj.avanzar(minutes=14, seconds=59)
        self.assertEqual(self.s.verificar_acceso(d.desafio_id, "111111").id, "u1")
        d = self._acceso()
        self.reloj.avanzar(minutes=15)
        with self.assertRaises(CodigoExpirado):
            self.s.verificar_acceso(d.desafio_id, self.codigos.ultimo)

    def test_desafio_inexistente_o_de_otro_proposito(self):
        with self.assertRaises(DesafioInvalido):
            self.s.verificar_acceso("no-existe", "111111")
        r = self.s.solicitar_recuperacion("ana.ramirez@unistmo.example")
        with self.assertRaises(DesafioInvalido):
            self.s.verificar_acceso(r.desafio_id, "111111")
        a = self._acceso()
        with self.assertRaises(DesafioInvalido):
            self.s.restablecer_contrasena(a.desafio_id, self.codigos.ultimo, "OtraClave#2027larga")

    # ---- reenviar

    def test_reenvio_espera_60_segundos(self):
        d = self._acceso()
        self.reloj.avanzar(seconds=20)
        with self.assertRaises(ReenvioNoPermitido) as e:
            self.s.reenviar_codigo(d.desafio_id)
        self.assertEqual(e.exception.detalle, {"segundos": 40})
        self.reloj.avanzar(seconds=40)
        r = self.s.reenviar_codigo(d.desafio_id)
        self.assertEqual(r.reenvios_restantes, 2)
        self.assertEqual(len(self.correo.enviados), 2)
        self.assertIn("222222", self.correo.enviados[-1].cuerpo)

    def test_reenvio_cambia_codigo_y_reinicia_intentos_y_vencimiento(self):
        d = self._acceso()
        with self.assertRaises(CodigoIncorrecto):
            self.s.verificar_acceso(d.desafio_id, "000000")
        self.reloj.avanzar(minutes=14)
        r = self.s.reenviar_codigo(d.desafio_id)
        self.assertEqual(r.intentos_restantes, 3)
        self.assertEqual(r.expira_en, self.reloj.ahora + timedelta(minutes=15))
        self.assertEqual(r.reenviar_desde, self.reloj.ahora + timedelta(seconds=60))
        self.reloj.avanzar(minutes=10)  # el primer código ya habría vencido
        with self.assertRaises(CodigoIncorrecto):
            self.s.verificar_acceso(d.desafio_id, "111111")  # el código anterior ya no sirve
        self.assertEqual(self.s.verificar_acceso(d.desafio_id, "222222").id, "u1")

    def test_maximo_tres_reenvios(self):
        d = self._acceso()
        for _ in range(3):
            self.reloj.avanzar(seconds=60)
            self.s.reenviar_codigo(d.desafio_id)
        self.reloj.avanzar(seconds=60)
        with self.assertRaises(ReenvioNoPermitido) as e:
            self.s.reenviar_codigo(d.desafio_id)
        self.assertEqual(e.exception.detalle, {"segundos": 0})

    # ---- recuperación

    def test_recuperacion_misma_respuesta_exista_o_no(self):
        si = self.s.solicitar_recuperacion("ana.ramirez@unistmo.example")
        no = self.s.solicitar_recuperacion("nadie@unistmo.example")
        self.assertEqual(si.proposito, no.proposito)
        self.assertEqual((si.intentos_restantes, si.reenvios_restantes), (no.intentos_restantes, no.reenvios_restantes))
        self.assertEqual((si.expira_en, si.reenviar_desde), (no.expira_en, no.reenviar_desde))
        self.assertEqual(no.correo_enmascarado, "na***@unistmo.example")
        [m] = self.correo.enviados  # solo al correo que existe
        self.assertEqual(m.asunto, "SIGD · Recupera tu contraseña")
        # El desafío vacío nunca acepta un código, ni el que «se habría» generado.
        for codigo in ("111111", "222222"):
            with self.assertRaises(CodigoIncorrecto):
                self.s.restablecer_contrasena(no.desafio_id, codigo, "OtraClave#2027larga")
        # Y se puede «reenviar» igual que uno real, sin enviar nada.
        self.reloj.avanzar(seconds=60)
        self.assertEqual(self.s.reenviar_codigo(no.desafio_id).reenvios_restantes, 2)
        self.assertEqual(len(self.correo.enviados), 1)

    @override_settings(AUTH_PASSWORD_VALIDATORS=VALIDADORES)
    def test_restablecer_con_contrasena_debil(self):
        r = self.s.solicitar_recuperacion("ana.ramirez@unistmo.example")
        with self.assertRaises(ContrasenaInvalida) as e:
            self.s.restablecer_contrasena(r.desafio_id, "111111", "12345")
        self.assertTrue(e.exception.detalle["mensajes"])
        # El código sigue sirviendo y la contraseña no cambió.
        self.assertTrue(self.ana.check_password(CLAVE))
        self.s.restablecer_contrasena(r.desafio_id, "111111", "OtraClave#2027larga")

    @override_settings(AUTH_PASSWORD_VALIDATORS=VALIDADORES)
    def test_restablecer_correcto(self):
        acceso = self._acceso()  # pendiente: debe dejar de servir tras el cambio
        r = self.s.solicitar_recuperacion("ana.ramirez@unistmo.example")
        self.s.restablecer_contrasena(r.desafio_id, self.codigos.ultimo, "OtraClave#2027larga")
        ana = self.usuarios.obtener("u1")
        self.assertTrue(ana.check_password("OtraClave#2027larga"))
        self.assertFalse(ana.check_password(CLAVE))
        with self.assertRaises(DesafioInvalido):
            self.s.restablecer_contrasena(r.desafio_id, self.codigos.ultimo, "OtraClave#2028larga")
        with self.assertRaises(DesafioInvalido):
            self.s.verificar_acceso(acceso.desafio_id, "111111")
        # Entra con la nueva.
        self.assertEqual(self.s.iniciar_acceso("ana.ramirez@unistmo.example", "OtraClave#2027larga").proposito, "ACCESO")

    def test_enmascarar(self):
        self.assertEqual(enmascarar_correo("ana@unistmo.example"), "an***@unistmo.example")
        self.assertEqual(enmascarar_correo("al@x.mx"), "a***@x.mx")
        self.assertEqual(enmascarar_correo("sin-arroba"), "***")


class ServicioAccesoDjangoTest(TestCase):
    """El mismo flujo contra la base de datos (repositorios Django)."""

    def setUp(self):
        self.ana = Usuario.objects.create_user(
            "ana.ramirez@unistmo.example", CLAVE, numero_empleado="209", nombres="Ana", primer_apellido="Ramírez"
        )
        self.correo = EnviadorCorreoMemoria()
        self.reloj = Reloj()
        self.codigos = Codigos()
        self.s = ServicioAcceso(
            RepositorioUsuariosDjango(), RepositorioDesafiosDjango(), self.correo, reloj=self.reloj, generar_codigo=self.codigos
        )

    def test_acceso_bloqueo_y_verificacion(self):
        d = self.s.iniciar_acceso("ANA.RAMIREZ@unistmo.example", CLAVE)
        fila = DesafioVerificacion.objects.get(pk=d.desafio_id)
        self.assertEqual((fila.usuario_id, fila.proposito), (self.ana.id, Proposito.ACCESO))
        self.assertNotEqual(fila.codigo_hash, "111111")
        for esperados in (2, 1):
            with self.assertRaises(CodigoIncorrecto) as e:
                self.s.verificar_acceso(d.desafio_id, "000000")
            self.assertEqual(e.exception.detalle["intentos_restantes"], esperados)
        with self.assertRaises(IntentosAgotados):
            self.s.verificar_acceso(d.desafio_id, "000000")
        self.assertTrue(DesafioVerificacion.objects.get(pk=d.desafio_id).bloqueado)

        d = self.s.iniciar_acceso("ana.ramirez@unistmo.example", CLAVE)
        self.assertEqual(self.s.verificar_acceso(d.desafio_id, self.codigos.ultimo), self.ana)
        self.assertIsNotNone(DesafioVerificacion.objects.get(pk=d.desafio_id).usado_en)

    def test_recuperacion_y_reenvio(self):
        vacio = self.s.solicitar_recuperacion("nadie@unistmo.example")
        self.assertIsNone(DesafioVerificacion.objects.get(pk=vacio.desafio_id).usuario_id)
        r = self.s.solicitar_recuperacion("ana.ramirez@unistmo.example")
        self.reloj.avanzar(seconds=60)
        r = self.s.reenviar_codigo(r.desafio_id)
        self.assertEqual(r.reenvios_restantes, 2)
        self.s.restablecer_contrasena(r.desafio_id, self.codigos.ultimo, "OtraClave#2027larga")
        self.ana.refresh_from_db()
        self.assertTrue(self.ana.check_password("OtraClave#2027larga"))
        self.assertEqual(len(self.correo.enviados), 2)
