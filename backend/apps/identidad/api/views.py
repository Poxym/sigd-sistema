"""API de sesión y acceso por correo con código (docs/LOGIN_CONTRATO.md).

Vistas delgadas: validan la forma, llaman a ``ServicioAcceso`` y responden. Los errores de
dominio (``apps/identidad/dominio_acceso.py``) los traduce ``apps/core/api/errores.py``.

CSRF: DRF exime a sus vistas del middleware y ``SessionAuthentication`` solo exige el token
cuando ya hay usuario autenticado. Como todo el flujo de acceso ocurre *sin* sesión, las vistas
de acceso llevan ``csrf_protect`` explícito: sin cookie ``csrftoken`` + cabecera ``X-CSRFToken``
responden 403. ``GET sesion/`` entrega la cookie.
"""
import math
from dataclasses import asdict

from django.contrib.auth import login, logout
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect, ensure_csrf_cookie
from rest_framework import serializers as drf_serializers
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import SimpleRateThrottle
from rest_framework.views import APIView

from apps.core.excepciones import ErrorDominio

from .. import servicios
from ..repositorios import RepositorioUsuariosDjango
from .serializers import (
    AccesoSerializer,
    DesafioIdSerializer,
    DesafioSerializer,
    RecuperacionSerializer,
    RestablecerSerializer,
    VerificarSerializer,
)

BACKEND_AUTENTICACION = "django.contrib.auth.backends.ModelBackend"


class DatosInvalidos(ErrorDominio):
    """Cuerpo con forma incorrecta (falta un campo, demasiado largo...)."""

    codigo = "datos_invalidos"
    estado_http = 400


class DemasiadasSolicitudes(ErrorDominio):
    """Límite por IP de ``acceso/`` y ``recuperacion/``. ``detalle.segundos``: espera sugerida."""

    codigo = "demasiadas_solicitudes"
    estado_http = 429


class LimitePorIP(SimpleRateThrottle):
    """Límite simple por IP con la caché de Django. La tasa sale de
    ``REST_FRAMEWORK['DEFAULT_THROTTLE_RATES'][scope]`` (ver config/settings/base.py)."""

    def get_cache_key(self, request, view):
        return self.cache_format % {"scope": self.scope, "ident": self.get_ident(request)}


class LimiteAcceso(LimitePorIP):
    scope = "identidad_acceso"


class LimiteRecuperacion(LimitePorIP):
    scope = "identidad_recuperacion"


def _servicio_sesion():
    return servicios.ServicioSesion(RepositorioUsuariosDjango())


def _servicio_acceso():
    return servicios.crear_servicio_acceso()


def _validar(serializer_cls, datos) -> dict:
    s = serializer_cls(data=datos)
    try:
        s.is_valid(raise_exception=True)
    except drf_serializers.ValidationError as exc:
        raise DatosInvalidos("Revisa los datos enviados.", campos=exc.detail) from exc
    return s.validated_data


def _desafio(emitido) -> Response:
    return Response(DesafioSerializer(emitido).data)


@method_decorator(csrf_protect, name="dispatch")
class VistaAccesoPublica(APIView):
    """Base: sin autenticación previa, CSRF obligatorio aunque no haya sesión."""

    permission_classes = [AllowAny]
    http_method_names = ["post", "options"]

    def throttled(self, request, wait):
        segundos = math.ceil(wait) if wait else 60
        raise DemasiadasSolicitudes(
            f"Demasiados intentos desde este equipo. Espera {segundos} s e inténtalo de nuevo.",
            segundos=segundos,
        )


class SesionView(APIView):
    """GET: perfil de quien inició sesión (204 si no hay). DELETE: cerrar sesión.

    ``POST`` ya no existe (responde 405): para entrar se usa ``acceso/`` + ``acceso/verificar/``.
    """

    http_method_names = ["get", "delete", "options"]

    def get_permissions(self):
        # Solo DELETE exige sesión; así un POST responde 405 (y no 403 por falta de sesión).
        return super().get_permissions() if self.request.method == "DELETE" else [AllowAny()]

    @method_decorator(ensure_csrf_cookie)
    def get(self, request):
        if not request.user.is_authenticated:
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(asdict(_servicio_sesion().perfil(request.user)))

    def delete(self, request):
        logout(request)
        return Response(status=status.HTTP_204_NO_CONTENT)


class AccesoView(VistaAccesoPublica):
    """Paso 1: correo + contraseña → desafío y código al correo."""

    throttle_classes = [LimiteAcceso]

    def post(self, request):
        d = _validar(AccesoSerializer, request.data)
        return _desafio(_servicio_acceso().iniciar_acceso(d["correo"], d["password"]))


class VerificarAccesoView(VistaAccesoPublica):
    """Paso 2: código correcto → inicia la sesión (cookie) y responde el perfil."""

    def post(self, request):
        d = _validar(VerificarSerializer, request.data)
        usuario = _servicio_acceso().verificar_acceso(d["desafio_id"], d["codigo"])
        login(request, usuario, backend=BACKEND_AUTENTICACION)
        return Response(asdict(_servicio_sesion().perfil(usuario)))


class ReenviarAccesoView(VistaAccesoPublica):
    def post(self, request):
        d = _validar(DesafioIdSerializer, request.data)
        return _desafio(_servicio_acceso().reenviar_codigo(d["desafio_id"]))


class RecuperacionView(VistaAccesoPublica):
    """Responde igual exista o no la cuenta (no revela correos registrados)."""

    throttle_classes = [LimiteRecuperacion]

    def post(self, request):
        d = _validar(RecuperacionSerializer, request.data)
        return _desafio(_servicio_acceso().solicitar_recuperacion(d["correo"]))


class ReenviarRecuperacionView(ReenviarAccesoView):
    pass


class RestablecerView(VistaAccesoPublica):
    def post(self, request):
        d = _validar(RestablecerSerializer, request.data)
        _servicio_acceso().restablecer_contrasena(d["desafio_id"], d["codigo"], d["password_nueva"])
        return Response(status=status.HTTP_204_NO_CONTENT)
