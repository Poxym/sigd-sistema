# Graph Report - repo  (2026-12-05)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1839 nodes · 3392 edges · 183 communities (57 shown, 126 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 329 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Admin · pruebas de Playwright
- Identidad · serializers de la API
- Admin · Bitácora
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
- Periodo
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
- crearModeloPeriodos
- Backend · enums y exportación
- .solicitar_activacion
- nxApp
- host.js
- Admin · Usuarios (modelo)
- cuentas-http.js
- Backend · manejador de errores y API de periodos
- Login · desafíos en memoria (pruebas)
- Identidad · repositorio de usuarios (Django) y sus pruebas
- Login · repositorio en memoria (modo demo)
- Front · servicio de sesión
- ServicioAcceso
- Herramientas · PDF (pdf.cjs)
- test_periodos.py
- Front · guards y selector de módulos
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- idOf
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
- sigd.js
- manage.py
- Backend · configuración (settings)
- identidad/repositorios.py
- Login · pruebas de sesión
- crear_servicio_acceso
- crearVistaPeriodos
- permisos.py
- UsuarioSerializer
- VistaAccesoPublica
- CuentaActivaConRolTest
- Identidad · pruebas de los roles iniciales
- periodos/index.js
- ConVigencia
- NX

## God Nodes (most connected - your core abstractions)
1. `Usuario` - 59 edges
2. `nxApp()` - 51 edges
3. `ServicioAcceso` - 39 edges
4. `@angular/core` - 39 edges
5. `SesionService` - 35 edges
6. `ServicioAccesoTest` - 34 edges
7. `RepositorioUsuariosDjango` - 30 edges
8. `enviarAcceso()` - 29 edges
9. `Periodo` - 28 edges
10. `@playwright/test` - 28 edges

