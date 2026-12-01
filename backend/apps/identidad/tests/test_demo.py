"""Cuenta demo de activación: vuelve sola a «sin activar» (apps/identidad/demo.py, solo desarrollo)."""
from datetime import timedelta

from django.conf import settings
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient

from ..demo import CUENTA_PENDIENTE, reiniciar_cuenta_demo_si_toca
from ..dominio_acceso import Proposito
from ..models import DesafioVerificacion, Usuario

CORREO = CUENTA_PENDIENTE[1]


@override_settings(SIGD_DEMO_REINICIO_MINUTOS=10)
class ReinicioCuentaDemoTest(TestCase):
    def setUp(self):
        self.diana = Usuario.objects.create_user(CORREO, "MiClaveSegura#2027", numero_empleado="301", nombres="Diana")
        self.ahora = timezone.now()

    def activada_hace(self, minutos):
        t = self.ahora - timedelta(minutes=minutos)
        DesafioVerificacion.objects.create(
            usuario=self.diana, proposito=Proposito.ACTIVACION, correo=CORREO, creado_en=t, enviado_en=t,
            expira_en=t + timedelta(minutes=15), intentos_restantes=3, reenvios_restantes=3, usado_en=t,
        )

    def test_antes_del_tiempo_no_se_toca(self):
        self.activada_hace(9)
        self.assertFalse(reiniciar_cuenta_demo_si_toca(self.ahora))
        self.diana.refresh_from_db()
        self.assertTrue(self.diana.has_usable_password())

    def test_pasado_el_tiempo_vuelve_a_estar_sin_activar(self):
        self.activada_hace(11)
        self.assertTrue(reiniciar_cuenta_demo_si_toca(self.ahora))
        self.diana.refresh_from_db()
        self.assertFalse(self.diana.has_usable_password())
        self.assertFalse(reiniciar_cuenta_demo_si_toca(self.ahora))  # ya estaba pendiente

    @override_settings(SIGD_DEMO_REINICIO_MINUTOS=0)
    def test_con_cero_minutos_esta_apagado(self):
        self.activada_hace(60)
        self.assertFalse(reiniciar_cuenta_demo_si_toca(self.ahora))

    def test_no_toca_otras_cuentas(self):
        otra = Usuario.objects.create_user("ana@unistmo.example", "Unistmo#2026", numero_empleado="209", nombres="Ana")
        self.activada_hace(60)
        reiniciar_cuenta_demo_si_toca(self.ahora)
        otra.refresh_from_db()
        self.assertTrue(otra.check_password("Unistmo#2026"))

    def test_el_middleware_actua_al_iniciar_sesion(self):
        self.activada_hace(30)
        with self.settings(MIDDLEWARE=[*settings.MIDDLEWARE, "apps.identidad.demo.ReiniciarCuentaDemoMiddleware"]):
            r = APIClient().post(reverse("acceso"), {"correo": CORREO, "password": "MiClaveSegura#2027"}, format="json")
        self.assertEqual(r.status_code, 400)  # ya no entra: hay que activarla otra vez
        self.assertEqual(r.json()["codigo"], "credenciales")
