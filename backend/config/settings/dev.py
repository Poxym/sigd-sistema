from .base import *  # noqa: F401,F403

DEBUG = True

# Sin Docker el código de verificación sale en la terminal de runserver.
# Con docker compose, EMAIL_BACKEND=smtp y EMAIL_HOST=mailpit (ver docker-compose.yml).
EMAIL_BACKEND = env("EMAIL_BACKEND", "django.core.mail.backends.console.EmailBackend")  # noqa: F405