## Surprising Connections (you probably didn't know these)
- `AccesoView` --uses--> `AccesoSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `ActivacionView` --uses--> `ActivacionSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `ActivarView` --uses--> `ActivarSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `UsuariosView` --uses--> `AltaUsuarioSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `ReenviarCodigoView` --uses--> `DesafioIdSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py

## Import Cycles
- None detected.

## Communities (183 total, 126 thin omitted)

### Community 0 - "Admin · pruebas de Playwright"
Cohesion: 0.06
Nodes (30): entrar(), VISTAS, CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), entrar() (+22 more)

### Community 1 - "Identidad · serializers de la API"
Cohesion: 0.15
Nodes (7): AccesoSerializer, ActivacionSerializer, ActivarSerializer, AltaUsuarioSerializer, DesafioIdSerializer, RecuperacionSerializer, RestablecerSerializer

### Community 2 - "Admin · Bitácora"
Cohesion: 0.14
Nodes (10): crearControladorBitacora(), exportar(), init(), render(), ADR-0006, nxBitacora(), crearModeloBitacora(), ADR-0006 (+2 more)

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
Nodes (14): ConflictoVersion, ErrorDominio, SinPermiso, CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, CredencialesInvalidas, DesafioInvalido (+6 more)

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
Cohesion: 0.07
Nodes (24): crearControladorUsuarios(), abrir(), dibujarPermisos(), guardar(), guardarEnSigd(), importar(), init(), recargar() (+16 more)

### Community 13 - "Periodo"
Cohesion: 0.05
Nodes (11): NoEncontrado, Repositorio, RepositorioDjango, RepositorioMemoria, Periodo, Meta, RepositorioPeriodos, RepositorioPeriodosDjango (+3 more)

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 16 - "Identidad · usuario, repositorios y servicios"
Cohesion: 0.11
Nodes (4): Usuario, Meta, RepositorioUsuarios, ServicioUsuarios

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
Cohesion: 0.15
Nodes (14): FUENTE_CUENTAS, esc(), fechaDMA(), fmt(), stateTag(), input(), select(), nxFormulario() (+6 more)

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.20
Nodes (3): CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.12
Nodes (14): Alcance, EstadoCaptura, EstadoDocumento, EstadoRegistro, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo (+6 more)

### Community 28 - "nxApp"
Cohesion: 0.13
Nodes (15): nxApp(), fillPeriods(), irConFiltro(), navigate(), render(), renderAudit(), renderCatalogs(), renderHome() (+7 more)

### Community 30 - "Admin · Usuarios (modelo)"
Cohesion: 0.12
Nodes (15): esFechaValida(), fechaLegible(), hoyLocal(), revisarGestion(), revisarNueva(), crearModeloUsuarios(), guardarCuenta(), historialAdscripcion() (+7 more)

### Community 31 - "cuentas-http.js"
Cohesion: 0.19
Nodes (12): CODIGO_DE, crearCuentasHttp(), darDeAlta(), listar(), cuentaDesdeApi(), ETIQUETA_DE, etiquetaDeRoles(), ADR-0006 (+4 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.18
Nodes (6): manejador_errores(), PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "Login · desafíos en memoria (pruebas)"
Cohesion: 0.14
Nodes (3): RepositorioDesafiosMemoria, Codigos, Reloj

### Community 34 - "Identidad · repositorio de usuarios (Django) y sus pruebas"
Cohesion: 0.15
Nodes (3): RepositorioUsuariosDjango, BusquedasTest, ListarConRolesTest

### Community 36 - "Front · servicio de sesión"
Cohesion: 0.13
Nodes (6): Desafio, NOMBRE_ROL, SesionService, desafioGuard(), ADR-0006, Window

### Community 37 - "ServicioAcceso"
Cohesion: 0.09
Nodes (8): redactar_codigo(), DesafioEmitido, DesafioVerificacion, Meta, RepositorioDesafios, enmascarar_correo(), hash_codigo(), ServicioAcceso

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "test_periodos.py"
Cohesion: 0.09
Nodes (8): ModeloBase, Meta, PeriodosApiTest, Migration, Migration, Migration, Migration, Migration

### Community 40 - "Front · guards y selector de módulos"
Cohesion: 0.19
Nodes (7): ModuloId, invitadoGuard(), moduloGuard(), sesionGuard(), SelectorModulo, PaginaPendiente, @angular/router

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.11
Nodes (22): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearVistaSolicitudes(), pintarDetalle() (+14 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "idOf"
Cohesion: 0.20
Nodes (14): idOf(), crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006, normalizeLegacyRelations(), v41Initialize(), crearModeloSolicitudes() (+6 more)

### Community 44 - "Admin · dominio y datos semilla"
Cohesion: 0.31
Nodes (6): NXD, enrichDemoSeed(), makeSeed(), CLAVE_BD, crearAlmacenLocal(), cargar()

### Community 45 - "Login · pantalla restablecer y estado del desafío"
Cohesion: 0.36
Nodes (5): EstadoDesafio, minutosEnPalabras(), mmss(), relojPorSegundo(), segundosHasta()

### Community 46 - "test_demo.py"
Cohesion: 0.12
Nodes (3): Command, Migration, Migration

### Community 47 - "Login · crear contraseña, restablecer y reglas"
Cohesion: 0.12
Nodes (6): COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), CrearContrasenaPage, RestablecerPage

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.15
Nodes (11): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+3 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.20
Nodes (3): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest

### Community 51 - "Admin · fechas (hoyLocal)"
Cohesion: 0.17
Nodes (10): includes(), crearModeloCatalogos(), coincide(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion(), v40RecordDirectHistory() (+2 more)

### Community 53 - "Backend · ids (UUID v7) y migraciones iniciales"
Cohesion: 0.21
Nodes (3): nuevo_id(), uuid7(), Migration

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 167 - "sigd.js"
Cohesion: 0.23
Nodes (10): isActive(), MOD, nav(), navItems(), NAVS, open(), out(), render() (+2 more)

### Community 170 - "identidad/repositorios.py"
Cohesion: 0.11
Nodes (7): ReglaNegocio, Rol, Meta, _error_de_duplicado(), RepositorioUsuariosMemoria, _cuenta(), ListaUsuariosTest

### Community 172 - "crear_servicio_acceso"
Cohesion: 0.12
Nodes (10): AccesoView, ActivacionView, ActivarView, DatosInvalidos, _desafio(), ReenviarCodigoView, RestablecerView, _servicio_sesion() (+2 more)

### Community 173 - "crearVistaPeriodos"
Cohesion: 0.29
Nodes (4): crearVistaPeriodos(), llenar(), renderResumen(), ADR-0006

### Community 174 - "permisos.py"
Cohesion: 0.18
Nodes (4): acceso_a_modulo(), has_permission(), PerfilSesion, ServicioSesion

### Community 175 - "UsuarioSerializer"
Cohesion: 0.27
Nodes (3): UsuarioSerializer, UsuariosView, crear_servicio_usuarios()

### Community 176 - "VistaAccesoPublica"
Cohesion: 0.15
Nodes (4): DemasiadasSolicitudes, RecuperacionView, SesionView, VistaAccesoPublica

### Community 179 - "periodos/index.js"
Cohesion: 0.43
Nodes (5): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos()

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 796 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **126 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NX` connect `NX` to `nxApp`, `host.js`, `sigd.js`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `Usuario` (e.g. with `reiniciar_cuenta_demo_si_toca()` and `Command`) actually correct?**
  _`Usuario` has 11 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `Admin · pruebas de Playwright` be split into smaller, more focused modules?**
  _Cohesion score 0.06037000973709834 - nodes in this community are weakly interconnected._
- **Why does `NxApi` connect `NX` to `Front · servicio de sesión`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `nxApp()` (e.g. with `esFechaValida()` and `fechaDMA()`) actually correct?**
  _`nxApp()` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `Identidad · serializers de la API` be split into smaller, more focused modules?**
  _Cohesion score 0.14619883040935672 - nodes in this community are weakly interconnected._