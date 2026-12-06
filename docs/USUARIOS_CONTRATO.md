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
| Correo de aviso (invitación) | Al guardar la cuenta se le manda un aviso: «SIGD · Tu cuenta está lista», con el enlace a `{SIGD_URL_FRONTEND}/acceso/activar`. **No trae código**: el código se pide en «Activar mi cuenta», que siempre crea un desafío nuevo (`LOGIN_CONTRATO.md`, «No revelar cuentas»). Si el correo no sale, la cuenta **se queda** guardada y la respuesta lo dice con `invitacion_enviada: false` |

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

    def invitar(self, usuario: Usuario) -> bool: ...               # aviso por correo; True si salió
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
| `POST /api/identidad/usuarios/` | Sesión iniciada **y** `acceso_a_modulo("admin")` | `AltaUsuario` | **201** `Usuario` + `invitacion_enviada` |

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

La respuesta del **alta** (`POST`, 201) trae además `"invitacion_enviada": true | false`: si salió el correo de aviso.
La lista (`GET`) no lo trae.

## Pantalla de usuarios conectada a la API (rama `administracion/usuarios-pantalla`)

> **Decisiones aprobadas el 2026-12-04:** nombre en tres campos; las tres etiquetas sin código no se ofrecen todavía;
> migración de datos para la tabla `roles` en su propio paso; «sin activar» visible en la tabla.

### Dos fuentes de datos, elegidas al compilar

Igual que `environment.fuenteDatos` de Angular, el módulo `modulos/administracion` elige de dónde salen las cuentas
**al compilar**, no al correr:

| Cómo se compila | Fuente de las cuentas | Para qué |
|---|---|---|
| `npm run dev`, `npm test`, `npm run build` | `local` (`localStorage`, como hoy) | Trabajar el módulo solo y correr sus 38 pruebas Playwright sin backend. **No cambia nada** |
| `npm run build:sigd` (lo que carga Angular) | `http` (`/api/identidad/usuarios/`) | El SIGD de verdad |

Solo cambian las **cuentas**. Catálogos, solicitudes, periodos, permisos por rol y bitácora siguen en `localStorage`
en los dos modos, hasta que tengan su propia API.

El módulo corre en el mismo origen que Angular (`localhost:4200`, con proxy a `/api`), así que `fetch` lleva la cookie
de sesión sola. En el `POST` hay que enviar la cabecera `X-CSRFToken` con el valor de la cookie `csrftoken`. Leer
`document.cookie` (el `document` global, no el del Shadow DOM) se hace **solo** en el adaptador HTTP, que es la
única pieza que sabe de dónde vienen los datos (ADR-006 del módulo).

### Cargar la lista

1. Al montar el módulo, el adaptador HTTP llama a `GET /api/identidad/usuarios/` y guarda la respuesta, traducida, en
   la memoria del repositorio (`repo.usuarios.todos()`). Así el modelo, la lista, los filtros y los conteos de Inicio
   siguen leyendo de forma **síncrona**, como hoy.
2. Mientras llega, la tabla muestra «Cargando cuentas…». Si falla, muestra un aviso y la tabla vacía (nunca las
   cuentas de ejemplo de `localStorage`).
3. Después de un alta correcta se vuelve a pedir la lista completa.

Traducción de cada `Usuario` de la API a la cuenta del módulo:

| Módulo | Sale de | Nota |
|---|---|---|
| `id` | `id` (UUID v7) | No cambia aunque la lista cambie de orden; lo necesitarán editar y dar de baja. La pantalla compara el id como texto, así que en modo local sigue funcionando con ids numéricos. (Antes era la posición en la lista; se cambió el 4-dic-2026.) |
| `num` | `numero_empleado` | |
| `name` | `nombre_completo` | |
| `mail` | `correo` | |
| `role` | `roles` → etiqueta (tabla de abajo) | Si tiene varios roles, se muestra el de **mayor prioridad** |
| `area` | — | `"—"`: Django aún no tiene adscripción |
| `status` | `activo` | `"Activo"` / `"Inactivo"` |
| `pendingActivation` | `pendiente_activacion` | Campo nuevo. La tabla muestra «sin activar» en una segunda línea bajo el estado |

### Roles: etiqueta ↔ código

| Etiqueta del módulo | Código en Django | Prioridad al mostrar |
|---|---|---|
| Administrador general | `ADMINISTRADOR` | 1 |
| Rectoría | `RECTORIA` | 2 |
| Vicerrectoría | `VICERRECTORIA` | 3 |
| Jefe de carrera | `JEFE_CARRERA` | 4 |
| Docente | `DOCENTE` | 5 |
| Secretaría de Rectoría | — | No se ofrece en modo `http` |
| Secretaría de Vicerrectoría | — | No se ofrece en modo `http` |
| Representante de distinciones | — | No se ofrece en modo `http` |

