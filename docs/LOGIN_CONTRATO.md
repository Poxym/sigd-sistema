# Contrato del acceso por correo con código de verificación

Documento compartido por los tres agentes (Mari, Mateo y Front). Si algo de aquí no se puede cumplir,
se anota en el reporte de cambios del agente en lugar de cambiar el contrato por cuenta propia.

## Reglas de negocio

| Regla | Valor |
|---|---|
| Identificador para entrar | **Solo correo institucional** (ya no número de empleado) |
| Segundo paso | Código numérico de **6 dígitos** enviado al correo |
| Vida del código | **15 minutos** desde que se envía |
| Intentos por código | **3**. Al tercer error el desafío queda bloqueado y hay que volver a empezar |
| Reenvío | Permitido 60 s después del último envío, máximo 3 reenvíos por desafío. Cada reenvío genera un código nuevo, reinicia los 15 min y los 3 intentos |
| Recuperar contraseña | Se pide el correo → llega un código (mismas reglas) → se captura código + contraseña nueva |
| No revelar cuentas | Pedir recuperación con un correo que no existe responde **igual** que con uno que sí (se crea un desafío "vacío" que nunca acepta código) |
| Guardado del código | Nunca en claro: solo su hash. Comparación en tiempo constante |
| Contraseña nueva | Validadores de Django (`AUTH_PASSWORD_VALIDATORS`) |
| Activar cuenta | Para cuentas dadas de alta **sin contraseña** (`create_user(correo, None, …)`). Se piden correo + contraseña + confirmación → llega un código (mismas reglas) → al confirmarlo se guarda la contraseña y se inicia la sesión. Mientras tanto, el *hash* de la contraseña elegida espera en el desafío (`password_pendiente`) |
| Activar sin revelar cuentas | Responde **igual** si el correo no existe, si la cuenta ya estaba activada o si está dada de baja (desafío "vacío", sin correo). Una cuenta sin activar no puede entrar por `acceso/` |

## Backend · servicio (`apps/identidad/servicios.py`, dueña: Mari)

```python
from apps.identidad.dominio_acceso import DesafioEmitido, Proposito

class ServicioAcceso:
    def iniciar_acceso(self, correo: str, password: str) -> DesafioEmitido: ...
    def verificar_acceso(self, desafio_id: str, codigo: str) -> Usuario: ...
    def reenviar_codigo(self, desafio_id: str) -> DesafioEmitido: ...
    def solicitar_recuperacion(self, correo: str) -> DesafioEmitido: ...
    def restablecer_contrasena(self, desafio_id: str, codigo: str, password_nueva: str) -> None: ...

def crear_servicio_acceso() -> ServicioAcceso:
    """Fábrica con las implementaciones de producción (repositorios Django + correo de Django)."""
```

Errores (todos en `apps/identidad/dominio_acceso.py`, heredan de `ErrorDominio`; la API ya los convierte a JSON):

| Excepción | `codigo` | HTTP | `detalle` |
|---|---|---|---|
| `CredencialesInvalidas` | `credenciales` | 400 | — |
| `DesafioInvalido` | `desafio_invalido` | 400 | — (no existe, ya se usó o es de otro propósito) |
| `CodigoIncorrecto` | `codigo_incorrecto` | 400 | `intentos_restantes` |
| `CodigoExpirado` | `codigo_expirado` | 410 | — |
| `IntentosAgotados` | `intentos_agotados` | 429 | — |
| `ReenvioNoPermitido` | `reenvio_no_permitido` | 429 | `segundos` (espera restante; 0 si ya no quedan reenvíos) |
| `ContrasenaInvalida` | `contrasena_invalida` | 422 | `mensajes` (lista de textos) |

## Backend · API (`apps/identidad/api/`, dueño: Mateo)

Todas bajo `/api/identidad/`, sin autenticación previa, con CSRF (cookie `csrftoken` → cabecera `X-CSRFToken`).

| Método y ruta | Cuerpo | Respuesta correcta |
|---|---|---|
| `GET sesion/` | — | 200 `Perfil` o 204 sin sesión (ya existe) |
| `DELETE sesion/` | — | 204 (ya existe) |
| `POST acceso/` | `{correo, password}` | 200 `Desafio` (propósito `ACCESO`) y se envía el código |
| `POST acceso/verificar/` | `{desafio_id, codigo}` | 200 `Perfil` y **se inicia la sesión** (cookie) |
| `POST acceso/reenviar/` | `{desafio_id}` | 200 `Desafio` |
| `POST recuperacion/` | `{correo}` | 200 `Desafio` (propósito `RECUPERACION`), exista o no la cuenta |
| `POST recuperacion/reenviar/` | `{desafio_id}` | 200 `Desafio` |
| `POST recuperacion/restablecer/` | `{desafio_id, codigo, password_nueva}` | 204 |
| `POST activacion/` | `{correo, password}` | 200 `Desafio` (propósito `ACTIVACION`) exista o no la cuenta; 422 `contrasena_invalida` si la contraseña no cumple (se valida antes de buscar la cuenta) |
| `POST activacion/reenviar/` | `{desafio_id}` | 200 `Desafio` |
| `POST activacion/verificar/` | `{desafio_id, codigo}` | 200 `Perfil` y **se inicia la sesión** (cookie) |

