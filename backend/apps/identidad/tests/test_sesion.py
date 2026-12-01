from datetime import date

from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from ..models import AsignacionRol, Rol, Usuario


class SesionTest(TestCase):
    """GET/DELETE sesion/. Entrar con contraseña directa (POST sesion/) ya no existe:
    el flujo con código está en test_api_acceso.py."""

    def setUp(self):
        self.u = Usuario.objects.create_user("luis@unistmo.example", "Unistmo#2026", numero_empleado="118", nombres="Luis", primer_apellido="López")
        for codigo in ("DOCENTE", "JEFE_CARRERA"):
            AsignacionRol.objects.create(usuario=self.u, rol=Rol.objects.create(codigo=codigo, nombre=codigo), inicio=date(2026, 1, 1))
        self.c = APIClient()

    def test_sin_sesion_responde_204_y_entrega_cookie_csrf(self):
        r = self.c.get(reverse("sesion"))
        self.assertEqual(r.status_code, 204)
        self.assertIn("csrftoken", r.cookies)

    def test_perfil_y_modulos_con_sesion(self):
        self.c.force_login(self.u, backend="django.contrib.auth.backends.ModelBackend")
        r = self.c.get(reverse("sesion"))
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["nombre"], "Luis López")
        self.assertEqual(r.json()["modulos"], ["plan", "informe", "reportes"])

    def test_post_sesion_ya_no_existe(self):
        r = self.c.post(reverse("sesion"), {"identificador": "118", "password": "Unistmo#2026"}, format="json")
        self.assertEqual(r.status_code, 405)
        self.assertEqual(self.c.get(reverse("sesion")).status_code, 204)

    def test_cerrar_sesion(self):
        self.c.force_login(self.u, backend="django.contrib.auth.backends.ModelBackend")
        self.assertEqual(self.c.delete(reverse("sesion")).status_code, 204)
        self.assertEqual(self.c.get(reverse("sesion")).status_code, 204)
