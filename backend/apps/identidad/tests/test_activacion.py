"""Activar cuenta: la persona elige su contraseña y confirma su correo con un código (docs/LOGIN_CONTRATO.md)."""
from datetime import date

from django.contrib.auth.hashers import make_password
from django.core import mail
from django.core.cache import cache
from django.test import SimpleTestCase, TestCase, override_settings
from django.urls import reverse
from rest_framework.test import APIClient

from ..dominio_acceso import (
    CodigoIncorrecto,
    ContrasenaInvalida,
    CredencialesInvalidas,
    DesafioInvalido,
    IntentosAgotados,
    Proposito,
)
from ..models import AsignacionRol, Rol, Usuario
from ..repositorios import RepositorioDesafiosMemoria, RepositorioUsuariosMemoria
from ..servicios import ServicioAcceso
from .test_acceso import CLAVE, VALIDADORES, Codigos, Reloj
from .test_api_acceso import codigo_del_ultimo_correo

NUEVA = "MiClaveSegura#2027"


class ServicioActivacionTest(SimpleTestCase):
    """Reglas de la activación con repositorios en memoria y correo locmem: sin base de datos."""

    def setUp(self):
        self.diana = Usuario(id="u1", correo="diana.cruz@unistmo.example", nombres="Diana", numero_empleado="301")
        self.diana.set_unusable_password()  # dada de alta por Administración, sin contraseña
        self.ana = Usuario(id="u2", correo="ana.ramirez@unistmo.example", nombres="Ana", numero_empleado="209")
        self.ana.password = make_password(CLAVE)  # ya activada
        baja = Usuario(id="u3", correo="baja@unistmo.example", nombres="Baja", numero_empleado="300", is_active=False)
        baja.set_unusable_password()
        self.usuarios = RepositorioUsuariosMemoria([self.diana, self.ana, baja])
        self.desafios = RepositorioDesafiosMemoria()
        self.codigos = Codigos()
        self.s = ServicioAcceso(self.usuarios, self.desafios, reloj=Reloj(), generar_codigo=self.codigos)

    def test_activar_guarda_la_contrasena_elegida_y_luego_puede_entrar(self):
        d = self.s.solicitar_activacion(" Diana.Cruz@unistmo.example", NUEVA)
        self.assertEqual(d.proposito, Proposito.ACTIVACION)
        self.assertEqual(d.correo_enmascarado, "di***@unistmo.example")
        [m] = mail.outbox
        self.assertEqual(m.subject, "SIGD · Activa tu cuenta")
        self.assertIn("111111", m.body)
        # Hasta confirmar el código, la cuenta sigue sin contraseña y el hash espera en el desafío.
        self.assertFalse(self.diana.has_usable_password())
        pendiente = self.desafios.buscar(d.desafio_id).password_pendiente
        self.assertTrue(pendiente and NUEVA not in pendiente)

        usuario = self.s.activar_cuenta(d.desafio_id, "111111")
        self.assertEqual(usuario.id, "u1")
        self.assertTrue(usuario.check_password(NUEVA))
        desafio = self.desafios.buscar(d.desafio_id)
        self.assertIsNotNone(desafio.usado_en)
        self.assertEqual(desafio.password_pendiente, "")
        # Desde ahora entra como cualquiera: correo + contraseña + código.
        self.assertEqual(self.s.iniciar_acceso("diana.cruz@unistmo.example", NUEVA).proposito, Proposito.ACCESO)

    def test_el_codigo_solo_sirve_una_vez(self):
        d = self.s.solicitar_activacion("diana.cruz@unistmo.example", NUEVA)
        self.s.activar_cuenta(d.desafio_id, "111111")
        with self.assertRaises(DesafioInvalido):
            self.s.activar_cuenta(d.desafio_id, "111111")

    def test_misma_respuesta_si_no_existe_ya_esta_activada_o_dada_de_baja(self):
        real = self.s.solicitar_activacion("diana.cruz@unistmo.example", NUEVA)
        for correo in ("nadie@unistmo.example", "ana.ramirez@unistmo.example", "baja@unistmo.example"):
            otro = self.s.solicitar_activacion(correo, NUEVA)
            self.assertEqual(
                (otro.proposito, otro.intentos_restantes, otro.reenvios_restantes, otro.expira_en),
                (real.proposito, real.intentos_restantes, real.reenvios_restantes, real.expira_en),
            )
            # Ningún código abre esos desafíos y no se manda correo.
            with self.assertRaises(CodigoIncorrecto):
                self.s.activar_cuenta(otro.desafio_id, self.codigos.ultimo)
        self.assertEqual(len(mail.outbox), 1)  # solo el de Diana
        self.assertTrue(self.ana.check_password(CLAVE))  # la cuenta activada no cambió

    @override_settings(AUTH_PASSWORD_VALIDATORS=VALIDADORES)
    def test_contrasena_debil_se_rechaza_antes_de_enviar_nada(self):
        for correo in ("diana.cruz@unistmo.example", "nadie@unistmo.example"):
            with self.assertRaises(ContrasenaInvalida) as e:
                self.s.solicitar_activacion(correo, "12345")
            self.assertTrue(e.exception.detalle["mensajes"])
        self.assertEqual(mail.outbox, [])

    def test_tres_codigos_incorrectos_bloquean_y_no_guardan_la_contrasena(self):
        d = self.s.solicitar_activacion("diana.cruz@unistmo.example", NUEVA)
        for _ in range(2):
            with self.assertRaises(CodigoIncorrecto):
                self.s.activar_cuenta(d.desafio_id, "999999")
        with self.assertRaises(IntentosAgotados):
            self.s.activar_cuenta(d.desafio_id, "999999")
        with self.assertRaises(IntentosAgotados):
            self.s.activar_cuenta(d.desafio_id, "111111")
        self.assertFalse(self.diana.has_usable_password())

    def test_el_codigo_de_activacion_no_sirve_para_otros_pasos(self):
        d = self.s.solicitar_activacion("diana.cruz@unistmo.example", NUEVA)
        with self.assertRaises(DesafioInvalido):
            self.s.verificar_acceso(d.desafio_id, "111111")
        with self.assertRaises(DesafioInvalido):
            self.s.restablecer_contrasena(d.desafio_id, "111111", NUEVA)

    def test_si_se_activo_por_otro_camino_el_desafio_ya_no_sirve(self):
        d = self.s.solicitar_activacion("diana.cruz@unistmo.example", NUEVA)
        self.usuarios.guardar_contrasena(self.diana, "OtraClave#2027larga")  # p. ej. por «¿Olvidaste…?»
        with self.assertRaises(DesafioInvalido):
            self.s.activar_cuenta(d.desafio_id, "111111")
        self.assertTrue(self.diana.check_password("OtraClave#2027larga"))

    def test_reenviar_conserva_la_contrasena_elegida(self):
        reloj = self.s.reloj
        d = self.s.solicitar_activacion("diana.cruz@unistmo.example", NUEVA)
        reloj.avanzar(seconds=60)
        self.s.reenviar_codigo(d.desafio_id)
        self.assertEqual(len(mail.outbox), 2)
        self.assertTrue(self.s.activar_cuenta(d.desafio_id, "222222").check_password(NUEVA))

    def test_cuenta_sin_activar_no_puede_entrar_por_el_acceso(self):
        with self.assertRaises(CredencialesInvalidas):
            self.s.iniciar_acceso("diana.cruz@unistmo.example", "")
        self.assertEqual(mail.outbox, [])


