"""Textos de los correos con código (activación de cuenta y recuperación de contraseña).

El envío lo hace ``send_mail`` de Django con el EMAIL_BACKEND de settings: consola en desarrollo,
Mailpit con Docker, SMTP en producción y locmem en pruebas (``django.core.mail.outbox``).
"""
from .dominio_acceso import DURACION_CODIGO, Proposito

ASUNTOS = {
    Proposito.RECUPERACION: "SIGD · Recupera tu contraseña",
    Proposito.ACTIVACION: "SIGD · Activa tu cuenta",
}

_MOTIVO = {
    Proposito.RECUPERACION: "Usa este código para crear una contraseña nueva en el SIGD:",
    Proposito.ACTIVACION: "Usa este código para activar tu cuenta del SIGD y crear tu contraseña:",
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
