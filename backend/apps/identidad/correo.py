"""Textos de los correos del acceso (código de verificación, recuperación de contraseña y activación).

El envío lo hace ``send_mail`` de Django con el EMAIL_BACKEND de settings: consola en desarrollo,
Mailpit con Docker, SMTP en producción y locmem en pruebas (``django.core.mail.outbox``).
"""
from .dominio_acceso import DURACION_CODIGO, Proposito

ASUNTOS = {
    Proposito.ACCESO: "SIGD · Tu código de verificación",
    Proposito.RECUPERACION: "SIGD · Recupera tu contraseña",
    Proposito.ACTIVACION: "SIGD · Activa tu cuenta",
}

_MOTIVO = {
    Proposito.ACCESO: "Usa este código para terminar de entrar al SIGD:",
    Proposito.RECUPERACION: "Usa este código para crear una contraseña nueva en el SIGD:",
    Proposito.ACTIVACION: "Usa este código para activar tu cuenta del SIGD y confirmar que este correo es tuyo:",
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
