# Graph Report - sigd-sistema  (2026-12-07)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2448 nodes · 4997 edges · 188 communities (70 shown, 118 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 552 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `39e788a5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ayudantes.mjs
- Identidad · serializers de la API
- bitacora/index.js
- Config Angular (angular.json)
- Docker Compose (con Mailpit)
- @angular/core
- Dependencias del frontend
- Login · repositorio de sesión (http y demo)
- Login · dominio y correo
- Front · repositorios y Administración
- Apps Django por contexto
- Generador de diagramas del modelo
- Admin · Usuarios
- Backend · repositorio genérico y periodos
- Admin · Catálogos
- Docentes · modelos y repositorios (Chen V2)
- Usuario
- Login · pruebas de la API (acceso, código y activación)
- run
- Front · arranque e interceptor HTTP
- build-adrs.py
- RepositorioDocentesDjango
- Front · rutas, guards y módulo activo
- Admin · paquete y build
- app.js
- crearModeloPeriodos
- Backend · enums y exportación
- ServicioAccesoTest
- nxApp
- ServicioAcceso
- Admin · reglas de Usuarios y Catálogos
- Admin · adaptador HTTP de cuentas
- Backend · manejador de errores y API de periodos
- Login · desafíos en memoria (pruebas)
- RepositorioUsuariosDjango
- .detalle
- Front · servicio de sesión
- MovimientosTest
- Herramientas · PDF (pdf.cjs)
- django_db
- Identidad · roles, asignaciones y errores
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- migraciones.js
- Reportes · motor de Vicerrectoría (front)
- sesion.service.ts
- leerError
- Docente
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- RepositorioUsuariosMemoria
- Backend · endpoint de salud
- RepositorioDocentesMemoria
- sigd.js
- EventoAuditoria
- Reportes · simulación y modelo del tablero (front)
- .editar
- AltaCompletaTest
- Reportes · pruebas del padrón
- steps
- estructura/repositorios.py
- Reportes · padrón: servicio y repositorios
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- CampoCodigo
- RepositorioDjango
- Herramientas · diagrama E-R (generate-er.cjs)
- AltaUsuarioTest
- Identidad · pruebas de la API de alta de usuarios
- postgres
- manage.py
- backend
- host.js
- permisos.py
- SesionTest
- crear_servicio_acceso
- modulo-administracion.ts
- cuenta
- identidad/api/urls.py
- PeriodosApiTest
- Identidad · pruebas de los roles iniciales
- DemasiadasSolicitudes
- idOf
- GestorUsuarios
- ConVigencia
- crear_servicio_usuarios
- base.py
- PeriodosPage
- Reportes · API del padrón y permiso de módulo

## God Nodes (most connected - your core abstractions)
1. `Usuario` - 89 edges
2. `crearMotorVicerrectoria()` - 70 edges
3. `Rol` - 52 edges
4. `nxApp()` - 51 edges
5. `RepositorioUsuariosMemoria` - 42 edges
6. `@angular/core` - 41 edges
7. `RepositorioUsuariosDjango` - 40 edges
8. `SesionService` - 35 edges
9. `ServicioAccesoTest` - 34 edges
10. `Docente` - 32 edges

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

## Communities (188 total, 118 thin omitted)

### Community 0 - "ayudantes.mjs"
Cohesion: 0.05
Nodes (36): entrar(), VISTAS, CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), entrar() (+28 more)

### Community 1 - "Identidad · serializers de la API"
Cohesion: 0.13
Nodes (8): AccesoSerializer, ActivacionSerializer, ActivarSerializer, AltaUsuarioSerializer, DesafioIdSerializer, EdicionUsuarioSerializer, RecuperacionSerializer, RestablecerSerializer

### Community 2 - "bitacora/index.js"
Cohesion: 0.14
Nodes (10): crearControladorBitacora(), exportar(), init(), render(), ADR-0006, nxBitacora(), crearModeloBitacora(), ADR-0006 (+2 more)

### Community 3 - "Config Angular (angular.json)"
Cohesion: 0.04
Nodes (47): build, serve, test, builder, configurations, defaultConfiguration, options, cli (+39 more)

