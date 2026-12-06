"""Alta de usuarios: reglas de ServicioUsuarios con el repositorio en memoria, sin base de datos
(docs/USUARIOS_CONTRATO.md)."""
from datetime import date

from django.core import mail
from django.test import SimpleTestCase

from apps.core.excepciones import ReglaNegocio

from ..dominio_usuarios import (
    MSJ_ADMINISTRACION_UNICA,
    MSJ_CORREO_REPETIDO,
    MSJ_NUMERO_REPETIDO,
    MSJ_NUMERO_SOLO_DIGITOS,
    MSJ_ROL_INVALIDO,
)
from ..models import Rol, Usuario
from ..repositorios import RepositorioDesafiosMemoria, RepositorioUsuariosMemoria
from ..servicios import ServicioAcceso, ServicioUsuarios
from .test_acceso import Codigos, Reloj

HOY = date(2026, 12, 1)
NUEVA = "MiClaveSegura#2027"


def _cuenta(id, numero, correo, activa=True):
    u = Usuario(id=id, numero_empleado=numero, correo=correo, nombres="Persona", is_active=activa)
    u.set_unusable_password()
    return u


class AltaUsuarioTest(SimpleTestCase):
    def setUp(self):
        self.ana = _cuenta("u1", "209", "ana.ramirez@unistmo.example")
        self.baja = _cuenta("u2", "500", "baja@unistmo.example", activa=False)
        self.catalogo = [
            Rol(codigo="DOCENTE", nombre="Docente"),
            Rol(codigo="ADMINISTRADOR", nombre="Administrador"),
            Rol(codigo="VIEJO", nombre="Rol retirado", activo=False),
        ]
        self.usuarios = RepositorioUsuariosMemoria(
            [self.ana, self.baja], roles={"u1": ["DOCENTE"]}, catalogo_roles=self.catalogo
        )
        self.s = ServicioUsuarios(self.usuarios, hoy=lambda: HOY)

    def alta(self, **cambios):
        datos = dict(
            numero_empleado="302",
            nombres="Elena",
            primer_apellido="Martínez",
            correo="elena.martinez@unistmo.example",
            rol="DOCENTE",
        )
        datos.update(cambios)
        return self.s.dar_de_alta(**datos)

    def assertRechaza(self, mensaje, campo, **cambios):
        antes = len(self.usuarios.listar())
        with self.assertRaises(ReglaNegocio) as ctx:
            self.alta(**cambios)
        self.assertEqual(ctx.exception.mensaje, mensaje)
        self.assertEqual(ctx.exception.detalle, {"campo": campo})
        self.assertEqual(len(self.usuarios.listar()), antes, "no debe guardar nada")

    # ------------------------------------------------------------ alta correcta

    def test_alta_correcta_guarda_la_cuenta_con_su_rol_desde_hoy(self):
        u = self.alta()
        self.assertIs(self.usuarios.buscar(u.id), u)
        self.assertEqual(
            (u.numero_empleado, u.nombres, u.primer_apellido, u.segundo_apellido, u.correo),
            ("302", "Elena", "Martínez", "", "elena.martinez@unistmo.example"),
        )
        self.assertIn((u.id, "DOCENTE", HOY), self.usuarios.asignaciones)
        self.assertEqual(self.usuarios.codigos_de_rol_vigentes(u.id, HOY), ["DOCENTE"])

    def test_la_cuenta_queda_activa_y_sin_contrasena(self):
        u = self.alta()
        self.assertTrue(u.is_active)
        self.assertFalse(u.has_usable_password())

    def test_normaliza_espacios_y_mayusculas(self):
        u = self.alta(
            numero_empleado=" 302 ",
            nombres="  Elena ",
            primer_apellido=" Martínez ",
            segundo_apellido=" Ruiz ",
            correo="  Elena.Martinez@UNISTMO.example ",
        )
        self.assertEqual(
            (u.numero_empleado, u.nombres, u.primer_apellido, u.segundo_apellido, u.correo),
            ("302", "Elena", "Martínez", "Ruiz", "elena.martinez@unistmo.example"),
        )

    def test_apellidos_opcionales(self):
        u = self.alta(nombres="Vicerrectoría", primer_apellido="")
        self.assertEqual(u.nombre_completo(), "Vicerrectoría")

    def test_la_cuenta_nueva_se_puede_activar(self):
        """Lo que da sentido al alta sin contraseña: «Activar mi cuenta» funciona con ella."""
        u = self.alta()
        acceso = ServicioAcceso(self.usuarios, RepositorioDesafiosMemoria(), reloj=Reloj(), generar_codigo=Codigos())
        d = acceso.solicitar_activacion("elena.martinez@unistmo.example")
        self.assertEqual(mail.outbox[-1].to, ["elena.martinez@unistmo.example"])
        acceso.activar_cuenta(d.desafio_id, "111111", NUEVA)
        self.assertEqual(acceso.iniciar_acceso("elena.martinez@unistmo.example", NUEVA).id, u.id)

    # ------------------------------------------------------------ número de empleado

    def test_numero_con_letras(self):
        self.assertRechaza(MSJ_NUMERO_SOLO_DIGITOS, "numero_empleado", numero_empleado="30A")

    def test_numero_vacio(self):
        self.assertRechaza(MSJ_NUMERO_SOLO_DIGITOS, "numero_empleado", numero_empleado="   ")

    def test_numero_con_digitos_que_no_son_0_a_9(self):
        # str.isdigit() aceptaría «²» o dígitos arábigos; la regla es solo 0-9.
        for numero in ("3²", "٣٠٢"):
            with self.subTest(numero=numero):
                self.assertRechaza(MSJ_NUMERO_SOLO_DIGITOS, "numero_empleado", numero_empleado=numero)

    def test_numero_repetido(self):
        self.assertRechaza(MSJ_NUMERO_REPETIDO, "numero_empleado", numero_empleado="209")

    def test_numero_de_una_cuenta_dada_de_baja_tambien_esta_ocupado(self):
        self.assertRechaza(MSJ_NUMERO_REPETIDO, "numero_empleado", numero_empleado="500")

    # ------------------------------------------------------------ correo

    def test_correo_repetido_sin_distinguir_mayusculas(self):
        self.assertRechaza(MSJ_CORREO_REPETIDO, "correo", correo="ANA.Ramirez@unistmo.example")

    def test_correo_de_una_cuenta_dada_de_baja_tambien_esta_ocupado(self):
        self.assertRechaza(MSJ_CORREO_REPETIDO, "correo", correo="baja@unistmo.example")

    # ------------------------------------------------------------ rol

    def test_rol_que_no_existe(self):
        self.assertRechaza(MSJ_ROL_INVALIDO, "rol", rol="NO_EXISTE")

    def test_rol_inactivo(self):
        self.assertRechaza(MSJ_ROL_INVALIDO, "rol", rol="VIEJO")

    # ------------------------------------------------------------ administración única

    def test_primera_administracion(self):
        u = self.alta(rol="ADMINISTRADOR")
        self.assertEqual(self.usuarios.codigos_de_rol_vigentes(u.id, HOY), ["ADMINISTRADOR"])

    def test_segunda_administracion_activa(self):
        self.alta(rol="ADMINISTRADOR")
        self.assertRechaza(
            MSJ_ADMINISTRACION_UNICA, "rol", rol="ADMINISTRADOR", numero_empleado="303", correo="otra@unistmo.example"
        )

    def test_administracion_si_la_anterior_esta_dada_de_baja(self):
        anterior = self.alta(rol="ADMINISTRADOR")
        anterior.is_active = False
        u = self.alta(rol="ADMINISTRADOR", numero_empleado="303", correo="otra@unistmo.example")
        self.assertEqual(self.usuarios.codigos_de_rol_vigentes(u.id, HOY), ["ADMINISTRADOR"])

    # ------------------------------------------------------------ orden de las revisiones

    def test_orden_numero_antes_que_correo_y_rol(self):
        self.assertRechaza(
            MSJ_NUMERO_REPETIDO, "numero_empleado", numero_empleado="209", correo="ana.ramirez@unistmo.example", rol="X"
        )

    def test_orden_correo_antes_que_rol(self):
        self.assertRechaza(MSJ_CORREO_REPETIDO, "correo", correo="ana.ramirez@unistmo.example", rol="X")


class ListaUsuariosTest(SimpleTestCase):
    def test_lista_cada_cuenta_con_sus_roles_de_hoy(self):
        ana = _cuenta("u1", "209", "ana@unistmo.example")
        ana.primer_apellido = "Ramírez"
        luis = _cuenta("u2", "118", "luis@unistmo.example")
        luis.primer_apellido = "López"
        usuarios = RepositorioUsuariosMemoria([ana, luis], roles={"u1": ["DOCENTE"]})
        s = ServicioUsuarios(usuarios, hoy=lambda: HOY)
        self.assertEqual([(u.id, roles) for u, roles in s.listar()], [("u2", []), ("u1", ["DOCENTE"])])
