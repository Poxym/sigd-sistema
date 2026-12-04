# Contrato de usuarios: alta y lista (`/api/identidad/usuarios/`)

Documento compartido por quienes trabajan el alta de cuentas (backend, API y el módulo de Administración).
Si algo de aquí no se puede cumplir, se anota en el reporte de cambios en lugar de cambiar el contrato por cuenta propia.

Rama: `administracion/usuarios-api`. Sigue el mismo patrón de capas que `apps/estructura` (Periodo):
`api → servicios → repositorios → models`.

## Alcance de esta primera versión

| Entra | Queda para después |
|---|---|
| Dar de alta **una** cuenta con número de empleado, nombres, apellidos, correo y **un** rol | Editar y dar de baja (`PATCH`, `DELETE`) |
| **Listar** todas las cuentas con sus roles vigentes (`GET`), para la tabla de la pantalla de usuarios | Paginación y filtros en el servidor (hoy la pantalla filtra en el navegador) |
| La cuenta queda **sin contraseña**: la persona la activa en «Activar mi cuenta» (ver `LOGIN_CONTRATO.md`) | Adscripción (campus), carrera y categoría docente: dependen de `estructura` y `docentes`, que aún no tienen esas tablas |
| Solo quien tiene acceso al módulo `admin` | Bitácora del alta: la app `bitacora` está pendiente |
| | Importación por CSV |
| | Conectar la pantalla de `modulos/administracion` (cambiar `almacen-local.js` por un adaptador HTTP) |

## Reglas de negocio

Son las mismas que hoy revisa el módulo de Administración en el navegador (`usuarios/modelo.js`, función `revisar`),
pasadas al servidor, que es quien decide.

| Regla | Valor |
|---|---|
| Número de empleado | Obligatorio, **solo dígitos**, máximo 20. Se guardan sin espacios alrededor. **Único** entre todas las cuentas (activas o no) |
| Nombres | Obligatorio, máximo 120 |
| Primer y segundo apellido | Opcionales, máximo 120 cada uno (hay cuentas institucionales sin apellido, p. ej. «Vicerrectoría») |
| Correo | Obligatorio, formato de correo, máximo 254. Se guarda en **minúsculas** y sin espacios. **Único** entre todas las cuentas (activas o no), sin distinguir mayúsculas. La base de datos también lo exige: restricción `users_correo_sin_mayusculas_uniq` sobre `Lower(correo)` (migración `0006`), porque `unique=True` distingue mayúsculas en PostgreSQL |
| Rol | **Un** código de rol que exista en la tabla `roles` y esté **activo** (p. ej. `DOCENTE`, `JEFE_CARRERA`, `ADMINISTRADOR`). La asignación empieza **hoy** y no tiene fin |
| Administración única | No se puede dar de alta una cuenta con rol `ADMINISTRADOR` si ya hay **otra cuenta activa** con ese rol vigente |
| Estado inicial | Activa (`is_active = true`) y **sin contraseña utilizable** (`set_unusable_password()`): no puede entrar hasta activarla |
| Atomicidad | La cuenta y su asignación de rol se guardan en la **misma transacción**: o quedan las dos o ninguna |
| Correo de bienvenida | **No** se envía. La persona entra a «Activar mi cuenta» con su correo y recibe ahí el código |

Orden de las revisiones (la primera que falle es la que se responde): número → correo → rol → administración única.

## Backend · repositorio (`apps/identidad/repositorios.py`)

Se agregan al `Protocol` `RepositorioUsuarios` y a sus dos implementaciones (`…Django` y `…Memoria`):

```python
class RepositorioUsuarios(Protocol):
    # ya existen: buscar, buscar_por_correo_activo, codigos_de_rol_vigentes, guardar_contrasena
    def buscar_por_correo(self, correo: str) -> Optional[Usuario]: ...      # activa o no, sin distinguir mayúsculas
    def buscar_por_numero(self, numero: str) -> Optional[Usuario]: ...
    def rol_activo(self, codigo: str) -> Optional[Rol]: ...
    def hay_cuenta_activa_con_rol(self, codigo: str, fecha: date) -> bool: ...  # el servicio pregunta por ADMINISTRADOR
    def crear_con_rol(self, usuario: Usuario, rol: Rol, inicio: date) -> Usuario: ...  # una transacción
    def listar_con_roles(self, fecha: date) -> list[tuple[Usuario, list[str]]]: ...      # cada cuenta con sus roles
```

