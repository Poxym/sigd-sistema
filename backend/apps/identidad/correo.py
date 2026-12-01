"""Envío de correos del acceso (código de verificación y recuperación de contraseña).

El servicio recibe un ``EnviadorCorreo`` por constructor: en producción ``EnviadorCorreoDjango``
(usa el EMAIL_BACKEND de settings: consola en desarrollo, Mailpit con Docker, SMTP en producción)
y en pruebas ``EnviadorCorreoMemoria``.
"""
from dataclasses import dataclass
from typing import Protocol

from django.conf import settings
from django.core.mail import send_mail

from .dominio_acceso import DURACION_CODIGO, Proposito

ASUNTOS = {
    Proposito.ACCESO: "SIGD · Tu código de verificación",
    Proposito.RECUPERACION: "SIGD · Recupera tu contraseña",
}

_MOTIVO = {
    Proposito.ACCESO: "Usa este código para terminar de entrar al SIGD:",
    Proposito.RECUPERACION: "Usa este código para crear una contraseña nueva en el SIGD:",
}


def redactar_codigo(proposito: str, codigo: str, nombre: str = "") -> tuple[str, str]:
    """Asunto y cuerpo (texto plano) del correo con el código."""
    minutos = int(DURACION_CODIGO.total_seconds() // 60)
    saludo = f"Hola, {nombre}:" if nombre else "Hola:"
    cuerpo = (
        f"{saludo}\n\n"
        f"{_MOTIVO[proposito]}\n\n"
        f"    {codigo}\n\n"
        f"El código vence en {minutos} minutos y solo puede usarse una vez.\n"
        "No lo compartas con nadie: el personal del SIGD nunca te lo pedirá.\n\n"
        "Si no fuiste tú, ignora este mensaje: sin el código nadie puede continuar.\n\n"
        "— SIGD · Universidad del Istmo\n"
    )
    return ASUNTOS[proposito], cuerpo


class EnviadorCorreo(Protocol):
    def enviar(self, destinatario: str, asunto: str, cuerpo: str) -> None: ...


class EnviadorCorreoDjango:
    def enviar(self, destinatario: str, asunto: str, cuerpo: str) -> None:
        # fail_silently=False: si el correo no sale, que se note (el usuario no recibiría su código).
        send_mail(asunto, cuerpo, settings.DEFAULT_FROM_EMAIL, [destinatario], fail_silently=False)


@dataclass(frozen=True)
class CorreoEnviado:
    destinatario: str
    asunto: str
    cuerpo: str


class EnviadorCorreoMemoria:
    """Doble de pruebas: guarda los mensajes en ``enviados``."""

    def __init__(self):
        self.enviados: list[CorreoEnviado] = []

    def enviar(self, destinatario: str, asunto: str, cuerpo: str) -> None:
        self.enviados.append(CorreoEnviado(destinatario, asunto, cuerpo))
