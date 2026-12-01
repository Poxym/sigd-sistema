"""API del acceso por correo con código (docs/LOGIN_CONTRATO.md), de punta a punta:
vistas → ServicioAcceso real → BD de prueba → correo locmem (django.core.mail.outbox)."""
import re
from datetime import date, datetime
from unittest import mock

from django.core import mail
from django.core.cache import cache
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework.throttling import ScopedRateThrottle

from ..models import AsignacionRol, Rol, Usuario

CORREO = "luis@unistmo.example"
PASSWORD = "Unistmo#2026"
CAMPOS_DESAFIO = {
    "desafio_id", "proposito", "correo_enmascarado", "expira_en",
    "intentos_restantes", "reenviar_desde", "reenvios_restantes",
}


def codigo_del_ultimo_correo() -> str:
    cuerpo = mail.outbox[-1].body
    encontrado = re.search(r"(?<!\d)(\d{6})(?!\d)", cuerpo)
    assert encontrado, f"No hay código de 6 dígitos en el correo:\n{cuerpo}"
    return encontrado.group(1)


def otro_codigo(codigo: str) -> str:
    return "000000" if codigo != "000000" else "111111"


class BaseAcceso(TestCase):
    def setUp(self):
        cache.clear()  # el límite por IP vive en la caché
        mail.outbox = []
        self.u = Usuario.objects.create_user(CORREO, PASSWORD, numero_empleado="118", nombres="Luis", primer_apellido="López")
        AsignacionRol.objects.create(usuario=self.u, rol=Rol.objects.create(codigo="DOCENTE", nombre="Docente"), inicio=date(2026, 1, 1))
        self.c = APIClient()

    def post(self, nombre, datos):
        return self.c.post(reverse(nombre), datos, format="json")

    def iniciar(self, correo=CORREO, password=PASSWORD):
        r = self.post("acceso", {"correo": correo, "password": password})
        self.assertEqual(r.status_code, 200, r.content)
        return r.json()


