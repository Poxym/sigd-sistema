"""Prepara la cuenta demo pendiente para probar el correo de activación local."""
import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.dev")

import django

django.setup()

from apps.identidad.models import Usuario

usuario = Usuario.objects.get(numero_empleado="301")
usuario.correo = os.environ["EMAIL_HOST_USER"]
usuario.is_active = True
usuario.set_unusable_password()
usuario.save(update_fields=["correo", "is_active", "password"])
print("Cuenta demo pendiente preparada para el correo SMTP configurado.")
