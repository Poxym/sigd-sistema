# Graph Report - repo  (2026-12-04)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1838 nodes · 3455 edges · 182 communities (56 shown, 126 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 392 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Admin · pruebas de Playwright
- identidad/api/views.py
- Admin · montaje en el SIGD (host.js)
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
- Identidad · usuario, repositorios y servicios
- Login · pruebas de la API (acceso, código y activación)
- CI y arranque de Django
- Front · arranque e interceptor HTTP
- Herramientas · ADRs (build-adrs.py)
- Login · pruebas del servicio
- Front · módulo activo y barra superior
- Admin · paquete y build
- Admin · app principal (nxApp)
- Admin · Periodos (modelo)
- Backend · enums y exportación
- ServicioAccesoDjangoTest
- Backend · patrón repositorio (base)
- Backend · repositorio genérico
- Admin · Usuarios (modelo)
- Backend · repositorio de periodos en memoria
- Backend · manejador de errores y API de periodos
- ServicioActivacionTest
- Identidad · repositorio de usuarios (Django) y sus pruebas
- Login · repositorio en memoria (modo demo)
- Front · servicio de sesión
- ServicioAcceso
- Herramientas · PDF (pdf.cjs)
- Identidad · migraciones y vigencia
- Front · guards y selector de módulos
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- Admin · Solicitudes (modelo)
- Admin · dominio y datos semilla
- Login · pantalla restablecer y estado del desafío
- test_demo.py
- Login · crear contraseña, restablecer y reglas
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- Admin · fechas (hoyLocal)
- Backend · endpoint de salud
- Backend · ids (UUID v7) y migraciones iniciales
- Backend · gestor de usuarios
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- Login · reglas de composición de contraseña
- Herramientas · diagrama E-R (generate-er.cjs)
- Identidad · pruebas del alta de usuarios (servicio)
- Identidad · pruebas de la API de alta de usuarios
- Identidad · alta con rol y duplicados (repositorio)
- test_periodos.py
- Backend · arranque de Django y herramientas
- Backend · configuración (settings)
- identidad/repositorios.py
- Login · pruebas de sesión
- crear_servicio_acceso
- VistaAccesoPublica
- permisos.py
- UsuarioSerializer
- SesionView
- CuentaActivaConRolTest
- Identidad · pruebas de los roles iniciales
- PeriodosApiTest
- DemasiadasSolicitudes

## God Nodes (most connected - your core abstractions)
1. `Usuario` - 71 edges
2. `nxApp()` - 51 edges
3. `ServicioAcceso` - 41 edges
4. `@angular/core` - 39 edges
5. `Rol` - 37 edges
6. `SesionService` - 35 edges
7. `ServicioAccesoTest` - 34 edges
8. `RepositorioUsuariosDjango` - 34 edges
9. `AltaUsuarioTest` - 32 edges
10. `Periodo` - 29 edges

