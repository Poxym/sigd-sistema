# Graph Report - sigd-sistema  (2026-11-30)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1489 nodes · 2658 edges · 159 communities (41 shown, 118 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 271 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `315aca6f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Admin · pruebas de Playwright
- Login · API de acceso (vistas y serializers)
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
- identidad/models.py
- Login · usuario y repositorio de usuarios
- Login · pruebas de la API
- CI y arranque de Django
- Front · arranque e interceptor HTTP
- ids.py
- Login · pruebas del servicio
- sesion.service.ts
- Admin · paquete y build
- Admin · app principal (nxApp)
- crearModeloPeriodos
- Backend · enums y exportación
- @angular/router
- Backend · patrón repositorio (base)
- Backend · repositorio genérico
- crearModeloUsuarios
- RepositorioPeriodosMemoria
- Backend · manejador de errores y API de periodos
- Login · repositorios en memoria y pruebas del servicio
- Login · servicio de acceso
- Admin · Inicio
- Front · servicio de sesión
- Admin · utilidades compartidas
- marca.ts
- hoyLocal
- crearVistaDialogosSolicitudes
- CI del sistema Node
- crearModeloSolicitudes
- Admin · dominio y datos semilla
- Login · pantalla restablecer y estado del desafío
- Admin · repositorio y migraciones
- Backend · pruebas de sesión
- Login · pantalla verificar
- ConVigencia
- Backend · endpoint de salud
- Backend · gestor de usuarios
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- Shell

## God Nodes (most connected - your core abstractions)
1. `nxApp()` - 49 edges
2. `Usuario` - 37 edges
3. `@angular/core` - 37 edges
4. `ServicioAcceso` - 33 edges
5. `SesionService` - 33 edges
6. `ServicioAccesoTest` - 32 edges
7. `Periodo` - 29 edges
8. `enviarAcceso()` - 27 edges
9. `@playwright/test` - 26 edges
10. `@angular/router` - 25 edges

## Surprising Connections (you probably didn't know these)
- `RepositorioDjango` --uses--> `NoEncontrado`  [INFERRED]
  backend/apps/core/repositorios.py → backend/apps/core/excepciones.py
- `RepositorioMemoria` --uses--> `NoEncontrado`  [INFERRED]
  backend/apps/core/repositorios.py → backend/apps/core/excepciones.py
- `PeriodoSerializer` --uses--> `Periodo`  [INFERRED]
  backend/apps/estructura/api/serializers.py → backend/apps/estructura/models.py
- `Periodo` --uses--> `EstadoRegistro`  [INFERRED]
  backend/apps/estructura/models.py → backend/apps/core/enums.py
- `RepositorioPeriodosDjango` --uses--> `Periodo`  [INFERRED]
  backend/apps/estructura/repositorios.py → backend/apps/estructura/models.py

## Import Cycles
- None detected.

## Communities (159 total, 118 thin omitted)

### Community 0 - "Admin · pruebas de Playwright"
Cohesion: 0.08
Nodes (23): entrar(), VISTAS, CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), entrar() (+15 more)