`listar_con_roles` devuelve **todas** las cuentas (activas o no), ordenadas por primer apellido, segundo apellido y
nombres, cada una con los códigos de sus roles vigentes en `fecha` (ordenados). La versión Django usa **dos
consultas** sin importar cuántas cuentas haya: una para las cuentas y otra para todas las asignaciones vigentes
(así no se hace una consulta por cuenta).

`hay_cuenta_activa_con_rol` recibe el código del rol en lugar de llamarse «hay administrador»: qué rol es único
es una regla de negocio y la decide el servicio, no el repositorio.

`crear_con_rol` es la última red de seguridad: si dos altas con el mismo número o correo pasan las revisiones al
mismo tiempo, la restricción UNIQUE de la base de datos rechaza la segunda y el repositorio la convierte en la misma
`ReglaNegocio` (con `campo`) que lanzaría el servicio. La versión en memoria imita ese comportamiento.

Las constantes y los mensajes compartidos (`ROL_ADMINISTRADOR`, `MSJ_…`) viven en `apps/identidad/dominio_usuarios.py`,
igual que los del acceso viven en `dominio_acceso.py`.

## Backend · servicio (`apps/identidad/servicios.py`)

```python
class ServicioUsuarios:
    def __init__(self, usuarios: RepositorioUsuarios, hoy: Callable[[], date] = date.today): ...

    def dar_de_alta(
        self, *, numero_empleado: str, nombres: str, correo: str, rol: str,
        primer_apellido: str = "", segundo_apellido: str = "",
    ) -> Usuario: ...

    def roles_vigentes(self, usuario: Usuario) -> list[str]: ...   # para el campo «roles» de la respuesta
    def listar(self) -> list[tuple[Usuario, list[str]]]: ...       # todas las cuentas, con sus roles de hoy

def crear_servicio_usuarios() -> ServicioUsuarios: ...   # con el repositorio Django
```

Errores: `ReglaNegocio` de `apps.core.excepciones` (no hace falta una excepción nueva). Siempre llevan
`detalle.campo` para que la pantalla marque el campo correcto.

| Caso | `codigo` | HTTP | `mensaje` | `detalle` |
|---|---|---|---|---|
| Número con algo que no sea dígito | `regla_negocio` | 422 | «El número de empleado debe contener solo dígitos.» | `{"campo": "numero_empleado"}` |
| Número repetido | `regla_negocio` | 422 | «El número de empleado ya está asignado.» | `{"campo": "numero_empleado"}` |
| Correo repetido | `regla_negocio` | 422 | «El correo institucional ya está registrado.» | `{"campo": "correo"}` |
| Rol que no existe o está inactivo | `regla_negocio` | 422 | «Selecciona un rol institucional válido.» | `{"campo": "rol"}` |
| Ya hay otra administración activa | `regla_negocio` | 422 | «La administración general solo puede asignarse a una cuenta activa.» | `{"campo": "rol"}` |

Los mensajes son los mismos textos que hoy muestra el módulo de Administración.

## Backend · API (`apps/identidad/api/`)

| Método y ruta | Permiso | Cuerpo | Respuesta correcta |
|---|---|---|---|
| `GET /api/identidad/usuarios/` | Sesión iniciada **y** `acceso_a_modulo("admin")` | — | **200** lista de `Usuario` |
| `POST /api/identidad/usuarios/` | Sesión iniciada **y** `acceso_a_modulo("admin")` | `AltaUsuario` | **201** `Usuario` |

- CSRF: obligatorio (cookie `csrftoken` → cabecera `X-CSRFToken`). Como ya hay sesión, `SessionAuthentication` lo exige sola.
- Sin sesión o sin acceso al módulo `admin`: **403** (formato estándar de DRF: `{"detail": "..."}`).
- Cuerpo con forma incorrecta (falta un campo obligatorio, demasiado largo, correo mal escrito): **400**, igual que
  las vistas de acceso:

  ```json
  {"codigo": "datos_invalidos", "mensaje": "Revisa los datos enviados.", "detalle": {"campos": {"correo": ["<mensaje de DRF>"]}}}
  ```

- Reglas de negocio: **422** con la tabla de arriba.
- `GET` devuelve **todas** las cuentas, activas o no, en el orden de `listar_con_roles`, como un arreglo JSON de
  `Usuario` (sin envoltura ni paginación). Una cuenta sin roles vigentes sale con `"roles": []`.
- Por ahora solo `GET` y `POST`: `PUT`, `PATCH` y `DELETE` responden **405**.
- Un número de empleado vacío o solo con espacios es «falta un campo» (**400**), no la regla de solo dígitos (422):
  el serializer recorta los espacios antes de llegar al servicio.

### JSON `AltaUsuario` (entrada)

