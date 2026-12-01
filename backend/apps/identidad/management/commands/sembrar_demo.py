"""Cuentas sintéticas del prototipo v17 para desarrollo. Nunca ejecutar en producción."""
from datetime import date

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from apps.estructura.models import Periodo
from apps.identidad.demo import CUENTA_PENDIENTE
from apps.identidad.models import AsignacionRol, Rol, Usuario

CLAVE = "Unistmo#2026"
CUENTAS = [
    ("209", "ana.ramirez@unistmo.example", "Ana", "Ramírez", ["DOCENTE"]),
    ("118", "luis.lopez@unistmo.example", "Luis", "López", ["DOCENTE", "JEFE_CARRERA"]),
    ("100", "vicerrectoria@unistmo.example", "Vicerrectoría", "", ["VICERRECTORIA"]),
    ("001", "administracion@unistmo.example", "Carlos", "Mendoza", ["ADMINISTRADOR"]),
    ("000", "coordinacion.sigd@unistmo.example", "Coordinación", "SIGD", ["ADMINISTRADOR", "JEFE_CARRERA"]),
]
# Cuenta dada de alta pero sin contraseña: sirve para probar «Activar mi cuenta». En desarrollo vuelve
# a quedar sin activar sola cada SIGD_DEMO_REINICIO_MINUTOS (apps/identidad/demo.py).
PENDIENTE = CUENTA_PENDIENTE


class Command(BaseCommand):
    help = "Crea cuentas y un periodo de demostración (idempotente)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--reiniciar-pendiente",
            action="store_true",
            help=f"Vuelve a dejar sin contraseña a {PENDIENTE[1]} para probar otra vez la activación.",
        )

    def handle(self, *args, **opts):
        if not settings.DEBUG:
            raise CommandError("Solo disponible con DJANGO_DEBUG=1.")
        for num, correo, nombres, apellido, roles in CUENTAS:
            u, creado = Usuario.objects.get_or_create(
                numero_empleado=num, defaults={"correo": correo, "nombres": nombres, "primer_apellido": apellido}
            )
            if creado:
                u.set_password(CLAVE)
                u.save()
            elif u.correo != correo or not u.is_active:
                # El acceso ahora es solo por correo: la cuenta demo debe tener su correo y estar activa.
                u.correo, u.is_active = correo, True
                u.save(update_fields=["correo", "is_active"])
            for codigo in roles:
                rol, _ = Rol.objects.get_or_create(codigo=codigo, defaults={"nombre": codigo.replace("_", " ").title()})
                AsignacionRol.objects.get_or_create(usuario=u, rol=rol, defaults={"inicio": date(2026, 1, 1)})
        num, correo, nombres, apellido, roles = PENDIENTE
        u, creado = Usuario.objects.get_or_create(
            numero_empleado=num, defaults={"correo": correo, "nombres": nombres, "primer_apellido": apellido}
        )
        if creado or opts["reiniciar_pendiente"]:
            u.correo, u.is_active = correo, True
            u.set_unusable_password()  # dada de alta, falta que la persona la active
            u.save()
        for codigo in roles:
            rol, _ = Rol.objects.get_or_create(codigo=codigo, defaults={"nombre": codigo.replace("_", " ").title()})
            AsignacionRol.objects.get_or_create(usuario=u, rol=rol, defaults={"inicio": date(2026, 1, 1)})
        Periodo.objects.get_or_create(clave="2026-2027 A", defaults={"inicio": date(2026, 8, 10), "fin": date(2026, 12, 4)})
        self.stdout.write(self.style.SUCCESS(f"Listo. Entra con el correo de la cuenta y la contraseña {CLAVE}"))
        self.stdout.write("El código de verificación llega por correo: terminal de runserver o Mailpit (http://localhost:8025).")
        estado = "pendiente de activar" if not u.has_usable_password() else "ya activada"
        self.stdout.write(f"Cuenta para probar «Activar cuenta»: {correo} ({estado}).")