### Community 1 - "Login · API de acceso (vistas y serializers)"
Cohesion: 0.07
Nodes (18): AccesoSerializer, DesafioIdSerializer, RecuperacionSerializer, RestablecerSerializer, VerificarSerializer, AccesoView, DatosInvalidos, DemasiadasSolicitudes (+10 more)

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
Cohesion: 0.13
Nodes (11): ErrorAcceso, AccesoPage, CampoCodigo, soloDigitos(), errorDeCorreo(), falloDeCodigo(), leerError(), MarcoAcceso (+3 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Login · repositorio de sesión (http y demo)"
Cohesion: 0.09
Nodes (9): ModuloId, CredencialesAcceso, Desafio, Perfil, DesafioDemo, fallo(), SesionHttpRepository, SesionMemoriaRepository (+1 more)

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
Cohesion: 0.07
Nodes (26): badge(), byName, dot(), edge(), esc(), fs, G, GROUPS (+18 more)

### Community 12 - "Admin · Usuarios"
Cohesion: 0.08
Nodes (21): crearControladorUsuarios(), abrir(), dibujarPermisos(), importar(), init(), render(), renderPermisos(), ADR-0006 (+13 more)

### Community 13 - "Backend · excepciones y repositorio de periodos"
Cohesion: 0.12
Nodes (9): ConflictoVersion, NoEncontrado, ReglaNegocio, SinPermiso, Periodo, Meta, RepositorioPeriodos, ServicioPeriodos (+1 more)

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "identidad/models.py"
Cohesion: 0.08
Nodes (10): EstadoRegistro, ModeloBase, Meta, PeriodosApiTest, Command, Migration, AsignacionRol, Meta (+2 more)

### Community 16 - "Login · usuario y repositorio de usuarios"
Cohesion: 0.08
Nodes (10): Usuario, Meta, acceso_a_modulo(), has_permission(), RepositorioDesafiosDjango, RepositorioUsuarios, RepositorioUsuariosDjango, PerfilSesion (+2 more)

### Community 17 - "Login · pruebas de la API"
Cohesion: 0.12
Nodes (7): AccesoConCodigoTest, BaseAcceso, codigo_del_ultimo_correo(), CsrfTest, LimitePorIPTest, otro_codigo(), RecuperacionTest

### Community 18 - "CI y arranque de Django"
Cohesion: 0.09
Nodes (25): defaults, runs-on, steps, run, DJANGO_SETTINGS_MODULE, defaults, runs-on, steps (+17 more)

### Community 19 - "Front · arranque e interceptor HTTP"
Cohesion: 0.14
Nodes (13): App, appConfig, API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, CODIGO_DEMO (+5 more)

### Community 20 - "ids.py"
Cohesion: 0.09
Nodes (7): nuevo_id(), uuid7(), Migration, Migration, Migration, env(), env_bool()

### Community 22 - "sesion.service.ts"
Cohesion: 0.14
Nodes (8): ModuloActivoService, ElementoNav, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, NOMBRE_ROL, BarraSuperior, MenuLateral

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
Cohesion: 0.13
Nodes (13): Alcance, EstadoCaptura, EstadoDocumento, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo, TipoDocumento (+5 more)

### Community 27 - "@angular/router"
Cohesion: 0.19
Nodes (8): routes, invitadoGuard(), moduloGuard(), sesionGuard(), desafioGuard(), SelectorModulo, PaginaPendiente, @angular/router

### Community 30 - "crearModeloUsuarios"
Cohesion: 0.15
Nodes (10): includes(), coincide(), filtrar(), crearModeloUsuarios(), guardarCuenta(), importarCSV(), parseUserCSV(), revisarDocente() (+2 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.20
Nodes (6): manejador_errores(), PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "Login · repositorios en memoria y pruebas del servicio"
Cohesion: 0.10
Nodes (4): RepositorioDesafiosMemoria, RepositorioUsuariosMemoria, Codigos, Reloj

### Community 34 - "Login · servicio de acceso"
Cohesion: 0.15
Nodes (5): DesafioEmitido, DesafioVerificacion, Meta, RepositorioDesafios, ServicioAcceso

### Community 35 - "Admin · Inicio"
Cohesion: 0.15
Nodes (11): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+3 more)

### Community 36 - "Front · servicio de sesión"
Cohesion: 0.17
Nodes (3): SesionService, ADR-0006, Window

### Community 37 - "Admin · utilidades compartidas"
Cohesion: 0.23
Nodes (10): esc(), fechaDMA(), fmt(), stateTag(), input(), select(), nxFormulario(), crearPreferencias() (+2 more)

### Community 40 - "hoyLocal"
Cohesion: 0.17
Nodes (12): hoyLocal(), crearModeloCatalogos(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion(), v40RecordDirectHistory(), ADR-0006 (+4 more)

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
Cohesion: 0.14
Nodes (6): EstadoDesafio, minutosEnPalabras(), mmss(), relojPorSegundo(), segundosHasta(), RestablecerPage

### Community 46 - "Admin · repositorio y migraciones"
Cohesion: 0.42
Nodes (7): idOf(), crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006, normalizeLegacyRelations(), v41Initialize()

## Knowledge Gaps
- **30 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+25 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 672 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **118 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NX` connect `host.js` to `Admin · app principal (nxApp)`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `nxApp()` (e.g. with `esFechaValida()` and `fechaDMA()`) actually correct?**
  _`nxApp()` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _30 weakly-connected nodes found - possible missing edges._
- **Should `Admin · pruebas de Playwright` be split into smaller, more focused modules?**
  _Cohesion score 0.075990675990676 - nodes in this community are weakly interconnected._
- **Why does `NxApi` connect `host.js` to `Front · servicio de sesión`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `Usuario` (e.g. with `PeriodosApiTest` and `Command`) actually correct?**
  _`Usuario` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `Login · API de acceso (vistas y serializers)` be split into smaller, more focused modules?**
  _Cohesion score 0.07265306122448979 - nodes in this community are weakly interconnected._