`POST sesion/` (entrar directo con contraseña) **deja de existir**: responde 405.

Errores: `{"codigo": "...", "mensaje": "texto para mostrar", "detalle": {...}}` con el HTTP de la tabla anterior.

### JSON `Desafio`

Las fechas son ISO 8601 en UTC (`Z`).

```json
{
  "desafio_id": "0193…",
  "proposito": "ACCESO",
  "correo_enmascarado": "an***@unistmo.example",
  "expira_en": "2026-12-01T01:05:00Z",
  "intentos_restantes": 3,
  "reenviar_desde": "2026-12-01T00:51:00Z",
  "reenvios_restantes": 3
}
```

### Correo

Asunto `SIGD · Tu código de verificación` (acceso) o `SIGD · Recupera tu contraseña` (recuperación). Texto plano con el código, cuánto dura y un aviso de "si no fuiste tú, ignora este mensaje".
En desarrollo sin Docker se usa el backend de consola de Django: **el código aparece en la terminal de `runserver`**. Con Docker, Mailpit en http://localhost:8025.

## Frontend · tipos y servicio (`core/sesion/`, dueño: Mateo)

```ts
// perfil.model.ts (ya escrito)
export interface CredencialesAcceso { correo: string; password: string }
export interface Desafio { desafio_id; proposito: 'ACCESO' | 'RECUPERACION'; correo_enmascarado; expira_en; intentos_restantes; reenviar_desde; reenvios_restantes; codigo_demo?: string }

// SesionService (lo que usan las pantallas)
perfil: Signal<Perfil | null>
desafio: Signal<Desafio | null>               // desafío en curso (acceso o recuperación)
iniciarAcceso(c: CredencialesAcceso): Observable<Desafio>     // guarda el desafío
verificarCodigo(codigo: string): Observable<Perfil>          // usa desafio().desafio_id; al ok: perfil + aviso a módulos, limpia desafío
reenviarCodigo(): Observable<Desafio>                         // acceso o recuperación según desafio().proposito
solicitarRecuperacion(correo: string): Observable<Desafio>
restablecerContrasena(codigo: string, passwordNueva: string): Observable<void>  // limpia desafío al ok
olvidarDesafio(): void
```

Los errores llegan como `HttpErrorResponse` con `error = {codigo, mensaje, detalle}`. Si un error trae
`detalle.intentos_restantes`, el servicio actualiza `desafio().intentos_restantes`.

El repositorio en **memoria** (`npm run start:demo`) usa siempre el código `246810` y lo devuelve en `codigo_demo` para que la pantalla lo muestre como ayuda. El de **http** nunca lo trae.

## Frontend · pantallas (`features/acceso/`, dueño: agente de Front)

| Ruta | Pantalla |
|---|---|
| `/acceso` | Correo institucional + contraseña + «¿Olvidaste tu contraseña?» |
| `/acceso/verificar` | Código de 6 dígitos, intentos restantes, cuenta regresiva de 15 min, reenviar, volver |
| `/acceso/recuperar` | Correo para recuperar |
| `/acceso/restablecer` | Código + contraseña nueva + confirmación, reenviar, cuenta regresiva |
| `/acceso/activar` | Correo + contraseña + confirmación («¿Primera vez en el SIGD? Activa tu cuenta» en `/acceso`) |
| `/acceso/activar/verificar` | La misma pantalla del código que `/acceso/verificar`, con textos de activación; al confirmar entra |

Todas con `invitadoGuard`. `verificar` y `restablecer` sin desafío en curso regresan a `/acceso`.

## Quién toca qué (para no pisarse)

| Agente | Archivos |
|---|---|
| **Mari** | `backend/apps/identidad/{models.py, repositorios.py, servicios.py, correo.py, migrations/, tests/test_acceso*.py, management/commands/sembrar_demo.py}` |
| **Mateo** | `backend/apps/identidad/api/*`, `backend/apps/identidad/tests/test_api_acceso.py`, `backend/apps/identidad/tests/test_sesion.py`, `backend/config/settings/*`, `docker-compose.yml`, `.env.example`, `frontend/src/app/core/sesion/*` (incluye specs), `frontend/proxy.conf.mjs` |
| **Front** | `frontend/src/app/features/acceso/**`, `frontend/src/app/app.routes.ts`, al final de `frontend/src/styles/_sigd.scss` (sección propia) |
| Todos | Su propio reporte: `docs/reporte-cambios/<nombre>.md` |