## Surprising Connections (you probably didn't know these)
- `AccesoView` --uses--> `AccesoSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `ActivarView` --uses--> `ActivarSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `UsuariosView` --uses--> `AltaUsuarioSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `ReenviarCodigoView` --uses--> `DesafioIdSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `RecuperacionView` --uses--> `RecuperacionSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py

## Import Cycles
- None detected.

## Communities (182 total, 126 thin omitted)

### Community 0 - "Admin · pruebas de Playwright"
Cohesion: 0.06
Nodes (30): entrar(), VISTAS, CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), entrar() (+22 more)

### Community 1 - "identidad/api/views.py"
Cohesion: 0.15
Nodes (6): AccesoSerializer, ActivarSerializer, AltaUsuarioSerializer, DesafioIdSerializer, RecuperacionSerializer, RestablecerSerializer

### Community 2 - "Admin · montaje en el SIGD (host.js)"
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
Cohesion: 0.12
Nodes (12): ErrorDominio, redactar_codigo(), CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, CredencialesInvalidas, DesafioInvalido, IntentosAgotados (+4 more)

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
Cohesion: 0.06
Nodes (35): CODIGO_DE, crearCuentasHttp(), darDeAlta(), listar(), cuentaDesdeApi(), ETIQUETA_DE, etiquetaDeRoles(), ADR-0006 (+27 more)

### Community 13 - "Backend · excepciones y repositorio de periodos"
Cohesion: 0.12
Nodes (5): EstadoRegistro, Periodo, Meta, RepositorioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Identidad · modelos y datos demo"
Cohesion: 0.12
Nodes (6): ModeloBase, Meta, AsignacionRol, Meta, Rol, Meta

### Community 16 - "Identidad · usuario, repositorios y servicios"
Cohesion: 0.08
Nodes (5): Usuario, Meta, _error_de_duplicado(), RepositorioUsuarios, PerfilSesion

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "CI y arranque de Django"
Cohesion: 0.08
Nodes (33): defaults, env, runs-on, services, steps, run, DJANGO_SETTINGS_MODULE, POSTGRES_DB (+25 more)

### Community 19 - "Front · arranque e interceptor HTTP"
Cohesion: 0.12
Nodes (17): App, appConfig, routes, API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO (+9 more)

### Community 20 - "Herramientas · ADRs (build-adrs.py)"
Cohesion: 0.11
Nodes (3): cover(), center(), P()

### Community 22 - "Front · módulo activo y barra superior"
Cohesion: 0.11
Nodes (8): ModuloActivoService, ElementoNav, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, BarraSuperior, MenuLateral, Shell

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "Admin · app principal (nxApp)"
Cohesion: 0.09
Nodes (27): FUENTE_CUENTAS, esc(), fechaDMA(), fmt(), stateTag(), nxApp(), fillPeriods(), input() (+19 more)

### Community 25 - "Admin · Periodos (modelo)"
Cohesion: 0.11
Nodes (12): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006 (+4 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.13
Nodes (13): Alcance, EstadoCaptura, EstadoDocumento, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo, TipoDocumento (+5 more)

### Community 27 - "ServicioAccesoDjangoTest"
Cohesion: 0.16
Nodes (3): RepositorioDesafiosDjango, _normalizar(), ServicioAccesoDjangoTest

### Community 28 - "Backend · patrón repositorio (base)"
Cohesion: 0.16
Nodes (3): NoEncontrado, RepositorioDjango, RepositorioPeriodosDjango

### Community 30 - "Admin · Usuarios (modelo)"
Cohesion: 0.14
Nodes (12): hoyLocal(), crearModeloUsuarios(), guardarCuenta(), historialAdscripcion(), historialCarrera(), importarCSV(), parseUserCSV(), revisar() (+4 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.20
Nodes (6): manejador_errores(), PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "ServicioActivacionTest"
Cohesion: 0.11
Nodes (4): RepositorioDesafiosMemoria, Codigos, Reloj, ServicioActivacionTest

### Community 34 - "Identidad · repositorio de usuarios (Django) y sus pruebas"
Cohesion: 0.14
Nodes (3): RepositorioUsuariosDjango, BusquedasTest, ListarConRolesTest

### Community 36 - "Front · servicio de sesión"
Cohesion: 0.13
Nodes (6): Desafio, NOMBRE_ROL, SesionService, desafioGuard(), ADR-0006, Window

### Community 37 - "ServicioAcceso"
Cohesion: 0.13
Nodes (6): DesafioEmitido, DesafioVerificacion, Meta, RepositorioDesafios, hash_codigo(), ServicioAcceso

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "Identidad · migraciones y vigencia"
Cohesion: 0.10
Nodes (7): ConVigencia, Meta, Migration, Migration, Migration, Migration, Migration

### Community 40 - "Front · guards y selector de módulos"
Cohesion: 0.19
Nodes (7): ModuloId, invitadoGuard(), moduloGuard(), sesionGuard(), SelectorModulo, PaginaPendiente, @angular/router

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.11
Nodes (22): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearVistaSolicitudes(), pintarDetalle() (+14 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "Admin · Solicitudes (modelo)"
Cohesion: 0.17
Nodes (14): esFechaValida(), fechaLegible(), includes(), coincide(), crearModeloSolicitudes(), ejecutarGestion(), filtrar(), registrarNueva() (+6 more)

### Community 44 - "Admin · dominio y datos semilla"
Cohesion: 0.31
Nodes (6): NXD, enrichDemoSeed(), makeSeed(), CLAVE_BD, crearAlmacenLocal(), cargar()

### Community 45 - "Login · pantalla restablecer y estado del desafío"
Cohesion: 0.36
Nodes (5): EstadoDesafio, minutosEnPalabras(), mmss(), relojPorSegundo(), segundosHasta()

### Community 46 - "test_demo.py"
Cohesion: 0.13
Nodes (3): Command, Migration, Migration

### Community 47 - "Login · crear contraseña, restablecer y reglas"
Cohesion: 0.12
Nodes (6): COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), CrearContrasenaPage, RestablecerPage

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.14
Nodes (13): irConFiltro(), navigate(), crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio() (+5 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.20
Nodes (3): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest

### Community 51 - "Admin · fechas (hoyLocal)"
Cohesion: 0.16
Nodes (14): idOf(), crearModeloCatalogos(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion(), v40RecordDirectHistory(), ADR-0006 (+6 more)

### Community 53 - "Backend · ids (UUID v7) y migraciones iniciales"
Cohesion: 0.21
Nodes (3): nuevo_id(), uuid7(), Migration

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 167 - "test_periodos.py"
Cohesion: 0.36
Nodes (4): ConflictoVersion, ReglaNegocio, SinPermiso, ServicioPeriodos

### Community 170 - "identidad/repositorios.py"
Cohesion: 0.13
Nodes (4): RepositorioUsuariosMemoria, ServicioUsuarios, _cuenta(), ListaUsuariosTest

### Community 172 - "crear_servicio_acceso"
Cohesion: 0.19
Nodes (6): DatosInvalidos, _desafio(), RecuperacionView, ReenviarCodigoView, _validar(), crear_servicio_acceso()

### Community 173 - "VistaAccesoPublica"
Cohesion: 0.19
Nodes (6): ActivacionSerializer, AccesoView, ActivacionView, ActivarView, RestablecerView, VistaAccesoPublica

### Community 174 - "permisos.py"
Cohesion: 0.24
Nodes (3): acceso_a_modulo(), has_permission(), ServicioSesion

### Community 175 - "UsuarioSerializer"
Cohesion: 0.22
Nodes (3): UsuarioSerializer, UsuariosView, crear_servicio_usuarios()

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 795 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **126 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NX` connect `Admin · montaje en el SIGD (host.js)` to `Admin · app principal (nxApp)`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `Usuario` (e.g. with `PeriodosApiTest` and `reiniciar_cuenta_demo_si_toca()`) actually correct?**
  _`Usuario` has 23 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `Admin · pruebas de Playwright` be split into smaller, more focused modules?**
  _Cohesion score 0.06037000973709834 - nodes in this community are weakly interconnected._
- **Why does `NxApi` connect `Admin · montaje en el SIGD (host.js)` to `Front · servicio de sesión`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `nxApp()` (e.g. with `esFechaValida()` and `fechaDMA()`) actually correct?**
  _`nxApp()` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `identidad/api/views.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14619883040935672 - nodes in this community are weakly interconnected._