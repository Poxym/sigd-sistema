# Graph Report - sigd-sistema  (2026-12-06)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1927 nodes · 3633 edges · 186 communities (54 shown, 132 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 381 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c924cc56`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Admin · ayudantes de las pruebas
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
- Backend · modelo base y migraciones
- Identidad · modelo Usuario y su repositorio
- Login · pruebas de la API (acceso, código y activación)
- CI y arranque de Django
- Front · arranque e interceptor HTTP
- Herramientas · ADRs (build-adrs.py)
- Admin · Catálogos (modelo)
- Front · rutas, guards y módulo activo
- Admin · paquete y build
- Admin · app principal (nxApp)
- crearModeloPeriodos
- Backend · enums y exportación
- ServicioAccesoTest
- nxApp
- ServicioAcceso
- Admin · Usuarios (modelo)
- cuentas-http.js
- Backend · manejador de errores y API de periodos
- Login · desafíos en memoria (pruebas)
- RepositorioUsuariosDjango
- Backend · repositorio genérico
- Front · servicio de sesión
- RepositorioUsuarios
- Herramientas · PDF (pdf.cjs)
- identidad/repositorios.py
- identidad/models.py
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- idOf
- ServicioActivacionTest
- @angular/router
- sesion/reglas-contrasena.ts
- RestablecerPage
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- crearVistaDialogosSolicitudes
- Backend · endpoint de salud
- Backend · ids (UUID v7) y migraciones iniciales
- utilidades.js
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- CampoCodigo
- Herramientas · diagrama E-R (generate-er.cjs)
- AltaUsuarioTest
- Identidad · pruebas de la API de alta de usuarios
- ComposicionValidator
- AccesoPage
- Backend · configuración (settings)
- .codigos_de_rol_vigentes
- SesionTest
- crear_servicio_acceso
- ActivarPage
- RecuperarPage
- UsuarioSerializer
- SesionView
- PeriodosApiTest
- Identidad · pruebas de los roles iniciales
- DemasiadasSolicitudes
- enmascarar_correo
- errores.py
- GestorUsuarios

## God Nodes (most connected - your core abstractions)
1. `Usuario` - 59 edges
2. `nxApp()` - 51 edges
3. `@angular/core` - 38 edges
4. `ServicioAccesoTest` - 34 edges
5. `RepositorioUsuariosDjango` - 34 edges
6. `SesionService` - 34 edges
7. `AltaUsuarioTest` - 30 edges
8. `ServicioAcceso` - 30 edges
9. `enviarAcceso()` - 29 edges
10. `Periodo` - 28 edges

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

## Communities (186 total, 132 thin omitted)

### Community 0 - "Admin · ayudantes de las pruebas"
Cohesion: 0.06
Nodes (30): entrar(), VISTAS, CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), entrar() (+22 more)

### Community 1 - "Identidad · serializers de la API"
Cohesion: 0.13
Nodes (8): AccesoSerializer, ActivacionSerializer, ActivarSerializer, AltaUsuarioSerializer, DesafioIdSerializer, EdicionUsuarioSerializer, RecuperacionSerializer, RestablecerSerializer

### Community 2 - "Admin · Bitácora"
Cohesion: 0.05
Nodes (23): NxApi, crearControladorBitacora(), exportar(), init(), render(), ADR-0006, nxBitacora(), crearModeloBitacora() (+15 more)

### Community 3 - "Config Angular (angular.json)"
Cohesion: 0.04
Nodes (47): build, serve, test, builder, configurations, defaultConfiguration, options, cli (+39 more)

### Community 4 - "Docker Compose (con Mailpit)"
Cohesion: 0.04
Nodes (46): build, command, depends_on, env_file, environment, ports, volumes, context (+38 more)

