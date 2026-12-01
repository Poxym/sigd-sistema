"""Forma de entrada y salida de la API de identidad (docs/LOGIN_CONTRATO.md)."""
from rest_framework import serializers


class AccesoSerializer(serializers.Serializer):
    correo = serializers.CharField(max_length=254, help_text="Correo institucional")
    password = serializers.CharField(trim_whitespace=False, max_length=256)


class VerificarSerializer(serializers.Serializer):
    desafio_id = serializers.CharField(max_length=64)
    codigo = serializers.CharField(max_length=12)


class DesafioIdSerializer(serializers.Serializer):
    desafio_id = serializers.CharField(max_length=64)


class RecuperacionSerializer(serializers.Serializer):
    correo = serializers.CharField(max_length=254)


class RestablecerSerializer(serializers.Serializer):
    desafio_id = serializers.CharField(max_length=64)
    codigo = serializers.CharField(max_length=12)
    password_nueva = serializers.CharField(trim_whitespace=False, max_length=256)


class DesafioSerializer(serializers.Serializer):
    """Salida de ``DesafioEmitido``. Las fechas salen en ISO 8601 con zona (TIME_ZONE)."""

    desafio_id = serializers.CharField()
    proposito = serializers.CharField()
    correo_enmascarado = serializers.CharField()
    expira_en = serializers.DateTimeField()
    intentos_restantes = serializers.IntegerField()
    reenviar_desde = serializers.DateTimeField()
    reenvios_restantes = serializers.IntegerField()
