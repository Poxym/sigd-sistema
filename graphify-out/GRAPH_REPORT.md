# Graph Report - sigd-sistema  (2026-12-07)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2447 nodes · 5026 edges · 190 communities (61 shown, 129 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 603 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `de8c4422`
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
- Docente
- Identidad · usuarios, repositorio y servicio
- Login · pruebas de la API (acceso, código y activación)
- CI y arranque de Django
- Front · arranque e interceptor HTTP
- build-adrs.py
- Campus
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
- Identidad · lista e historial de usuarios
- Front · servicio de sesión
- MovimientosTest
- Herramientas · PDF (pdf.cjs)
- estructura/repositorios.py
- identidad/models.py
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- migraciones.js
- ServicioActivacionTest
- sesion.service.ts
- RestablecerPage
- EventoAuditoria
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- sigd.js
- Backend · endpoint de salud
- crearMotorVicerrectoria
- Reportes · simulación y modelo del tablero (front)
- test_repositorio.py
- ActualizarTest
- idOf
- AltaCompletaTest
- RepositorioMemoria
- ids.py
- check_contract.py
- Reportes · padrón: servicio y repositorios
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- PadronApiTest
- RepositorioDjango
- Herramientas · diagrama E-R (generate-er.cjs)
- AltaUsuarioTest
- Identidad · pruebas de la API de alta de usuarios
- ComposicionValidator
- sembrar_demo.py
- base.py
- host.js
- Reportes · API del padrón y permiso de módulo
- SesionTest
- crear_servicio_acceso
- modulo-administracion.ts
- CrearConRolTest
- cuenta
- identidad/api/urls.py
- pagina-pendiente.ts
- Identidad · pruebas de los roles iniciales
- RepositorioBitacoraMemoria
- .opciones
- CuentaActivaConRolTest
- SembrarDemoFichaTest
- marca.ts
- ListarConRolesTest
- GestorUsuarios
- ListaConsultasFijasTest
- PeriodosPage
- 0003_datos_iniciales.py

## God Nodes (most connected - your core abstractions)
1. `Usuario` - 100 edges
2. `crearMotorVicerrectoria()` - 70 edges
3. `Rol` - 57 edges
4. `nxApp()` - 51 edges
5. `RepositorioUsuariosMemoria` - 43 edges
6. `ServicioAcceso` - 42 edges
7. `@angular/core` - 41 edges
8. `RepositorioUsuariosDjango` - 40 edges
9. `ServicioUsuarios` - 39 edges
10. `SesionService` - 35 edges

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

## Communities (190 total, 129 thin omitted)