### Community 4 - "Docker Compose (con Mailpit)"
Cohesion: 0.04
Nodes (46): build, command, depends_on, env_file, environment, ports, volumes, context (+38 more)

### Community 5 - "@angular/core"
Cohesion: 0.17
Nodes (12): invitadoGuard(), moduloGuard(), sesionGuard(), NOMBRE_ROL, desafioGuard(), errorDeCorreo(), MarcoAcceso, EncabezadoPagina (+4 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Login · repositorio de sesión (http y demo)"
Cohesion: 0.09
Nodes (7): CredencialesAcceso, Desafio, Perfil, fallo(), SesionHttpRepository, SesionMemoriaRepository, SesionRepository

### Community 8 - "Login · dominio y correo"
Cohesion: 0.09
Nodes (15): ErrorDominio, redactar_codigo(), redactar_invitacion(), CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, CorreoNoEnviado, CredencialesInvalidas (+7 more)

### Community 9 - "Front · repositorios y Administración"
Cohesion: 0.19
Nodes (7): proveerRepositorio(), PeriodosHttpRepository, PeriodosMemoriaRepository, PeriodosRepository, NuevoPeriodo, Periodo, environment

### Community 10 - "Apps Django por contexto"
Cohesion: 0.05
Nodes (12): AdministracionConfig, BitacoraConfig, CatalogoConfig, CoreConfig, DocentesConfig, DocumentosConfig, EstructuraConfig, IdentidadConfig (+4 more)

### Community 11 - "Generador de diagramas del modelo"
Cohesion: 0.16
Nodes (17): badge(), byName, dot(), edge(), esc(), fs, G, GROUPS (+9 more)

### Community 12 - "Admin · Usuarios"
Cohesion: 0.07
Nodes (26): crearControladorUsuarios(), abrir(), dibujarPermisos(), guardar(), guardarEnSigd(), importar(), init(), recargar() (+18 more)

### Community 13 - "Backend · repositorio genérico y periodos"
Cohesion: 0.11
Nodes (7): NoEncontrado, Periodo, Meta, RepositorioPeriodos, RepositorioPeriodosMemoria, ServicioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Docentes · modelos y repositorios (Chen V2)"
Cohesion: 0.06
Nodes (16): ModeloBase, Meta, RepositoriosMemoriaTest, Campus, Meta, Carrera, Meta, CarreraCampus (+8 more)

### Community 16 - "Usuario"
Cohesion: 0.09
Nodes (4): Usuario, Meta, RepositorioUsuarios, Vigente

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "run"
Cohesion: 0.22
Nodes (10): defaults, run, defaults, runs-on, jobs, frontend, modulo-administracion, defaults (+2 more)

### Community 19 - "Front · arranque e interceptor HTTP"
Cohesion: 0.13
Nodes (16): App, appConfig, routes, API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO (+8 more)

### Community 20 - "build-adrs.py"
Cohesion: 0.11
Nodes (3): cover(), center(), P()

### Community 21 - "RepositorioDocentesDjango"
Cohesion: 0.09
Nodes (4): RepositorioDocentesDjango, _Casos, RepositoriosDjangoTest, RepositorioEstructuraDjango

### Community 22 - "Front · rutas, guards y módulo activo"
Cohesion: 0.11
Nodes (9): ModuloActivoService, ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, BarraSuperior, MenuLateral (+1 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "app.js"
Cohesion: 0.12
Nodes (19): FUENTE_CUENTAS, esc(), esFechaValida(), estadoDeVentana(), fechaDMA(), fechaLegible(), fmt(), stateTag() (+11 more)

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.11
Nodes (11): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006 (+3 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.25
Nodes (6): FormatoExportacion, Archivo, DatosExportacion, Exportable, Exportador, ServicioExportacion

### Community 27 - "ServicioAccesoTest"
Cohesion: 0.06
Nodes (5): _normalizar(), ServicioAccesoTest, ComposicionTest, ServicioActivacionTest, ComposicionValidator

### Community 28 - "nxApp"
Cohesion: 0.11
Nodes (18): nxApp(), fillPeriods(), input(), irConFiltro(), navigate(), render(), renderAudit(), renderCatalogs() (+10 more)

### Community 29 - "ServicioAcceso"
Cohesion: 0.13
Nodes (5): DesafioEmitido, DesafioVerificacion, Meta, RepositorioDesafios, ServicioAcceso

### Community 30 - "Admin · reglas de Usuarios y Catálogos"
Cohesion: 0.08
Nodes (25): hoyLocal(), includes(), crearModeloCatalogos(), coincide(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion() (+17 more)

### Community 31 - "Admin · adaptador HTTP de cuentas"
Cohesion: 0.15
Nodes (19): CODIGO_DE, crearCuentasHttp(), darDeAlta(), detalle(), editar(), enviar(), fallo(), leer() (+11 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.33
Nodes (5): PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "Login · desafíos en memoria (pruebas)"
Cohesion: 0.12
Nodes (4): RepositorioDesafiosMemoria, Codigos, Reloj, ServicioAccesoDjangoTest

### Community 34 - "RepositorioUsuariosDjango"
Cohesion: 0.07
Nodes (7): RepositorioUsuariosDjango, ActualizarTest, BusquedasTest, CrearConRolTest, CuentaActivaConRolTest, ListarConRolesTest, _usuario()

### Community 35 - ".detalle"
Cohesion: 0.07
Nodes (9): Asignacion, _con_fines(), Detalle, _estado(), FichaListada, _historial_de_estados(), Movimiento, OpcionesUsuario (+1 more)

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "django_db"
Cohesion: 0.05
Nodes (17): Migration, nuevo_id(), uuid7(), Migration, Migration, Migration, Migration, Migration (+9 more)

### Community 40 - "Identidad · roles, asignaciones y errores"
Cohesion: 0.09
Nodes (4): AsignacionRol, Meta, Rol, Meta

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.11
Nodes (22): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearVistaSolicitudes(), pintarDetalle() (+14 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "migraciones.js"
Cohesion: 0.31
Nodes (6): NXD, enrichDemoSeed(), makeSeed(), CLAVE_BD, crearAlmacenLocal(), cargar()

### Community 44 - "Reportes · motor de Vicerrectoría (front)"
Cohesion: 0.08
Nodes (67): crearMotorVicerrectoria(), abrirDrawer(), accion(), active(), agrupar(), allowed(), aplicarAvanzadas(), aplicarColumnas() (+59 more)

### Community 45 - "sesion.service.ts"
Cohesion: 0.16
Nodes (10): ErrorAcceso, COMUNES, ReglaContrasena, REGLAS_CONTRASENA, EstadoDesafio, ReglasContrasena, minutosEnPalabras(), mmss() (+2 more)

### Community 46 - "leerError"
Cohesion: 0.07
Nodes (8): reglasQueFaltan(), AccesoPage, ActivarPage, falloDeCodigo(), leerError(), CrearContrasenaPage, RecuperarPage, RestablecerPage

### Community 47 - "Docente"
Cohesion: 0.07
Nodes (10): EstadoRegistro, Adscripcion, Meta, CategoriaDocente, Meta, Docente, Meta, RepositorioDocentes (+2 more)

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.23
Nodes (9): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+1 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.15
Nodes (4): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest, SembrarDemoFichaTest

### Community 51 - "RepositorioUsuariosMemoria"
Cohesion: 0.09
Nodes (11): ConflictoVersion, ReglaNegocio, SinPermiso, _error_de_duplicado(), RepositorioUsuariosMemoria, ServicioUsuarios, ficha_de_prueba(), _cuenta() (+3 more)

### Community 54 - "sigd.js"
Cohesion: 0.16
Nodes (12): NxApi, NX, isActive(), MOD, nav(), navItems(), NAVS, open() (+4 more)

### Community 64 - "EventoAuditoria"
Cohesion: 0.11
Nodes (9): EventoAuditoria, Meta, RepositorioBitacora, RepositorioBitacoraDjango, RepositorioBitacoraMemoria, BitacoraDjangoTest, BitacoraMemoriaTest, _Casos (+1 more)

### Community 65 - "Reportes · simulación y modelo del tablero (front)"
Cohesion: 0.06
Nodes (37): ACTIVIDADES, datosDesdePadron(), estadoPara(), generador(), periodosParaComparar(), SEMESTRES, simularDocente(), ana (+29 more)

### Community 76 - ".editar"
Cohesion: 0.09
Nodes (7): id_de(), revisar(), _vigente_o_actual(), Edicion, pedido(), valor(), EditarUsuarioTest

### Community 105 - "steps"
Cohesion: 0.33
Nodes (9): steps, steps, steps, name, run, uses, with, node-version (+1 more)

### Community 108 - "estructura/repositorios.py"
Cohesion: 0.11
Nodes (9): Alcance, EstadoCaptura, EstadoDocumento, EstadoSeccion, EstadoUsuario, Modulo, TipoDocumento, atomico() (+1 more)

### Community 109 - "Reportes · padrón: servicio y repositorios"
Cohesion: 0.08
Nodes (10): CampusOferta, DocentePadron, RepositorioPadron, RepositorioPadronDjango, RepositorioPadronMemoria, crear_servicio_reportes(), Padron, ServicioReportes (+2 more)

### Community 162 - "RepositorioDjango"
Cohesion: 0.10
Nodes (5): Repositorio, RepositorioDjango, RepositorioMemoria, RepositorioPeriodosDjango, RepositorioDesafiosDjango

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 165 - "Identidad · pruebas de la API de alta de usuarios"
Cohesion: 0.07
Nodes (5): _alta(), AltaUsuarioApiTest, EditarUsuarioApiTest, FichaApiTest, ListaUsuariosApiTest

### Community 166 - "postgres"
Cohesion: 0.25
Nodes (8): POSTGRES_DB, POSTGRES_PASSWORD, POSTGRES_USER, env, image, options, ports, postgres

### Community 168 - "backend"
Cohesion: 0.33
Nodes (6): env, runs-on, services, DJANGO_SETTINGS_MODULE, POSTGRES_HOST, backend

### Community 170 - "permisos.py"
Cohesion: 0.20
Nodes (4): acceso_a_modulo(), has_permission(), PerfilSesion, ServicioSesion

### Community 172 - "crear_servicio_acceso"
Cohesion: 0.12
Nodes (12): AccesoView, ActivacionView, ActivarView, DatosInvalidos, _desafio(), RecuperacionView, ReenviarCodigoView, RestablecerView (+4 more)

### Community 173 - "modulo-administracion.ts"
Cohesion: 0.22
Nodes (5): cargarModulo(), ModuloAdministracion, ADR-0006, Window, Marca

### Community 175 - "cuenta"
Cohesion: 0.14
Nodes (5): cuenta(), detalle(), _ref(), UsuarioSerializer, UsuarioDetalleView

### Community 176 - "identidad/api/urls.py"
Cohesion: 0.17
Nodes (3): opciones(), OpcionesUsuariosView, SesionView

### Community 182 - "idOf"
Cohesion: 0.20
Nodes (14): idOf(), crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006, normalizeLegacyRelations(), v41Initialize(), crearModeloSolicitudes() (+6 more)

### Community 189 - "crear_servicio_usuarios"
Cohesion: 0.21
Nodes (3): UsuariosView, crear_servicio_usuarios(), ListaConsultasFijasTest

### Community 202 - "Reportes · API del padrón y permiso de módulo"
Cohesion: 0.19
Nodes (3): manejador_errores(), padron(), PadronView

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 985 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **118 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NX` connect `sigd.js` to `host.js`, `nxApp`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 25 inferred relationships involving `Usuario` (e.g. with `BitacoraDjangoTest` and `BitacoraMemoriaTest`) actually correct?**
  _`Usuario` has 25 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `ayudantes.mjs` be split into smaller, more focused modules?**
  _Cohesion score 0.05389876880984952 - nodes in this community are weakly interconnected._
- **Why does `NxApi` connect `sigd.js` to `modulo-administracion.ts`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `crearMotorVicerrectoria()` (e.g. with `mount()` and `navGo()`) actually correct?**
  _`crearMotorVicerrectoria()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `Identidad · serializers de la API` be split into smaller, more focused modules?**
  _Cohesion score 0.12987012987012986 - nodes in this community are weakly interconnected._