class ActivacionApiTest(TestCase):
    """De punta a punta: vistas → servicio real → BD de prueba → correo locmem."""

    def setUp(self):
        cache.clear()
        mail.outbox = []
        self.u = Usuario.objects.create_user(
            "diana.cruz@unistmo.example", None, numero_empleado="301", nombres="Diana", primer_apellido="Cruz"
        )
        AsignacionRol.objects.create(usuario=self.u, rol=Rol.objects.create(codigo="DOCENTE", nombre="Docente"), inicio=date(2026, 1, 1))
        self.c = APIClient()

    def post(self, nombre, datos):
        return self.c.post(reverse(nombre), datos, format="json")

    def test_flujo_completo_activa_e_inicia_sesion(self):
        self.assertFalse(self.u.has_usable_password())  # create_user sin contraseña = pendiente de activar
        r = self.post("activacion", {"correo": "diana.cruz@unistmo.example", "password": NUEVA})
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(r.json()["proposito"], "ACTIVACION")
        self.assertNotIn("password_pendiente", r.json())
        r = self.post("activacion-verificar", {"desafio_id": r.json()["desafio_id"], "codigo": codigo_del_ultimo_correo()})
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(r.json()["correo"], "diana.cruz@unistmo.example")
        self.assertEqual(r.json()["modulos"], ["plan", "informe"])
        self.assertEqual(self.c.get(reverse("sesion")).json()["numero_empleado"], "301")  # ya hay sesión
        self.u.refresh_from_db()
        self.assertTrue(self.u.check_password(NUEVA))

    def test_codigo_incorrecto_responde_intentos(self):
        r = self.post("activacion", {"correo": "diana.cruz@unistmo.example", "password": NUEVA})
        r = self.post("activacion-verificar", {"desafio_id": r.json()["desafio_id"], "codigo": "000000"})
        self.assertEqual(r.status_code, 400)
        self.assertEqual(r.json()["codigo"], "codigo_incorrecto")
        self.assertEqual(r.json()["detalle"]["intentos_restantes"], 2)
        self.assertEqual(self.c.get(reverse("sesion")).status_code, 204)  # sin sesión

    def test_contrasena_debil_responde_422_con_motivos(self):
        r = self.post("activacion", {"correo": "diana.cruz@unistmo.example", "password": "123"})
        self.assertEqual(r.status_code, 422)
        self.assertEqual(r.json()["codigo"], "contrasena_invalida")
        self.assertTrue(r.json()["detalle"]["mensajes"])
        self.assertEqual(mail.outbox, [])

    def test_correo_desconocido_responde_igual_sin_enviar(self):
        r = self.post("activacion", {"correo": "nadie@unistmo.example", "password": NUEVA})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["proposito"], "ACTIVACION")
        self.assertEqual(mail.outbox, [])
