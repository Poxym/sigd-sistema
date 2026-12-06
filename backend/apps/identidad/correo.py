"""Contenido de correo para activar cuentas y recuperar contraseñas.

El envío lo hace Django con el EMAIL_BACKEND de settings. Cada mensaje tiene una versión HTML
con estilos en línea y una alternativa de texto plano para clientes que no muestran HTML.
"""
from django.template.loader import render_to_string

from .dominio_acceso import DURACION_CODIGO, Proposito

ASUNTOS = {
    Proposito.RECUPERACION: "SIGD · Recupera tu contraseña",
    Proposito.ACTIVACION: "SIGD · Activa tu cuenta",
}

_MOTIVO = {
    Proposito.RECUPERACION: "Usa este código para crear una contraseña nueva en el SIGD:",
    Proposito.ACTIVACION: "Usa este código para activar tu cuenta del SIGD y crear tu contraseña:",
}


def redactar_codigo(proposito: str, codigo: str, nombre: str = "") -> tuple[str, str, str]:
    """Asunto, cuerpo de texto y cuerpo HTML para el correo con el código."""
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
    if proposito == Proposito.ACTIVACION:
        titulo = "Activa tu cuenta"
        instruccion = "Usa este código para activar tu cuenta del SIGD y crear tu contraseña."
        preencabezado = "Tu código para activar tu cuenta ya está listo."
    else:
        titulo = "Restablece tu contraseña"
        instruccion = "Usa este código para crear una contraseña nueva en el SIGD."
        preencabezado = "Tu código para restablecer tu contraseña ya está listo."

    html = render_to_string(
        "identidad/codigo_verificacion.html",
        {
            "nombre": nombre,
            "codigo": codigo,
            "minutos": minutos,
            "titulo": titulo,
            "instruccion": instruccion,
            "preencabezado": preencabezado,
        },
    )
    return ASUNTOS[proposito], cuerpo, html