class AccesoConCodigoTest(BaseAcceso):
    def test_flujo_completo_inicia_sesion(self):
        desafio = self.iniciar()
        self.assertEqual(set(desafio), CAMPOS_DESAFIO)
        self.assertEqual(desafio["proposito"], "ACCESO")
        self.assertEqual(desafio["intentos_restantes"], 3)
        self.assertNotIn(CORREO, desafio["correo_enmascarado"])
        for campo in ("expira_en", "reenviar_desde"):
            self.assertIsNotNone(datetime.fromisoformat(desafio[campo]).tzinfo, campo)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].to, [CORREO])
        self.assertEqual(self.c.get(reverse("sesion")).status_code, 204)  # aún sin sesión

        r = self.post("acceso-verificar", {"desafio_id": desafio["desafio_id"], "codigo": codigo_del_ultimo_correo()})
        self.assertEqual(r.status_code, 200, r.content)
        self.assertEqual(r.json()["correo"], CORREO)
        self.assertEqual(r.json()["modulos"], ["plan", "informe"])
        self.assertEqual(self.c.get(reverse("sesion")).json()["nombre"], "Luis López")

    def test_el_codigo_no_se_reutiliza(self):
        desafio = self.iniciar()
        codigo = codigo_del_ultimo_correo()
        self.post("acceso-verificar", {"desafio_id": desafio["desafio_id"], "codigo": codigo})
        r = APIClient().post(reverse("acceso-verificar"), {"desafio_id": desafio["desafio_id"], "codigo": codigo}, format="json")
        self.assertEqual(r.status_code, 400)
        self.assertEqual(r.json()["codigo"], "desafio_invalido")

    def test_credenciales_invalidas_no_envian_correo(self):
        for correo, password in ((CORREO, "mal"), ("nadie@unistmo.example", PASSWORD)):
            r = self.post("acceso", {"correo": correo, "password": password})
            self.assertEqual(r.status_code, 400)
            self.assertEqual(r.json()["codigo"], "credenciales")
            self.assertTrue(r.json()["mensaje"])
        self.assertEqual(mail.outbox, [])

    def test_codigo_incorrecto_descuenta_intentos(self):
        desafio = self.iniciar()
        r = self.post("acceso-verificar", {"desafio_id": desafio["desafio_id"], "codigo": otro_codigo(codigo_del_ultimo_correo())})
        self.assertEqual(r.status_code, 400)
        self.assertEqual(r.json()["codigo"], "codigo_incorrecto")
        self.assertEqual(r.json()["detalle"]["intentos_restantes"], 2)
        self.assertEqual(self.c.get(reverse("sesion")).status_code, 204)

    def test_intentos_agotados_responde_429(self):
        desafio = self.iniciar()
        correcto = codigo_del_ultimo_correo()
        malo = {"desafio_id": desafio["desafio_id"], "codigo": otro_codigo(correcto)}
        self.assertEqual(self.post("acceso-verificar", malo).json()["detalle"]["intentos_restantes"], 2)
        self.assertEqual(self.post("acceso-verificar", malo).json()["detalle"]["intentos_restantes"], 1)
        self.assertIn(self.post("acceso-verificar", malo).status_code, (400, 429))  # tercer error: bloquea
        r = self.post("acceso-verificar", {"desafio_id": desafio["desafio_id"], "codigo": correcto})
        self.assertEqual(r.status_code, 429, r.content)
        self.assertEqual(r.json()["codigo"], "intentos_agotados")
        self.assertEqual(self.c.get(reverse("sesion")).status_code, 204)

    def test_desafio_inexistente(self):
        r = self.post("acceso-verificar", {"desafio_id": "no-existe", "codigo": "123456"})
        self.assertEqual(r.status_code, 400)
        self.assertEqual(r.json()["codigo"], "desafio_invalido")

    def test_reenvio_inmediato_no_permitido(self):
        desafio = self.iniciar()
        r = self.post("acceso-reenviar", {"desafio_id": desafio["desafio_id"]})
        self.assertEqual(r.status_code, 429)
        self.assertEqual(r.json()["codigo"], "reenvio_no_permitido")
        self.assertGreater(r.json()["detalle"]["segundos"], 0)

    def test_cuerpo_incompleto_responde_forma_uniforme(self):
        r = self.post("acceso", {"correo": CORREO})
        self.assertEqual(r.status_code, 400)
        self.assertEqual(r.json()["codigo"], "datos_invalidos")
        self.assertIn("password", r.json()["detalle"]["campos"])

    def test_post_sesion_responde_405(self):
        r = self.post("sesion", {"identificador": CORREO, "password": PASSWORD})
        self.assertEqual(r.status_code, 405)


class CsrfTest(BaseAcceso):
    def test_acceso_sin_token_csrf_responde_403(self):
        c = APIClient(enforce_csrf_checks=True)
        r = c.post(reverse("acceso"), {"correo": CORREO, "password": PASSWORD}, format="json")
        self.assertEqual(r.status_code, 403)
        self.assertEqual(mail.outbox, [])

    def test_acceso_con_cookie_y_cabecera_csrf(self):
        c = APIClient(enforce_csrf_checks=True)
        token = c.get(reverse("sesion")).cookies["csrftoken"].value
        r = c.post(reverse("acceso"), {"correo": CORREO, "password": PASSWORD}, format="json", HTTP_X_CSRFTOKEN=token)
        self.assertEqual(r.status_code, 200, r.content)
        r = c.post(reverse("acceso-verificar"), {"desafio_id": r.json()["desafio_id"], "codigo": codigo_del_ultimo_correo()},
                   format="json", HTTP_X_CSRFTOKEN=token)
        self.assertEqual(r.status_code, 200, r.content)
        # login() rota el token: el front debe leer la cookie nueva (HttpClient lo hace solo).
        nuevo = r.cookies["csrftoken"].value
        self.assertEqual(c.delete(reverse("sesion"), HTTP_X_CSRFTOKEN=nuevo).status_code, 204)


