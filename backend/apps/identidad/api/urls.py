from django.urls import path

from .views import (
    AccesoView,
    ReenviarAccesoView,
    ReenviarRecuperacionView,
    RecuperacionView,
    RestablecerView,
    SesionView,
    VerificarAccesoView,
)

urlpatterns = [
    path("sesion/", SesionView.as_view(), name="sesion"),
    path("acceso/", AccesoView.as_view(), name="acceso"),
    path("acceso/verificar/", VerificarAccesoView.as_view(), name="acceso-verificar"),
    path("acceso/reenviar/", ReenviarAccesoView.as_view(), name="acceso-reenviar"),
    path("recuperacion/", RecuperacionView.as_view(), name="recuperacion"),
    path("recuperacion/reenviar/", ReenviarRecuperacionView.as_view(), name="recuperacion-reenviar"),
    path("recuperacion/restablecer/", RestablecerView.as_view(), name="recuperacion-restablecer"),
]
