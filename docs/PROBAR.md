# Cómo probar lo que hay

Se entra con **correo institucional + contraseña** (sin código). Contraseña de todas las cuentas demo: `Unistmo#2026`.
El código de 6 dígitos (15 minutos, 3 intentos) solo se usa para **activar una cuenta nueva** y para **recuperar la contraseña**.

| Cuenta (correo) | Qué ve |
|---|---|
| `coordinacion.sigd@unistmo.example` | Los 4 módulos (la mejor para revisar el marco) |
| `administracion@unistmo.example` | Solo Administración (Carlos Mendoza): las seis pantallas del módulo ya funcionan |
| `luis.lopez@unistmo.example` | Plan, Informe y Reportes (docente + jefatura) |
| `ana.ramirez@unistmo.example` | Plan e Informe (docente) |
| `vicerrectoria@unistmo.example` | Solo Reportes (entra directo, sin selector) |
| `diana.cruz@unistmo.example` | **Sin contraseña todavía**: sirve para probar «Activar mi cuenta». Con `run-local.ps1`, la cuenta de empleado `301` recibe el correo remitente de Gmail configurado; en ese modo activa usando ese correo remitente. En desarrollo vuelve sola a «sin activar» **10 minutos** después de activarla (cámbialo con `SIGD_DEMO_REINICIO_MINUTOS` en `.env`; 0 = nunca). |

**¿Dónde veo el código (al activar o recuperar)?**

| Cómo lo corres | Dónde aparece |
|---|---|
| Sin Docker (opción C) | Llega por Gmail al correo registrado en la cuenta. La terminal de Django muestra los errores SMTP, no el código |
| Con Docker (opción A) | En **Mailpit**: http://localhost:8025 |
| Solo frontend (`npm run start:demo`) | Siempre es `246810` y la pantalla te lo recuerda |

## Opción A · Todo con Docker (recomendada)

Requiere Docker Desktop abierto.

```bash
git clone https://github.com/Poxym/sigd-sistema.git
cd sigd-sistema
cp .env.example .env          # en PowerShell: copy .env.example .env
docker compose up --build     # la primera vez tarda varios minutos
```

En otra terminal, una sola vez, crea las cuentas de prueba:

```bash
docker compose exec backend python manage.py sembrar_demo
```

Abre http://localhost:4200 · la API responde en http://localhost:8000/api/salud/

Para apagar: `Ctrl+C` y luego `docker compose down` (agrega `-v` si quieres borrar la base de datos).

## Opción B · Solo el frontend, sin backend (para revisar diseño)

Requiere Node 24 (o 22.22+).

```bash
cd frontend
npm install
npm run start:demo
```

Abre http://localhost:4200. Usa datos en memoria con las mismas cuentas; lo que crees se pierde al recargar.

## Opción C · Sin Docker, todo local en Windows (SQLite + Gmail)

Requiere Python 3.12 o posterior, Node.js 24 y npm. El script local configura Django con SQLite, aplica migraciones,
carga las cuentas demo y activa el envío por Gmail SMTP. No uses Docker para estos pasos.

### 1. Preparar el `.env`

Desde la raíz del repositorio, crea tu archivo local y ábrelo:

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
notepad .env
```

Configura estos valores con una cuenta Gmail remitente y una contraseña de aplicación:

```dotenv
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=remitente@gmail.com
EMAIL_HOST_PASSWORD=abcdefghijklmnop
EMAIL_USE_TLS=1
DEFAULT_FROM_EMAIL=remitente@gmail.com
```

Google requiere Verificación en 2 pasos para crear una contraseña de aplicación; es un código de 16 caracteres y
no la contraseña normal de Gmail. La ayuda oficial explica cómo crearla y por qué la opción puede no aparecer en
algunas cuentas [Google: contraseñas de aplicación](https://support.google.com/accounts/answer/185833). El script
local quita espacios, valida que tenga 16 caracteres y exige que `DEFAULT_FROM_EMAIL` sea igual a
`EMAIL_HOST_USER`. No subas `.env` a GitHub.

### 2. Preparar e iniciar Django

Abre una terminal PowerShell en la raíz del repositorio:

```powershell
py -3.13 -m venv backend\.venv
backend\.venv\Scripts\python.exe -m pip install -r backend\requirements\dev.txt
powershell -NoProfile -ExecutionPolicy Bypass -File .\backend\run-local.ps1
```

Si solo tienes Python 3.12, cambia `-3.13` por `-3.12`. Si ya existe `backend\.venv`, omite la creación del
entorno. `run-local.ps1` lee el `.env` de la raíz, selecciona SQLite,
ejecuta las migraciones y `sembrar_demo`, prepara la cuenta demo de activación y deja Django escuchando en
http://localhost:8000. Conserva abierta esta terminal. La base local queda en `backend/db.sqlite3` y no se sube
al repositorio.

> La preparación de la cuenta demo asigna el correo remitente a la cuenta de empleado `301`, que queda pendiente
> de activar. Para probar altas nuevas, usa como destinatario un correo Gmail diferente al remitente y un número
> de empleado disponible.

### 3. Instalar e iniciar Angular

En una segunda terminal PowerShell:

```powershell
cd frontend
npm.cmd ci
npm.cmd start
```

Abre http://localhost:4200. El proxy del frontend reenvía `/api` a Django en el puerto 8000. El bundle integrado
de Administración ya está incluido en el repositorio; solo necesitas instalar las dependencias del subproyecto
`modulos/administracion` y ejecutar `npm.cmd run build:sigd` si cambias sus fuentes.

### 4. Probar el alta y la activación

1. Inicia sesión con `administracion@unistmo.example` y la contraseña demo `Unistmo#2026`.
2. En **Administración → Usuarios → Nuevo usuario**, registra un número libre, el nombre, un Gmail al que tengas
   acceso, rol **Docente** y estado **Activo**.
