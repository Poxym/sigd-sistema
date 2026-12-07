"""Forma de entrada y salida de la API de identidad (docs/LOGIN_CONTRATO.md y docs/USUARIOS_CONTRATO.md)."""
from rest_framework import serializers


class AccesoSerializer(serializers.Serializer):
    correo = serializers.CharField(max_length=254, help_text="Correo institucional")
    password = serializers.CharField(trim_whitespace=False, max_length=256)


class DesafioIdSerializer(serializers.Serializer):
    desafio_id = serializers.CharField(max_length=64)


class RecuperacionSerializer(serializers.Serializer):
    correo = serializers.CharField(max_length=254)


class ActivacionSerializer(serializers.Serializer):
    correo = serializers.CharField(max_length=254)


class ActivarSerializer(serializers.Serializer):
    desafio_id = serializers.CharField(max_length=64)
    codigo = serializers.CharField(max_length=12)
    password = serializers.CharField(trim_whitespace=False, max_length=256)


class RestablecerSerializer(serializers.Serializer):
    desafio_id = serializers.CharField(max_length=64)
    codigo = serializers.CharField(max_length=12)
    password_nueva = serializers.CharField(trim_whitespace=False, max_length=256)


# ---------------------------------------------------------------- alta de usuarios (docs/USUARIOS_CONTRATO.md)


class AltaUsuarioSerializer(serializers.Serializer):
    """Solo la forma (tipos y longitudes). Las reglas (únicos, rol válido, administración única) las revisa
    ServicioUsuarios: una sola fuente de reglas."""

    numero_empleado = serializers.CharField(max_length=20)
    nombres = serializers.CharField(max_length=120)
    primer_apellido = serializers.CharField(max_length=120, required=False, allow_blank=True, default="")
    segundo_apellido = serializers.CharField(max_length=120, required=False, allow_blank=True, default="")
    correo = serializers.EmailField(max_length=254)
    rol = serializers.CharField(max_length=40)
    # Ficha institucional (ids). Campus vacío = Institucional; carrera y categoría solo para roles académicos.
    campus = serializers.CharField(max_length=36, required=False, allow_null=True, allow_blank=True, default=None)
    carrera = serializers.CharField(max_length=36, required=False, allow_null=True, allow_blank=True, default=None)
    categoria = serializers.CharField(max_length=36, required=False, allow_null=True, allow_blank=True, default=None)


class EdicionUsuarioSerializer(serializers.Serializer):
    """Editar y dar de baja (PATCH): solo la forma. Todo es opcional; lo que no llega no se toca.
    ``activo: false`` da de baja la cuenta y ``true`` la reactiva. Las reglas las revisa ServicioUsuarios."""

    numero_empleado = serializers.CharField(max_length=20, required=False)
    nombres = serializers.CharField(max_length=120, required=False)
    primer_apellido = serializers.CharField(max_length=120, required=False, allow_blank=True)
    segundo_apellido = serializers.CharField(max_length=120, required=False, allow_blank=True)
    correo = serializers.EmailField(max_length=254, required=False)
    rol = serializers.CharField(max_length=40, required=False)
    activo = serializers.BooleanField(required=False)
    # Ficha institucional: si no se envía, se conserva; ``campus: null`` = Institucional.
    campus = serializers.CharField(max_length=36, required=False, allow_null=True, allow_blank=True)
    carrera = serializers.CharField(max_length=36, required=False, allow_null=True, allow_blank=True)
    categoria = serializers.CharField(max_length=36, required=False, allow_null=True, allow_blank=True)
    # Movimientos (rol, campus, carrera, categoría) y cambios de estado.
    fecha_efectiva = serializers.DateField(required=False, allow_null=True)
    motivo = serializers.CharField(max_length=180, required=False, allow_blank=True)


class UsuarioSerializer(serializers.Serializer):
    """Salida. Nunca incluye la contraseña. ``roles`` llega en el contexto (los calcula el servicio)."""

    id = serializers.CharField()
    numero_empleado = serializers.CharField()
    nombres = serializers.CharField()
    primer_apellido = serializers.CharField()
    segundo_apellido = serializers.CharField()
    nombre_completo = serializers.CharField()
    correo = serializers.CharField()
    activo = serializers.BooleanField(source="is_active")
    pendiente_activacion = serializers.SerializerMethodField()
    roles = serializers.SerializerMethodField()

    def get_pendiente_activacion(self, usuario) -> bool:
        return not usuario.has_usable_password()

    def get_roles(self, usuario) -> list[str]:
        return self.context["roles"]
