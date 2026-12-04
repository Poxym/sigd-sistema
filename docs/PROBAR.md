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
| `diana.cruz@unistmo.example` | **Sin contraseña todavía**: sirve para probar «Activar mi cuenta». En desarrollo vuelve sola a «sin activar» **10 minutos** después de activarla (cámbialo con `SIGD_DEMO_REINICIO_MINUTOS` en `.env`; 0 = nunca). Para reiniciarla al momento: `python manage.py sembrar_demo --reiniciar-pendiente` |

**¿Dónde veo el código (al activar o recuperar)?**

| Cómo lo corres | Dónde aparece |
|---|---|
| Sin Docker (opción C) | En la **terminal donde corre `python manage.py runserver`**: sale el correo completo con el código en una línea sola |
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

## Opción C · Sin Docker, todo local

Requiere Python 3.12+ y Node 24. Usa SQLite en lugar de PostgreSQL.

```bash
# Terminal 1 · backend
cd backend
python -m venv .venv
.venv\Scripts\activate            # Linux/Mac: source .venv/bin/activate
pip install -r requirements/dev.txt
set DB_ENGINE=sqlite              # PowerShell: $env:DB_ENGINE="sqlite"   Linux/Mac: export DB_ENGINE=sqlite
python manage.py migrate
python manage.py sembrar_demo
python manage.py runserver

# Terminal 2 · frontend
cd frontend
npm install
npm start
```

## Qué revisar

1. **Acceso**: entra con `ana.ramirez@unistmo.example` y una contraseña equivocada (debe mostrar el error). Luego con la correcta: entras directo.
1b. **Activar cuenta**: «Activar mi cuenta» → `diana.cruz@unistmo.example` → código (en la terminal de `runserver`) + contraseña nueva que cumpla la lista → «Tu cuenta está activa» → «Iniciar sesión» con esa contraseña. Si vuelves a activarla, o usas un correo que no existe, la pantalla responde igual pero no llega código (a propósito).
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
# Backend (122 pruebas) · SQLite en memoria, rápido (es la que usa el CI)
docker compose exec backend python manage.py test --settings=config.settings.test
# sin Docker: cd backend && python manage.py test --settings=config.settings.test

# Backend contra PostgreSQL, la base de producción (con el contenedor db encendido).
# Úsalo si tocas modelos, restricciones o transacciones: SQLite no se comporta igual.
docker compose run --rm --no-deps backend python manage.py test --settings=config.settings.test_postgres

# Frontend (46 pruebas)
cd frontend && npx ng test --watch=false
```

Además, cada push a la rama ejecuta las dos suites en GitHub Actions (pestaña **Actions** del repo).