class LimitePorIPTest(BaseAcceso):
    def test_acceso_limitado_por_ip(self):
        with mock.patch.dict(ScopedRateThrottle.THROTTLE_RATES, {"identidad_acceso": "2/min"}):
            self.post("acceso", {"correo": CORREO, "password": "mal"})
            self.post("acceso", {"correo": CORREO, "password": "mal"})
            r = self.post("acceso", {"correo": CORREO, "password": PASSWORD})
        self.assertEqual(r.status_code, 429)
        self.assertEqual(r.json()["codigo"], "demasiadas_solicitudes")
        self.assertGreater(r.json()["detalle"]["segundos"], 0)

    def test_recuperacion_limitada_por_ip(self):
        with mock.patch.dict(ScopedRateThrottle.THROTTLE_RATES, {"identidad_recuperacion": "1/min"}):
            self.post("recuperacion", {"correo": CORREO})
            r = self.post("recuperacion", {"correo": CORREO})
        self.assertEqual(r.status_code, 429)


class RecuperacionTest(BaseAcceso):
    def test_misma_respuesta_exista_o_no_la_cuenta(self):
        existe = self.post("recuperacion", {"correo": CORREO})
        no_existe = self.post("recuperacion", {"correo": "nadie@unistmo.example"})
        self.assertEqual(existe.status_code, 200, existe.content)
        self.assertEqual(no_existe.status_code, 200, no_existe.content)
        a, b = existe.json(), no_existe.json()
        self.assertEqual(set(a), CAMPOS_DESAFIO)
        self.assertEqual(set(a), set(b))
        self.assertEqual((a["proposito"], b["proposito"]), ("RECUPERACION", "RECUPERACION"))
        for campo in ("intentos_restantes", "reenvios_restantes"):
            self.assertEqual(a[campo], b[campo])
        self.assertEqual(len(mail.outbox), 1)  # solo a la cuenta que existe
        self.assertEqual(mail.outbox[0].to, [CORREO])
        # El desafío "vacío" nunca acepta código.
        r = self.post("recuperacion-restablecer", {"desafio_id": b["desafio_id"], "codigo": codigo_del_ultimo_correo(), "password_nueva": "Otra#Clave2027x"})
        self.assertEqual(r.status_code, 400)

    def test_restablecer_y_entrar_con_la_contrasena_nueva(self):
        desafio = self.post("recuperacion", {"correo": CORREO}).json()
        self.assertEqual(desafio["proposito"], "RECUPERACION")
        nueva = "Otra#Clave2027x"
        r = self.post("recuperacion-restablecer", {"desafio_id": desafio["desafio_id"], "codigo": codigo_del_ultimo_correo(), "password_nueva": nueva})
        self.assertEqual(r.status_code, 204, r.content)

        self.assertEqual(self.post("acceso", {"correo": CORREO, "password": PASSWORD}).json()["codigo"], "credenciales")
        desafio = self.iniciar(password=nueva)
        r = self.post("acceso-verificar", {"desafio_id": desafio["desafio_id"], "codigo": codigo_del_ultimo_correo()})
        self.assertEqual(r.status_code, 200, r.content)

    def test_contrasena_debil_responde_422(self):
        desafio = self.post("recuperacion", {"correo": CORREO}).json()
        r = self.post("recuperacion-restablecer", {"desafio_id": desafio["desafio_id"], "codigo": codigo_del_ultimo_correo(), "password_nueva": "123"})
        self.assertEqual(r.status_code, 422, r.content)
        self.assertEqual(r.json()["codigo"], "contrasena_invalida")
        self.assertTrue(r.json()["detalle"]["mensajes"])

    def test_el_desafio_de_recuperacion_no_inicia_sesion(self):
        desafio = self.post("recuperacion", {"correo": CORREO}).json()
        r = self.post("acceso-verificar", {"desafio_id": desafio["desafio_id"], "codigo": codigo_del_ultimo_correo()})
        self.assertEqual(r.status_code, 400)
        self.assertEqual(r.json()["codigo"], "desafio_invalido")
        self.assertEqual(self.c.get(reverse("sesion")).status_code, 204)