```json
{
  "numero_empleado": "302",
  "nombres": "Elena",
  "primer_apellido": "Martínez",
  "segundo_apellido": "",
  "correo": "elena.martinez@unistmo.example",
  "rol": "DOCENTE"
}
```

### JSON `Usuario` (salida)

Nunca incluye la contraseña ni su hash.

```json
{
  "id": "0193b2c4-…",
  "numero_empleado": "302",
  "nombres": "Elena",
  "primer_apellido": "Martínez",
  "segundo_apellido": "",
  "nombre_completo": "Elena Martínez",
  "correo": "elena.martinez@unistmo.example",
  "activo": true,
  "pendiente_activacion": true,
  "roles": ["DOCENTE"]
}
```

`pendiente_activacion` es `true` mientras la cuenta no tenga contraseña utilizable.

## Correspondencia con el módulo de Administración (para cuando se conecte)

El módulo guarda hoy otra forma de cuenta. Al escribir su adaptador HTTP habrá que traducir:

| Módulo (`localStorage`) | API |
|---|---|
| `id` numérico | `id` texto (UUID v7) |
| `num` | `numero_empleado` |
| `name` (nombre completo en un solo campo) | `nombres`, `primer_apellido`, `segundo_apellido` |
| `mail` | `correo` |
| `role` (etiqueta, p. ej. «Docente») | `rol` (código, p. ej. `DOCENTE`) |
| `status` «Activo» / «Inactivo» | `activo` (en el alta siempre `true`) |
| `area`, `categoryCode`, `careerCode` | Sin equivalente todavía (ver «Alcance») |

## Pendientes de decidir (no bloquean esta versión)

- **Etiquetas sin código de rol.** «Secretaría de Rectoría», «Secretaría de Vicerrectoría» y «Representante de
  distinciones» existen en el módulo, pero no en `MODULOS_POR_ROL`. Falta acordar su código y qué módulos ven.
- **Dos administradores en los datos demo.** `sembrar_demo` crea `administracion@` y `coordinacion.sigd@`, ambas con
  `ADMINISTRADOR`. La regla de administración única solo se revisa al dar de alta; no corrige datos que ya existen.
- **Dominio del correo.** Hoy no se exige que sea del dominio institucional. Si se quiere, va en el servicio.

## Pruebas

| Archivo | Tipo | Qué cubre |
|---|---|---|
| `apps/identidad/tests/test_repositorio_usuarios.py` | `TestCase` (con base de datos) | Búsquedas sin distinguir mayúsculas e incluyendo bajas, vigencia de roles, duplicados convertidos en `ReglaNegocio` (también un correo que solo cambia en mayúsculas), guardado atómico, lista con roles vigentes en dos consultas |
| `apps/identidad/tests/test_usuarios.py` | `SimpleTestCase` con `RepositorioUsuariosMemoria` | Cada regla de la tabla, normalización de correo y número, cuenta sin contraseña, rol asignado desde hoy |
| `apps/identidad/tests/test_api_usuarios.py` | `TestCase` (con base de datos) | 201 con administrador; 403 sin sesión y con docente; 400 por forma; 422 por correo repetido; la cuenta nueva puede pedir su activación; `GET`: 200 con la lista y sus roles, sin contraseña, y 403 sin permiso |

Las pruebas con base de datos se corren en SQLite (`config.settings.test`, la que usa el CI) **y** en PostgreSQL
(`config.settings.test_postgres`, ver `docs/PROBAR.md`). La restricción del correo sin mayúsculas solo se notaba
en PostgreSQL.

## Quién toca qué

| Archivo | Cambio |
|---|---|
| `apps/identidad/dominio_usuarios.py` | **Nuevo.** Constantes y mensajes del alta |
| `apps/identidad/repositorios.py` | Métodos nuevos en el `Protocol` y sus dos implementaciones |
| `apps/identidad/servicios.py` | `ServicioUsuarios` y `crear_servicio_usuarios()` |
| `apps/identidad/api/serializers.py`, `views.py`, `urls.py` | `AltaUsuarioSerializer`, `UsuarioSerializer`, `UsuariosView`, ruta `usuarios/` |
| `apps/identidad/tests/` | Los tres archivos de pruebas |
| `apps/identidad/models.py` + migración `0006_correo_sin_mayusculas` | Restricción única del correo sin distinguir mayúsculas |
| `config/settings/test_postgres.py` | **Nuevo.** Correr las pruebas contra PostgreSQL |

No se agregan tablas ni columnas. El cambio toca `apps/identidad`, que comparten todos: el pull request lo revisa
alguien de otro equipo (`FLUJO_TRABAJO.md`).
