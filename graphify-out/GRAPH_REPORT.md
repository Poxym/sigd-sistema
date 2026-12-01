# Graph Report - mergewt  (2026-11-30)

## Corpus Check
- 346 files · ~368,559 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 63 file(s) not represented in the graph (top: (none) 25, .dot 25, .scss 3)

## Summary
- 1638 nodes · 2981 edges · 164 communities (49 shown, 115 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 305 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `88540b6d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Admin · pruebas de Playwright
- identidad/api/views.py
- host.js
- Config Angular (angular.json)
- Docker Compose (con Mailpit)
- Login · pantallas y componentes comunes
- Dependencias del frontend
- Login · repositorio de sesión (http y demo)
- Login · dominio y correo
- Front · repositorios y Administración
- Apps Django por contexto
- Generador de diagramas del modelo
- Admin · Usuarios
- Backend · excepciones y repositorio de periodos
- Admin · Catálogos
- Identidad · modelos y datos demo
- Usuario
- Login · pruebas de la API (acceso, código y activación)
- CI y arranque de Django
- Front · arranque e interceptor HTTP
- build-adrs.py
- Login · pruebas del servicio
- modulo-activo.service.ts
- Admin · paquete y build
- Admin · app principal (nxApp)
- crearModeloPeriodos
- Backend · enums y exportación
- Login · activación de cuenta (servicio y pruebas)
- Backend · patrón repositorio (base)
- Backend · repositorio genérico
- crearModeloUsuarios
- RepositorioPeriodosMemoria
- Backend · manejador de errores y API de periodos
- Login · repositorios en memoria y pruebas del servicio
- DesafioVerificacion
- Login · repositorio en memoria (modo demo)
- Front · servicio de sesión
- Admin · utilidades compartidas
- pdf.cjs
- ServicioPeriodos
- Front · guards y selector de módulos
- crearVistaDialogosSolicitudes
- CI del sistema Node
- crearModeloSolicitudes
- Admin · dominio y datos semilla
- Login · pantalla restablecer y estado del desafío
- Admin · repositorio y migraciones
- Login · crear contraseña, restablecer y reglas
- ref_node_fs
- inicio/index.js
- ReinicioCuentaDemoTest
- hoyLocal
- Backend · endpoint de salud
- django_db
- Backend · gestor de usuarios
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- Login · reglas de composición de contraseña
- generate-er.cjs

## God Nodes (most connected - your core abstractions)
1. `nxApp()` - 49 edges
2. `Usuario` - 47 edges
3. `@angular/core` - 39 edges
4. `ServicioAcceso` - 38 edges
5. `SesionService` - 35 edges
6. `ServicioAccesoTest` - 34 edges
7. `Periodo` - 29 edges
8. `enviarAcceso()` - 27 edges
9. `DesafioVerificacion` - 26 edges
10. `@angular/router` - 26 edges

## Surprising Connections (you probably didn't know these)
- `manejador_errores()` --uses--> `ErrorDominio`  [INFERRED]
  backend/apps/core/api/errores.py → backend/apps/core/excepciones.py
- `Periodo` --uses--> `EstadoRegistro`  [INFERRED]
  backend/apps/estructura/models.py → backend/apps/core/enums.py
- `RepositorioDjango` --uses--> `NoEncontrado`  [INFERRED]
  backend/apps/core/repositorios.py → backend/apps/core/excepciones.py
- `RepositorioMemoria` --uses--> `NoEncontrado`  [INFERRED]
  backend/apps/core/repositorios.py → backend/apps/core/excepciones.py
- `ServicioPeriodosTest` --uses--> `ReglaNegocio`  [INFERRED]
  backend/apps/estructura/tests/test_periodos.py → backend/apps/core/excepciones.py

## Import Cycles
- None detected.

## Communities (164 total, 115 thin omitted)

### Community 0 - "Admin · pruebas de Playwright"
Cohesion: 0.08
Nodes (23): entrar(), VISTAS, CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), entrar() (+15 more)

### Community 1 - "identidad/api/views.py"
Cohesion: 0.07
Nodes (20): AccesoSerializer, ActivacionSerializer, ActivarSerializer, DesafioIdSerializer, RecuperacionSerializer, RestablecerSerializer, AccesoView, ActivacionView (+12 more)

### Community 2 - "host.js"
Cohesion: 0.05
Nodes (23): NxApi, crearControladorBitacora(), exportar(), init(), render(), ADR-0006, nxBitacora(), crearModeloBitacora() (+15 more)

### Community 3 - "Config Angular (angular.json)"
Cohesion: 0.04
Nodes (47): build, serve, test, builder, configurations, defaultConfiguration, options, cli (+39 more)

### Community 4 - "Docker Compose (con Mailpit)"
Cohesion: 0.04
Nodes (46): build, command, depends_on, env_file, environment, ports, volumes, context (+38 more)

### Community 5 - "Login · pantallas y componentes comunes"
Cohesion: 0.10
Nodes (13): AccesoPage, ActivarPage, CampoCodigo, soloDigitos(), errorDeCorreo(), falloDeCodigo(), leerError(), MarcoAcceso (+5 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Login · repositorio de sesión (http y demo)"
Cohesion: 0.18
Nodes (4): CredencialesAcceso, Perfil, fallo(), SesionMemoriaRepository

### Community 8 - "Login · dominio y correo"
Cohesion: 0.11
Nodes (13): ErrorDominio, redactar_codigo(), CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, CredencialesInvalidas, DesafioInvalido, IntentosAgotados (+5 more)

### Community 9 - "Front · repositorios y Administración"
Cohesion: 0.10
Nodes (11): proveerRepositorio(), PeriodosHttpRepository, PeriodosMemoriaRepository, PeriodosRepository, cargarModulo(), ModuloAdministracion, NuevoPeriodo, Periodo (+3 more)

### Community 10 - "Apps Django por contexto"
Cohesion: 0.05
Nodes (12): AdministracionConfig, BitacoraConfig, CatalogoConfig, CoreConfig, DocentesConfig, DocumentosConfig, EstructuraConfig, IdentidadConfig (+4 more)

### Community 11 - "Generador de diagramas del modelo"
Cohesion: 0.16
Nodes (17): badge(), byName, dot(), edge(), esc(), fs, G, GROUPS (+9 more)

### Community 12 - "Admin · Usuarios"
Cohesion: 0.08
Nodes (21): crearControladorUsuarios(), abrir(), dibujarPermisos(), importar(), init(), render(), renderPermisos(), ADR-0006 (+13 more)

### Community 13 - "Backend · excepciones y repositorio de periodos"
Cohesion: 0.17
Nodes (3): Periodo, Meta, RepositorioPeriodos

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Identidad · modelos y datos demo"
Cohesion: 0.06
Nodes (10): ConVigencia, Meta, ModeloBase, Meta, PeriodosApiTest, Command, AsignacionRol, Meta (+2 more)

### Community 16 - "Usuario"
Cohesion: 0.06
Nodes (9): Usuario, Meta, has_permission(), RepositorioUsuarios, RepositorioUsuariosDjango, PerfilSesion, ServicioSesion, ServicioAccesoDjangoTest (+1 more)

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "CI y arranque de Django"
Cohesion: 0.10
Nodes (25): defaults, runs-on, steps, run, DJANGO_SETTINGS_MODULE, defaults, runs-on, steps (+17 more)

### Community 19 - "Front · arranque e interceptor HTTP"
Cohesion: 0.12
Nodes (17): App, appConfig, routes, API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO (+9 more)

### Community 20 - "build-adrs.py"
Cohesion: 0.05
Nodes (8): nuevo_id(), uuid7(), Migration, env(), env_bool(), cover(), center(), P()

### Community 21 - "Login · pruebas del servicio"
Cohesion: 0.14
Nodes (3): DesafioEmitido, enmascarar_correo(), ServicioAccesoTest

### Community 22 - "modulo-activo.service.ts"
Cohesion: 0.11
Nodes (8): ModuloActivoService, ElementoNav, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, BarraSuperior, MenuLateral, Shell

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "Admin · app principal (nxApp)"
Cohesion: 0.12
Nodes (16): nxApp(), fillPeriods(), irConFiltro(), navigate(), render(), renderAudit(), renderCatalogs(), renderHome() (+8 more)

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.11
Nodes (12): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006 (+4 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.12
Nodes (14): Alcance, EstadoCaptura, EstadoDocumento, EstadoRegistro, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo (+6 more)

### Community 30 - "crearModeloUsuarios"
Cohesion: 0.15
Nodes (10): includes(), coincide(), filtrar(), crearModeloUsuarios(), guardarCuenta(), importarCSV(), parseUserCSV(), revisarDocente() (+2 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.14
Nodes (7): manejador_errores(), PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio(), acceso_a_modulo()

### Community 33 - "Login · repositorios en memoria y pruebas del servicio"
Cohesion: 0.11
Nodes (4): RepositorioDesafiosMemoria, RepositorioUsuariosMemoria, Codigos, Reloj

### Community 34 - "DesafioVerificacion"
Cohesion: 0.14
Nodes (4): DesafioVerificacion, Meta, RepositorioDesafios, RepositorioDesafiosDjango

### Community 36 - "Front · servicio de sesión"
Cohesion: 0.13
Nodes (6): Desafio, NOMBRE_ROL, SesionService, desafioGuard(), ADR-0006, Window

### Community 37 - "Admin · utilidades compartidas"
Cohesion: 0.23
Nodes (10): esc(), fechaDMA(), fmt(), stateTag(), input(), select(), nxFormulario(), crearPreferencias() (+2 more)

### Community 38 - "pdf.cjs"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "ServicioPeriodos"
Cohesion: 0.22
Nodes (5): ConflictoVersion, NoEncontrado, ReglaNegocio, SinPermiso, ServicioPeriodos

### Community 40 - "Front · guards y selector de módulos"
Cohesion: 0.19
Nodes (7): ModuloId, invitadoGuard(), moduloGuard(), sesionGuard(), SelectorModulo, PaginaPendiente, @angular/router

### Community 41 - "crearVistaDialogosSolicitudes"
Cohesion: 0.11
Nodes (22): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearVistaSolicitudes(), pintarDetalle() (+14 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "crearModeloSolicitudes"
Cohesion: 0.23
Nodes (11): esFechaValida(), fechaLegible(), crearModeloSolicitudes(), ejecutarGestion(), registrarNueva(), revisarGestion(), revisarNueva(), v39ApplyRequest() (+3 more)

### Community 44 - "Admin · dominio y datos semilla"
Cohesion: 0.31
Nodes (6): NXD, enrichDemoSeed(), makeSeed(), CLAVE_BD, crearAlmacenLocal(), cargar()

### Community 45 - "Login · pantalla restablecer y estado del desafío"
Cohesion: 0.36
Nodes (5): EstadoDesafio, minutosEnPalabras(), mmss(), relojPorSegundo(), segundosHasta()

### Community 46 - "Admin · repositorio y migraciones"
Cohesion: 0.42
Nodes (7): idOf(), crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006, normalizeLegacyRelations(), v41Initialize()

### Community 47 - "Login · crear contraseña, restablecer y reglas"
Cohesion: 0.12
Nodes (6): COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), CrearContrasenaPage, RestablecerPage

### Community 48 - "ref_node_fs"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "inicio/index.js"
Cohesion: 0.15
Nodes (11): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+3 more)

### Community 50 - "ReinicioCuentaDemoTest"
Cohesion: 0.20
Nodes (3): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest

### Community 51 - "hoyLocal"
Cohesion: 0.17
Nodes (12): hoyLocal(), crearModeloCatalogos(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion(), v40RecordDirectHistory(), ADR-0006 (+4 more)

### Community 53 - "django_db"
Cohesion: 0.18
Nodes (5): Migration, Migration, Migration, Migration, Migration

### Community 163 - "generate-er.cjs"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

## Knowledge Gaps
- **30 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+25 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 735 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **115 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `nxApp()` connect `Admin · app principal (nxApp)` to `host.js`, `Admin · utilidades compartidas`, `crearVistaDialogosSolicitudes`, `crearModeloSolicitudes`, `Admin · dominio y datos semilla`, `Admin · Usuarios`, `Admin · repositorio y migraciones`, `Admin · Catálogos`, `inicio/index.js`, `hoyLocal`, `crearModeloPeriodos`, `crearModeloUsuarios`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `nxApp()` (e.g. with `esFechaValida()` and `fechaDMA()`) actually correct?**
  _`nxApp()` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _30 weakly-connected nodes found - possible missing edges._
- **Should `Admin · pruebas de Playwright` be split into smaller, more focused modules?**
  _Cohesion score 0.075990675990676 - nodes in this community are weakly interconnected._
- **Why does `NX` connect `host.js` to `Admin · app principal (nxApp)`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 15 inferred relationships involving `Usuario` (e.g. with `PeriodosApiTest` and `reiniciar_cuenta_demo_si_toca()`) actually correct?**
  _`Usuario` has 15 INFERRED edges - model-reasoned connections that need verification._
- **Should `identidad/api/views.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06558441558441558 - nodes in this community are weakly interconnected._