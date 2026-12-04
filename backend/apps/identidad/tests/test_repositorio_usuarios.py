"""RepositorioUsuariosDjango: lo que necesita el alta de usuarios (docs/USUARIOS_CONTRATO.md).

Las reglas del alta se prueban en el servicio con el repositorio en memoria; aquí solo lo que depende de la
base de datos: búsquedas sin distinguir mayúsculas, vigencia de roles y que el guardado sea atómico.
"""
from datetime import date
from unittest import mock

from django.test import TestCase

from apps.core.excepciones import ReglaNegocio

from ..models import AsignacionRol, Rol, Usuario
from ..repositorios import RepositorioUsuariosDjango

HOY = date(2026, 12, 1)


def _usuario(numero, correo, **extra):
    u = Usuario(numero_empleado=numero, correo=correo, nombres="Persona", **extra)
    u.set_unusable_password()
    return u


class BusquedasTest(TestCase):
    def setUp(self):
        self.repo = RepositorioUsuariosDjango()
        self.baja = Usuario.objects.create_user(
            "baja@unistmo.example", None, numero_empleado="500", nombres="Baja", is_active=False
        )

    def test_buscar_por_correo_sin_distinguir_mayusculas_ni_espacios(self):
        self.assertEqual(self.repo.buscar_por_correo("  BAJA@Unistmo.Example "), self.baja)

    def test_buscar_por_correo_incluye_cuentas_dadas_de_baja(self):
        self.assertIsNone(self.repo.buscar_por_correo_activo("baja@unistmo.example"))
        self.assertIsNotNone(self.repo.buscar_por_correo("baja@unistmo.example"))

    def test_buscar_por_numero(self):
        self.assertEqual(self.repo.buscar_por_numero(" 500 "), self.baja)
        self.assertIsNone(self.repo.buscar_por_numero("501"))

    def test_rol_activo(self):
        docente = Rol.objects.create(codigo="DOCENTE", nombre="Docente")
        Rol.objects.create(codigo="VIEJO", nombre="Viejo", activo=False)
        self.assertEqual(self.repo.rol_activo("DOCENTE"), docente)
        self.assertIsNone(self.repo.rol_activo("VIEJO"))
        self.assertIsNone(self.repo.rol_activo("NO_EXISTE"))


class CuentaActivaConRolTest(TestCase):
    def setUp(self):
        self.repo = RepositorioUsuariosDjango()
        self.admin = Rol.objects.create(codigo="ADMINISTRADOR", nombre="Administrador")
        self.u = Usuario.objects.create_user("a@unistmo.example", None, numero_empleado="1", nombres="A")

    def _asignar(self, inicio, fin=None):
        return AsignacionRol.objects.create(usuario=self.u, rol=self.admin, inicio=inicio, fin=fin)

    def test_sin_asignaciones(self):
        self.assertFalse(self.repo.hay_cuenta_activa_con_rol("ADMINISTRADOR", HOY))

    def test_asignacion_vigente_sin_fin(self):
        self._asignar(date(2026, 1, 1))
        self.assertTrue(self.repo.hay_cuenta_activa_con_rol("ADMINISTRADOR", HOY))

    def test_asignacion_terminada_o_futura_no_cuenta(self):
        self._asignar(date(2026, 1, 1), fin=date(2026, 6, 30))
        self._asignar(date(2027, 1, 1))
        self.assertFalse(self.repo.hay_cuenta_activa_con_rol("ADMINISTRADOR", HOY))

    def test_cuenta_dada_de_baja_no_cuenta(self):
        self._asignar(date(2026, 1, 1))
        self.u.is_active = False
        self.u.save()
        self.assertFalse(self.repo.hay_cuenta_activa_con_rol("ADMINISTRADOR", HOY))

    def test_rol_inactivo_no_cuenta(self):
        self._asignar(date(2026, 1, 1))
        self.admin.activo = False
        self.admin.save()
        self.assertFalse(self.repo.hay_cuenta_activa_con_rol("ADMINISTRADOR", HOY))


class CrearConRolTest(TestCase):
    def setUp(self):
        self.repo = RepositorioUsuariosDjango()
        self.docente = Rol.objects.create(codigo="DOCENTE", nombre="Docente")
        Usuario.objects.create_user("ana@unistmo.example", None, numero_empleado="209", nombres="Ana")

    def test_guarda_cuenta_y_rol_vigente_desde_inicio(self):
        nuevo = self.repo.crear_con_rol(_usuario("302", "elena@unistmo.example"), self.docente, HOY)
        guardado = Usuario.objects.get(pk=nuevo.pk)
        self.assertFalse(guardado.has_usable_password())
        self.assertEqual(self.repo.codigos_de_rol_vigentes(nuevo.pk, HOY), ["DOCENTE"])
        asignacion = AsignacionRol.objects.get(usuario=nuevo)
        self.assertEqual((asignacion.inicio, asignacion.fin), (HOY, None))

    def test_numero_repetido_lanza_regla_de_negocio_y_no_guarda(self):
        with self.assertRaises(ReglaNegocio) as ctx:
            self.repo.crear_con_rol(_usuario("209", "otra@unistmo.example"), self.docente, HOY)
        self.assertEqual(ctx.exception.detalle, {"campo": "numero_empleado"})
        self.assertEqual(Usuario.objects.count(), 1)
        self.assertEqual(AsignacionRol.objects.count(), 0)

    def test_correo_repetido_lanza_regla_de_negocio_y_no_guarda(self):
        with self.assertRaises(ReglaNegocio) as ctx:
            self.repo.crear_con_rol(_usuario("303", "ana@unistmo.example"), self.docente, HOY)
        self.assertEqual(ctx.exception.detalle, {"campo": "correo"})
        self.assertEqual(Usuario.objects.count(), 1)

    def test_correo_repetido_con_otras_mayusculas_tambien_lo_rechaza_la_base(self):
        """La red de seguridad (restricción UNIQUE) no debe distinguir mayúsculas.

        ``create_user`` solo pasa a minúsculas el dominio: una cuenta creada desde el admin o ``sembrar_demo``
        puede guardar «Luis.Lopez@…». Llamando al repositorio directamente (sin las revisiones del servicio),
        como pasaría con dos altas al mismo tiempo, la base de datos tiene que rechazar «luis.lopez@…».
        """
        Usuario.objects.create_user("Luis.Lopez@unistmo.example", None, numero_empleado="118", nombres="Luis")
        with self.assertRaises(ReglaNegocio) as ctx:
            self.repo.crear_con_rol(_usuario("304", "luis.lopez@unistmo.example"), self.docente, HOY)
        self.assertEqual(ctx.exception.detalle, {"campo": "correo"})
        self.assertFalse(Usuario.objects.filter(numero_empleado="304").exists())

    def test_si_falla_la_asignacion_no_queda_la_cuenta(self):
        with mock.patch.object(AsignacionRol.objects, "create", side_effect=RuntimeError("falla simulada")):
            with self.assertRaises(RuntimeError):
                self.repo.crear_con_rol(_usuario("302", "elena@unistmo.example"), self.docente, HOY)
        self.assertFalse(Usuario.objects.filter(numero_empleado="302").exists())
