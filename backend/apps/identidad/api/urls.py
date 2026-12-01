from django.urls import path

from .views import (
    AccesoView,
    ActivacionView,
    ReenviarAccesoView,
    RecuperacionView,
    RestablecerView,
    SesionView,
    VerificarAccesoView,
    VerificarActivacionView,
)

urlpatterns = [
    path("sesion/", SesionView.as_view(), name="sesion"),
    path("acceso/", AccesoView.as_view(), name="acceso"),
    path("acceso/verificar/", VerificarAccesoView.as_view(), name="acceso-verificar"),
    path("acceso/reenviar/", ReenviarAccesoView.as_view(), name="acceso-reenviar"),
    path("recuperacion/", RecuperacionView.as_view(), name="recuperacion"),
    path("recuperacion/reenviar/", ReenviarAccesoView.as_view(), name="recuperacion-reenviar"),
    path("recuperacion/restablecer/", RestablecerView.as_view(), name="recuperacion-restablecer"),
    path("activacion/", ActivacionView.as_view(), name="activacion"),
    path("activacion/reenviar/", ReenviarAccesoView.as_view(), name="activacion-reenviar"),
    path("activacion/verificar/", VerificarActivacionView.as_view(), name="activacion-verificar"),
]
