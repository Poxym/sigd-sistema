"""Pruebas contra PostgreSQL, la base de producción (``test.py`` usa SQLite en memoria, más rápida).

SQLite y PostgreSQL no se comportan igual en restricciones, transacciones y longitudes: lo que toca la base
de datos conviene probarlo también aquí. Con Docker (el contenedor ``db`` encendido):

    docker compose run --rm --no-deps backend python manage.py test --settings=config.settings.test_postgres

Django crea una base aparte (``test_<POSTGRES_DB>``) y la borra al terminar: no toca los datos de desarrollo.
"""
from .test import *  # noqa: F401,F403
from .base import env

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": env("POSTGRES_DB", "sigd"),
        "USER": env("POSTGRES_USER", "sigd"),
        "PASSWORD": env("POSTGRES_PASSWORD", "sigd"),
        "HOST": env("POSTGRES_HOST", "db"),
        "PORT": env("POSTGRES_PORT", "5432"),
    }
}
