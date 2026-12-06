"""Contrato del alta de usuarios (ver docs/USUARIOS_CONTRATO.md).

Constantes y mensajes que comparten el repositorio y el servicio. No contiene lógica.
Los mensajes son los mismos textos que muestra hoy el módulo de Administración (usuarios/modelo.js).
"""

ROL_ADMINISTRADOR = "ADMINISTRADOR"

MSJ_NUMERO_SOLO_DIGITOS = "El número de empleado debe contener solo dígitos."
MSJ_NUMERO_REPETIDO = "El número de empleado ya está asignado."
MSJ_CORREO_REPETIDO = "El correo institucional ya está registrado."
MSJ_ROL_INVALIDO = "Selecciona un rol institucional válido."
MSJ_ADMINISTRACION_UNICA = "La administración general solo puede asignarse a una cuenta activa."
# Editar y dar de baja: la última administración activa no se puede quitar ni dar de baja.
MSJ_ADMINISTRACION_REQUERIDA = "Debe mantenerse una cuenta de administración general activa."
