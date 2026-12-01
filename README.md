# SIGD · Plan integrado en Django/Angular

El sistema reúne el marco Django/Angular del PR #1 con el Plan de Trabajo original de The Seven. Angular gestiona el acceso y las rutas; Django protege y adapta las peticiones; el dominio Node mantiene las reglas, la identidad y las transacciones sobre la base canónica. Esta es una integración funcional de transición. El Plan conserva su interfaz; la migración de su dominio a Python y de su UI a componentes Angular nativos queda explícitamente pendiente.

Los otros módulos conservan el avance de sus equipos, incluidos los marcadores de las rutas todavía no implementadas. El sistema Node previo sigue disponible; su documentación está en [README-node.md](README-node.md).

## Ejecutar la integración

Requiere Docker Compose. Clonar los repositorios como carpetas hermanas:

```powershell
git clone https://github.com/Poxym/sigd-sistema.git
git clone https://github.com/Poxym/sigd-postgres.git
cd sigd-sistema
Copy-Item .env.example .env
# Cambiar POSTGRES_PASSWORD y la misma contraseña en DATABASE_URL.
# Cambiar DJANGO_SECRET_KEY por un valor aleatorio propio.
# Para una base vacía de demostración, poner SIGD_DEMO=1.
docker compose up --build
```

Abrir `http://localhost:4200`. El acceso es Angular y las operaciones del Plan pasan por Django. La salud se consulta en `http://localhost:4200/api/salud/`. El dominio y PostgreSQL no publican puertos en este Compose.

La demostración crea exclusivamente cuentas sintéticas `.example`: `209` docente; `118` docente y jefatura; `001` Administración; `100` Vicerrectoría; `000` coordinación. Clave de desarrollo: `Unistmo#2026`. No activar la semilla sobre una base institucional ni usar esas credenciales en producción. Sin semilla o cuentas previamente provisionadas no hay usuarios de acceso.

El migrador se construye desde `../sigd-postgres/Dockerfile.migrations`, aplica sus SQL una sola vez y crea `sigd_control` antes de que Django ejecute `migrate`. `public` contiene las 58 tablas canónicas y 90 FK; Django migra sus tablas técnicas/experimentales a `sigd_control`. No ejecutar las migraciones del esqueleto sobre `public` ni sembrar una segunda identidad con `sembrar_demo` de Django. El comando queda deshabilitado en el sistema integrado.

Si ya se migró el esqueleto Django sobre una base anterior, respaldar y diagnosticar antes de continuar: el migrador rechaza `public.users` incompatible y no elimina ni renombra datos automáticamente. El volumen de evidencias conserva los archivos fuera de las tablas.

## Sin Docker, para desarrollo

Con PostgreSQL ya migrado, ejecutar el dominio desde la raíz con `DB_PROVIDER=postgres`, `DATABASE_URL` que apunte al host real y `PORT=4201`. Para una comprobación aislada puede usarse `DB_PROVIDER=sqlite`, `SIGD_DEMO=1` y un `DATA_DIR` separado. Después instalar `backend/requirements/dev.txt`, configurar Django y ejecutar `python manage.py migrate` y `python manage.py runserver` dentro de `backend`. Finalmente usar `npm ci` y `npm start` dentro de `frontend`.

`SIGD_DOMAIN_URL=http://127.0.0.1:4201` une Django con el dominio local. Si Django usa PostgreSQL, mantener `DJANGO_DB_SCHEMA=sigd_control`; para un control técnico local aislado puede usarse `DB_ENGINE=sqlite`. La UI siempre usa la misma cookie canónica del dominio, no las cuentas del ORM técnico.

Firebase continúa como proveedor alternativo del dominio y comparte el esquema lógico. Su configuración y emuladores están en [sigd-firebase](https://github.com/Poxym/sigd-firebase). El Compose entregado usa PostgreSQL; no replica datos a Firebase y no cambia de proveedor automáticamente ante un fallo.

## Pruebas y documentación

```powershell
npm.cmd test
# Con PostgreSQL real configurado:
npm.cmd run test:provider
```

En `backend`, ejecutar `python manage.py test` con `DJANGO_SETTINGS_MODULE=config.settings.test`. Las pruebas de integración arrancan un dominio real en una base aislada. En `frontend`, `npm test -- --watch=false` y `npm run build` verifican Angular. La CI añade migraciones repetidas, contrato/FK físicas, aislamiento de esquemas y navegador real sobre PostgreSQL 17.

- [Resultados y ejecuciones](docs/VALIDACION_INTEGRACION.md).
- [Revisión del trabajo recibido y del login](docs/REVISION_DJANGO.md).
- [ADR-010 · integración y acceso](docs/adr/ADR-010_Integracion_Django_Plan_PostgreSQL.pdf).
- [ADR-011 · modelo entidad-relación](docs/adr/ADR-011_Modelo_Entidad_Relacion_SIGD.pdf).
- [Diagrama E-R y relacional, 11 láminas](modelo/integracion/SIGD_ER_INTEGRADO.pdf), [Mermaid](modelo/integracion/SIGD_ER_COMPLETO.mmd) y [Draw.io](modelo/integracion/SIGD_ER_EDITABLE.drawio).

La publicación del código no implica despliegue institucional ni ratificación de los ADR por los cuatro equipos. La configuración de desarrollo no es una configuración productiva de TLS, secretos o limitación distribuida.
