from .base import *  # noqa: F401,F403

from django.core.exceptions import ImproperlyConfigured
if SECRET_KEY == "solo-para-desarrollo-cambiar" or len(SECRET_KEY) < 32:
    raise ImproperlyConfigured("Configura DJANGO_SECRET_KEY con al menos 32 caracteres.")
DEBUG = False
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