### Community 5 - "Login · pantallas y componentes comunes"
Cohesion: 0.18
Nodes (14): ErrorAcceso, NOMBRE_ROL, errorDeCorreo(), falloDeCodigo(), leerError(), EstadoDesafio, MarcoAcceso, ReglasContrasena (+6 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Login · repositorio de sesión (http y demo)"
Cohesion: 0.09
Nodes (7): CredencialesAcceso, Desafio, Perfil, fallo(), SesionHttpRepository, SesionMemoriaRepository, SesionRepository

### Community 8 - "Login · dominio y correo"
Cohesion: 0.11
Nodes (13): ErrorDominio, redactar_codigo(), redactar_invitacion(), CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, CorreoNoEnviado, CredencialesInvalidas (+5 more)

### Community 9 - "Front · repositorios y Administración"
Cohesion: 0.09
Nodes (12): proveerRepositorio(), PeriodosHttpRepository, PeriodosMemoriaRepository, PeriodosRepository, cargarModulo(), ModuloAdministracion, NuevoPeriodo, Periodo (+4 more)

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
Cohesion: 0.09
Nodes (10): ConflictoVersion, NoEncontrado, ReglaNegocio, SinPermiso, Periodo, Meta, RepositorioPeriodos, RepositorioPeriodosMemoria (+2 more)

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Backend · modelo base y migraciones"
Cohesion: 0.13
Nodes (3): Command, Migration, Migration

### Community 16 - "Identidad · modelo Usuario y su repositorio"
Cohesion: 0.06
Nodes (9): Usuario, Meta, _error_de_duplicado(), RepositorioUsuariosMemoria, _normalizar(), ServicioUsuarios, _cuenta(), _cuenta() (+1 more)

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "CI y arranque de Django"
Cohesion: 0.07
Nodes (35): defaults, env, runs-on, services, steps, run, DJANGO_SETTINGS_MODULE, POSTGRES_DB (+27 more)

### Community 19 - "Front · arranque e interceptor HTTP"
Cohesion: 0.14
Nodes (15): App, appConfig, API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, CODIGO_DEMO (+7 more)

### Community 20 - "Herramientas · ADRs (build-adrs.py)"
Cohesion: 0.12
Nodes (3): cover(), center(), P()

### Community 21 - "Admin · Catálogos (modelo)"
Cohesion: 0.16
Nodes (15): esFechaValida(), fechaLegible(), hoyLocal(), crearModeloCatalogos(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion() (+7 more)

### Community 22 - "Front · rutas, guards y módulo activo"
Cohesion: 0.11
Nodes (9): ModuloActivoService, ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, BarraSuperior, MenuLateral (+1 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "Admin · app principal (nxApp)"
Cohesion: 0.14
Nodes (12): NXD, FUENTE_CUENTAS, enrichDemoSeed(), makeSeed(), nxFormulario(), CLAVE_BD, crearAlmacenLocal(), cargar() (+4 more)

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.11
Nodes (12): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006 (+4 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.13
Nodes (13): Alcance, EstadoCaptura, EstadoDocumento, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo, TipoDocumento (+5 more)

### Community 28 - "nxApp"
Cohesion: 0.13
Nodes (15): nxApp(), fillPeriods(), irConFiltro(), navigate(), render(), renderAudit(), renderCatalogs(), renderHome() (+7 more)

### Community 29 - "ServicioAcceso"
Cohesion: 0.15
Nodes (5): DesafioEmitido, DesafioVerificacion, Meta, hash_codigo(), ServicioAcceso

### Community 30 - "Admin · Usuarios (modelo)"
Cohesion: 0.13
Nodes (9): includes(), coincide(), filtrar(), crearModeloUsuarios(), guardarCuenta(), importarCSV(), parseUserCSV(), revisarDocente() (+1 more)

### Community 31 - "cuentas-http.js"
Cohesion: 0.18
Nodes (15): CODIGO_DE, crearCuentasHttp(), darDeAlta(), editar(), enviar(), fallo(), listar(), cuentaDesdeApi() (+7 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.14
Nodes (8): PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio(), acceso_a_modulo(), has_permission(), ServicioSesion

### Community 33 - "Login · desafíos en memoria (pruebas)"
Cohesion: 0.11
Nodes (4): RepositorioDesafiosMemoria, Codigos, Reloj, ServicioAccesoDjangoTest

### Community 34 - "RepositorioUsuariosDjango"
Cohesion: 0.06
Nodes (10): RepositorioDjango, RepositorioPeriodosDjango, RepositorioDesafiosDjango, RepositorioUsuariosDjango, ActualizarTest, BusquedasTest, CrearConRolTest, CuentaActivaConRolTest (+2 more)

### Community 36 - "Front · servicio de sesión"
Cohesion: 0.13
Nodes (4): SesionService, tieneModulos(), ADR-0006, Window

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "identidad/repositorios.py"
Cohesion: 0.11
Nodes (5): Migration, Migration, Migration, Migration, Migration

### Community 40 - "identidad/models.py"
Cohesion: 0.08
Nodes (9): EstadoRegistro, ConVigencia, Meta, ModeloBase, Meta, AsignacionRol, Meta, Rol (+1 more)

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.11
Nodes (17): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearModeloSolicitudes(), ejecutarGestion() (+9 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "idOf"
Cohesion: 0.31
Nodes (8): idOf(), ADR-0006, crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006, normalizeLegacyRelations(), v41Initialize()

### Community 45 - "@angular/router"
Cohesion: 0.24
Nodes (7): routes, invitadoGuard(), moduloGuard(), sesionGuard(), desafioGuard(), PaginaPendiente, @angular/router

### Community 46 - "sesion/reglas-contrasena.ts"
Cohesion: 0.20
Nodes (5): COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), CrearContrasenaPage

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.15
Nodes (11): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+3 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.20
Nodes (3): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest

### Community 51 - "crearVistaDialogosSolicitudes"
Cohesion: 0.32
Nodes (12): crearVistaDialogosSolicitudes(), openRequest(), openRequestDetail(), v39AvailableTypes(), v39BindTarget(), v39ShowCurrent(), v39TargetFields(), v39UpdateField() (+4 more)

### Community 53 - "Backend · ids (UUID v7) y migraciones iniciales"
Cohesion: 0.21
Nodes (3): nuevo_id(), uuid7(), Migration

### Community 54 - "utilidades.js"
Cohesion: 0.27
Nodes (8): esc(), fechaDMA(), fmt(), stateTag(), input(), select(), crearNotify(), empty()

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 164 - "AltaUsuarioTest"
Cohesion: 0.07
Nodes (3): Edicion, EditarUsuarioTest, AltaUsuarioTest

### Community 165 - "Identidad · pruebas de la API de alta de usuarios"
Cohesion: 0.09
Nodes (3): AltaUsuarioApiTest, EditarUsuarioApiTest, ListaUsuariosApiTest

### Community 172 - "crear_servicio_acceso"
Cohesion: 0.12
Nodes (11): AccesoView, ActivacionView, ActivarView, DatosInvalidos, _desafio(), RecuperacionView, ReenviarCodigoView, RestablecerView (+3 more)

### Community 175 - "UsuarioSerializer"
Cohesion: 0.18
Nodes (4): UsuarioSerializer, UsuarioDetalleView, UsuariosView, crear_servicio_usuarios()

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 806 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **132 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NxApi` connect `Admin · Bitácora` to `Front · servicio de sesión`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `Usuario` (e.g. with `reiniciar_cuenta_demo_si_toca()` and `Command`) actually correct?**
  _`Usuario` has 5 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `Admin · ayudantes de las pruebas` be split into smaller, more focused modules?**
  _Cohesion score 0.06037000973709834 - nodes in this community are weakly interconnected._
- **Why does `NX` connect `Admin · Bitácora` to `nxApp`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `nxApp()` (e.g. with `esFechaValida()` and `fechaDMA()`) actually correct?**
  _`nxApp()` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `Identidad · serializers de la API` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._