3. Confirma que la pantalla indique que el código se envió y revisa la bandeja de entrada y Spam del destinatario.
4. Cierra sesión y abre **Activar cuenta**. Escribe el correo registrado, introduce el código y establece una
   contraseña que cumpla los requisitos.
5. Inicia sesión con el nuevo correo y la contraseña que acabas de crear.

El alta solo admite los roles con equivalencia configurada en Django. La respuesta de alta se conserva aunque
SMTP falle; en ese caso revisa el error en la terminal del backend. La pantalla de activación responde igual si
el correo no corresponde a una cuenta pendiente, por lo que primero hay que registrar la cuenta desde
Administración.

## Qué revisar

1. **Acceso**: entra con `ana.ramirez@unistmo.example` y una contraseña equivocada (debe mostrar el error). Luego con la correcta: entras directo.
1b. **Activar cuenta**: «Activar mi cuenta» → `diana.cruz@unistmo.example` → código en el correo Gmail configurado + contraseña nueva que cumpla la lista → «Tu cuenta está activa» → «Iniciar sesión» con esa contraseña. Si se usa un correo que no existe, la pantalla responde igual pero no llega código (a propósito).
1c. **Código** (en la activación o en la recuperación): escribe uno incorrecto («Código incorrecto. Te quedan 2 intentos»), luego el correcto. Con 3 errores seguidos se bloquea y hay que pedir otro. El reenvío se habilita al minuto.
1d. **Recuperar contraseña**: «¿Olvidaste tu contraseña?» → correo → código + contraseña nueva → aviso verde en el acceso → entra con la nueva. Con un correo que no existe la pantalla responde igual (a propósito).
2. **Selector de módulo**: con Coordinación o Luis aparece «Elija un módulo»; con Vicerrectoría entra directo a Reportes.
3. **Marco**: cambia de módulo en la barra superior; el menú lateral cambia con él. Prueba «Ocultar menú» y recarga (recuerda la preferencia).
4. **Celular**: en el navegador, F12 → modo dispositivo (390 px). El menú se abre con el botón ☰.
5. **Roles en el menú**: en Plan, Ana (`ana.ramirez@…`) ve «Mi plan» e «Historial»; Luis (`luis.lopez@…`) además ve «Bandeja de revisión».
6. **Administración**: con `administracion@…` recorre las seis pantallas del menú. En Inicio, «Accesos hoy» debe contar tu acceso; al dar clic en una cifra (p. ej. «Usuarios activos») te lleva a esa pantalla y el menú lateral la marca. Sus datos se guardan en el navegador.
6b. **Ejemplo con API**: entra a http://localhost:4200/admin/periodos-api. Crea un periodo; luego otro con fechas encimadas: Django lo rechaza con «Las fechas se traslapan con otro periodo».
7. **Permisos**: con Ana escribe a mano http://localhost:4200/admin/usuarios: te regresa al selector. Aunque se llame a la API directo, Django responde 403.

## Pruebas automáticas

```bash
# Backend (115 pruebas) · SQLite en memoria, rápido (es la que usa el CI)
docker compose exec backend python manage.py test --settings=config.settings.test
# Sin Docker (PowerShell): cd backend; .\.venv\Scripts\python.exe manage.py test --settings=config.settings.test

# Backend contra PostgreSQL, la base de producción (con el contenedor db encendido).
# Úsalo si tocas modelos, restricciones o transacciones: SQLite no se comporta igual.
docker compose run --rm --no-deps backend python manage.py test --settings=config.settings.test_postgres

# Frontend (46 pruebas) · desde PowerShell en frontend
npx.cmd ng test --watch=false
```

Además, cada push a la rama ejecuta las dos suites en GitHub Actions (pestaña **Actions** del repo).