- `MODULOS_POR_ROL` (`identidad/servicios.py`) tiene `SECRETARIA_ACADEMICA` y `REPRESENTANTE_INSTITUCIONAL`, que no
  coinciden con las tres etiquetas del módulo. Hasta que se acuerde, esas etiquetas no se ofrecen en el alta.
- Un código sin etiqueta (p. ej. `SECRETARIA_ACADEMICA`) se muestra tal cual; una cuenta sin roles, como «Sin rol».
- **La tabla `roles` solo tiene filas si se corrió `sembrar_demo`**, y ahí no se crea `RECTORIA`. Un alta con un rol
  que no está en la tabla responde 422 «Selecciona un rol institucional válido.». Se agrega una migración de datos que
  crea los roles de `MODULOS_POR_ROL` que falten (sin tocar los que ya existen). Toca `apps/identidad`, que es
  compartida: va en su propio paso y su propio commit.

### Diálogo «Nuevo usuario» en modo `http`

| Campo | Modo `local` (hoy) | Modo `http` |
|---|---|---|
| Número de empleado | Igual | Igual → `numero_empleado` |
| Nombre | «Nombre completo» (un campo) | **Tres campos**: «Nombres» (obligatorio), «Primer apellido» y «Segundo apellido» (opcionales). Partir un nombre completo en automático falla con nombres como «María de los Ángeles» |
| Correo institucional | Igual | Igual → `correo` |
| Rol institucional | 8 etiquetas | Solo las 5 que tienen código → `rol` |
| Campus / adscripción, categoría, carrera | Sí | **No se muestran**: Django no los guarda y se perderían |
| Estado | Activo / Inactivo | No se muestra: el alta siempre es activa |

Al guardar:

| Respuesta | Qué hace la pantalla |
|---|---|
| 201 con `invitacion_enviada: true` | «Usuario guardado. Le enviamos un correo para activar su cuenta.», cierra el diálogo y vuelve a pedir la lista |
| 201 con `invitacion_enviada: false` | «Usuario guardado, pero no se pudo enviar el correo de aviso. Pide a la persona que entre a «Activar mi cuenta».», y lo mismo |
| 422 | Muestra `mensaje` del servidor en el aviso de siempre (los textos ya son los del módulo) y deja el diálogo abierto |
| 400 | «Revisa los datos enviados.» y deja el diálogo abierto |
| 403 | «Tu sesión terminó o no tienes permiso. Vuelve a iniciar sesión.» |
| Sin conexión u otro error | «No se pudo conectar con el servidor. Intenta de nuevo.» |

Las revisiones locales del modelo (número solo dígitos, repetidos…) se siguen haciendo antes de enviar, para avisar
sin esperar al servidor; pero **quien decide es el servidor**. En modo `http` el alta no se anota en la bitácora
local: la bitácora del servidor está pendiente.

### Lo que no tiene API todavía (modo `http`)

| Acción | Qué hace la pantalla |
|---|---|
| Editar una cuenta (botón del lápiz) | Aviso «La edición de cuentas todavía no está conectada al servidor.»; no abre el diálogo |
| Importar desde CSV | Aviso «La importación todavía no está conectada al servidor.» |
| Permisos por rol | Sin cambio (sigue en `localStorage`); no afecta lo que Django deja ver |

### Correspondencia de campos (referencia)

El módulo guarda hoy otra forma de cuenta:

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
| `apps/identidad/tests/test_usuarios.py` | `SimpleTestCase` con `RepositorioUsuariosMemoria` | Cada regla de la tabla, normalización de correo y número, cuenta sin contraseña, rol asignado desde hoy; la invitación lleva el enlace y ningún código, y si el correo falla la cuenta se queda |
| `apps/identidad/tests/test_api_usuarios.py` | `TestCase` (con base de datos) | 201 con administrador; 403 sin sesión y con docente; 400 por forma; 422 por correo repetido; la cuenta nueva puede pedir su activación; el alta manda la invitación y responde `invitacion_enviada` (también `false` si el correo falla, con la cuenta creada); `GET`: 200 con la lista y sus roles, sin contraseña, y 403 sin permiso |

Las pruebas con base de datos se corren en PostgreSQL (`config.settings.test`, también en el CI), la misma base
del sistema; ver `docs/PROBAR.md`. Antes se corrían en SQLite: la restricción del correo sin mayúsculas solo se notaba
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
| `config/settings/test.py` y `.github/workflows/ci.yml` | Las pruebas corren solo en PostgreSQL (el CI levanta el suyo) |
| `apps/identidad/migrations/0007_roles_iniciales.py` + `tests/test_roles_iniciales.py` | **Nuevo.** Crea los roles de `MODULOS_POR_ROL` que falten. Las pruebas que creaban `DOCENTE`, `ADMINISTRADOR` o `JEFE_CARRERA` ahora los toman de la tabla |

No se agregan tablas ni columnas (la migración `0007` solo agrega filas a `roles`). El cambio toca `apps/identidad`, que comparten todos: el pull request lo revisa
alguien de otro equipo (`FLUJO_TRABAJO.md`).