### Community 0 - "ayudantes.mjs"
Cohesion: 0.05
Nodes (35): entrar(), VISTAS, CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), entrar() (+27 more)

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
Cohesion: 0.08
Nodes (18): ErrorAcceso, COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), AccesoPage, ActivarPage, CampoCodigo (+10 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Login · repositorio de sesión (http y demo)"
Cohesion: 0.09
Nodes (7): CredencialesAcceso, Desafio, Perfil, fallo(), SesionHttpRepository, SesionMemoriaRepository, SesionRepository

### Community 8 - "Login · dominio y correo"
Cohesion: 0.08
Nodes (17): ConflictoVersion, ErrorDominio, SinPermiso, atomico(), redactar_codigo(), redactar_invitacion(), CodigoExpirado, CodigoIncorrecto (+9 more)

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
Cohesion: 0.12
Nodes (7): NoEncontrado, Periodo, Meta, RepositorioPeriodos, RepositorioPeriodosMemoria, ServicioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Docente"
Cohesion: 0.05
Nodes (10): Adscripcion, Meta, CategoriaDocente, Meta, Docente, Meta, _orden_categorias(), RepositorioDocentes (+2 more)

### Community 16 - "Identidad · usuarios, repositorio y servicio"
Cohesion: 0.06
Nodes (17): ReglaNegocio, Rol, Meta, Usuario, Meta, _error_de_duplicado(), RepositorioUsuarios, RepositorioUsuariosMemoria (+9 more)

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "CI y arranque de Django"
Cohesion: 0.08
Nodes (33): defaults, env, runs-on, services, steps, run, DJANGO_SETTINGS_MODULE, POSTGRES_DB (+25 more)

### Community 19 - "Front · arranque e interceptor HTTP"
Cohesion: 0.11
Nodes (18): App, appConfig, API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, CODIGO_DEMO (+10 more)

### Community 20 - "build-adrs.py"
Cohesion: 0.11
Nodes (3): cover(), center(), P()

### Community 21 - "Campus"
Cohesion: 0.05
Nodes (14): _Casos, RepositoriosDjangoTest, RepositoriosMemoriaTest, Campus, Meta, Carrera, Meta, Universidad (+6 more)

### Community 22 - "Front · rutas, guards y módulo activo"
Cohesion: 0.09
Nodes (15): routes, ModuloActivoService, ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, invitadoGuard() (+7 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "app.js"
Cohesion: 0.16
Nodes (15): FUENTE_CUENTAS, esc(), esFechaValida(), fechaDMA(), fechaLegible(), fmt(), stateTag(), nxFormulario() (+7 more)

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.11
Nodes (12): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006 (+4 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.13
Nodes (13): Alcance, EstadoCaptura, EstadoDocumento, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo, TipoDocumento (+5 more)

### Community 28 - "nxApp"
Cohesion: 0.10
Nodes (20): nxApp(), fillPeriods(), input(), irConFiltro(), navigate(), render(), renderAudit(), renderCatalogs() (+12 more)

### Community 29 - "ServicioAcceso"
Cohesion: 0.12
Nodes (6): DesafioEmitido, DesafioVerificacion, Meta, RepositorioDesafios, hash_codigo(), ServicioAcceso

### Community 30 - "Admin · reglas de Usuarios y Catálogos"
Cohesion: 0.08
Nodes (24): hoyLocal(), includes(), crearModeloCatalogos(), coincide(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion() (+16 more)

### Community 31 - "Admin · adaptador HTTP de cuentas"
Cohesion: 0.16
Nodes (18): CODIGO_DE, crearCuentasHttp(), darDeAlta(), detalle(), editar(), enviar(), fallo(), leer() (+10 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.20
Nodes (6): manejador_errores(), PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "Login · desafíos en memoria (pruebas)"
Cohesion: 0.11
Nodes (5): RepositorioDesafiosDjango, RepositorioDesafiosMemoria, Codigos, Reloj, ServicioAccesoDjangoTest

### Community 35 - "Identidad · lista e historial de usuarios"
Cohesion: 0.08
Nodes (8): Asignacion, _con_fines(), Detalle, _estado(), FichaListada, _historial_de_estados(), Movimiento, HistorialTest

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "estructura/repositorios.py"
Cohesion: 0.05
Nodes (18): Migration, EstadoRegistro, ModeloBase, Meta, Migration, Migration, Migration, CarreraCampus (+10 more)

### Community 40 - "identidad/models.py"
Cohesion: 0.08
Nodes (5): ConVigencia, Meta, PeriodosApiTest, AsignacionRol, Meta

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.15
Nodes (10): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearVistaSolicitudes(), pintarDetalle() (+2 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "migraciones.js"
Cohesion: 0.31
Nodes (6): NXD, enrichDemoSeed(), makeSeed(), CLAVE_BD, crearAlmacenLocal(), cargar()

### Community 45 - "sesion.service.ts"
Cohesion: 0.29
Nodes (5): EstadoDesafio, minutosEnPalabras(), mmss(), relojPorSegundo(), segundosHasta()

### Community 47 - "EventoAuditoria"
Cohesion: 0.23
Nodes (3): EventoAuditoria, Meta, RepositorioBitacora

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.17
Nodes (9): crearControladorInicio(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen(), ADR-0006, crearVistaInicio() (+1 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.20
Nodes (3): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest

### Community 51 - "sigd.js"
Cohesion: 0.13
Nodes (22): crearVistaDialogosSolicitudes(), openRequest(), openRequestDetail(), v39AvailableTypes(), v39BindTarget(), v39ShowCurrent(), v39TargetFields(), v39UpdateField() (+14 more)

### Community 53 - "crearMotorVicerrectoria"
Cohesion: 0.08
Nodes (67): crearMotorVicerrectoria(), abrirDrawer(), accion(), active(), agrupar(), allowed(), aplicarAvanzadas(), aplicarColumnas() (+59 more)

### Community 54 - "Reportes · simulación y modelo del tablero (front)"
Cohesion: 0.06
Nodes (35): ACTIVIDADES, datosDesdePadron(), estadoPara(), generador(), periodosParaComparar(), SEMESTRES, simularDocente(), ana (+27 more)

### Community 64 - "test_repositorio.py"
Cohesion: 0.25
Nodes (4): RepositorioBitacoraDjango, BitacoraDjangoTest, _Casos, _evento()

### Community 76 - "idOf"
Cohesion: 0.20
Nodes (14): idOf(), crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006, normalizeLegacyRelations(), v41Initialize(), crearModeloSolicitudes() (+6 more)

### Community 105 - "ids.py"
Cohesion: 0.21
Nodes (3): nuevo_id(), uuid7(), Migration

### Community 109 - "Reportes · padrón: servicio y repositorios"
Cohesion: 0.08
Nodes (10): CampusOferta, DocentePadron, RepositorioPadron, RepositorioPadronDjango, RepositorioPadronMemoria, crear_servicio_reportes(), Padron, ServicioReportes (+2 more)

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 164 - "AltaUsuarioTest"
Cohesion: 0.05
Nodes (9): Ficha, id_de(), revisar(), _vigente_o_actual(), Edicion, pedido(), valor(), EditarUsuarioTest (+1 more)

### Community 165 - "Identidad · pruebas de la API de alta de usuarios"
Cohesion: 0.07
Nodes (5): _alta(), AltaUsuarioApiTest, EditarUsuarioApiTest, FichaApiTest, ListaUsuariosApiTest

### Community 169 - "host.js"
Cohesion: 0.11
Nodes (3): NxApi, NX, vistaAdmin

### Community 170 - "Reportes · API del padrón y permiso de módulo"
Cohesion: 0.14
Nodes (5): acceso_a_modulo(), has_permission(), ServicioSesion, padron(), PadronView

### Community 172 - "crear_servicio_acceso"
Cohesion: 0.09
Nodes (13): AccesoView, ActivacionView, ActivarView, DatosInvalidos, DemasiadasSolicitudes, _desafio(), RecuperacionView, ReenviarCodigoView (+5 more)

### Community 173 - "modulo-administracion.ts"
Cohesion: 0.28
Nodes (4): cargarModulo(), ModuloAdministracion, ADR-0006, Window

### Community 175 - "cuenta"
Cohesion: 0.11
Nodes (7): cuenta(), detalle(), opciones(), _ref(), UsuarioSerializer, UsuariosView, crear_servicio_usuarios()

### Community 176 - "identidad/api/urls.py"
Cohesion: 0.24
Nodes (3): OpcionesUsuariosView, SesionView, UsuarioDetalleView

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 989 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **129 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NxApi` connect `host.js` to `modulo-administracion.ts`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 37 inferred relationships involving `Usuario` (e.g. with `BitacoraDjangoTest` and `BitacoraMemoriaTest`) actually correct?**
  _`Usuario` has 37 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `ayudantes.mjs` be split into smaller, more focused modules?**
  _Cohesion score 0.05479059093516925 - nodes in this community are weakly interconnected._
- **Why does `NX` connect `host.js` to `sigd.js`, `nxApp`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `crearMotorVicerrectoria()` (e.g. with `mount()` and `navGo()`) actually correct?**
  _`crearMotorVicerrectoria()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `Identidad · serializers de la API` be split into smaller, more focused modules?**
  _Cohesion score 0.12987012987012986 - nodes in this community are weakly interconnected._