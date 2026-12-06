# Graph Report - sigd-sistema  (2026-12-06)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2178 nodes · 4605 edges · 199 communities (65 shown, 134 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 375 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6312d0be`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Admin · pruebas de Playwright (ayudantes y migraciones)
- Login · API de acceso (vistas y serializers)
- Admin · Bitácora (controlador)
- Config Angular (angular.json)
- Docker Compose (con Mailpit)
- Login · pantallas y componentes comunes
- Dependencias del frontend
- Login · repositorio de sesión (http y demo)
- Login · dominio, servicios y repositorios
- Front · repositorios y Administración
- Apps Django por contexto
- Generador de diagramas del modelo
- Admin · Usuarios
- Backend · modelo y repositorio de periodos
- Admin · Catálogos
- Identidad · modelos, migraciones y datos demo
- Identidad · usuario, repositorios y servicios
- Login · pruebas de la API (acceso, código y activación)
- CI y arranque de Django
- Front · arranque e interceptor HTTP
- Herramientas · ADRs (build-adrs.py)
- Login · pruebas del servicio
- Informe · páginas, rutas y marco común
- Admin · paquete y build
- Admin · almacén local, semilla y formulario
- Admin · Periodos (modelo)
- Backend · enums y exportación
- Informe · panel del docente y errores
- Backend · patrón repositorio (base)
- Backend · repositorio genérico
- Admin · Usuarios (modelo)
- Admin · app principal (funciones)
- Backend · manejador de errores y API de periodos
- Informe · contenido de solo lectura (bloques)
- Identidad · repositorio Django de usuarios y permisos
- Informe · datos de ejemplo, textos y pruebas de reglas
- Front · servicio de sesión y guard por rol del Informe
- Informe · contrato del repositorio y datos en memoria
- Herramientas · PDF (pdf.cjs)
- Identidad · migración de correo sin mayúsculas
- Login · tiempo y estado del desafío; modelo de módulos
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- Informe · repositorio en memoria (errores)
- Admin · montaje en el SIGD (NxApi)
- Informe · editor (página Mi informe y guardado)
- Admin · app principal, utilidades y formulario
- Informe · reglas de negocio
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- Informe · permisos por rol y marco del módulo
- Informe · catálogo en memoria (B–I)
- Backend · ids (UUID v7) y migraciones iniciales
- Backend · gestor de usuarios
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- Login · reglas de composición de contraseña
- Herramientas · diagrama E-R (generate-er.cjs)
- Identidad · pruebas del alta de usuarios (servicio)
- Identidad · pruebas de la API de alta de usuarios
- Admin · montaje en el SIGD (host.js)
- Informe · secciones del editor (A, B y registros)
- Backend · configuración (settings)
- Login · pruebas de sesión
- Informe · repositorio HTTP
- Backend · modelo base y vigencia
- Backend · errores de dominio y manejador de la API
- Backend · ruta de salud
- Backend · modelo, repositorio y servicio de periodos
- Backend · pruebas de la API de periodos
- Backend · repositorio de periodos en memoria
- Admin · Solicitudes (diálogos)
- Informe · textos, presentación y avisos
- CI · trabajos del frontend
- Admin · repositorio y migraciones
- Identidad · pruebas del repositorio Django de usuarios
- Informe · sección A y pestañas
- Front · guards de sesión y selector de módulos
- Login · pantalla restablecer
- Informe · revisión del jefe
- Admin · paquete y build
- Admin · pruebas de accesibilidad
- CI · arranque del backend
- Admin · pruebas de capturas
- Admin · pruebas del repositorio
- Admin · pruebas de tipografía
- Informe · editor (navegación)
- Admin · pruebas de flujos
- Admin · pruebas del encabezado
- Informe · pruebas del editor
- Admin · pruebas de datos guardados

## God Nodes (most connected - your core abstractions)
1. `@angular/core` - 67 edges
2. `Usuario` - 66 edges
3. `nxApp()` - 49 edges
4. `SesionService` - 44 edges
5. `InformeMemoriaRepository` - 41 edges
6. `ServicioAcceso` - 41 edges
7. `Informe` - 38 edges
8. `ClaveSeccion` - 35 edges
9. `@angular/router` - 35 edges
10. `ServicioAccesoTest` - 34 edges

## Surprising Connections (you probably didn't know these)
- `RepositorioPeriodos` --uses--> `Periodo`  [INFERRED]
  backend/apps/estructura/repositorios.py → backend/apps/estructura/models.py
- `ServicioPeriodos` --uses--> `NoEncontrado`  [INFERRED]
  backend/apps/estructura/servicios.py → backend/apps/core/excepciones.py
- `ServicioPeriodos` --uses--> `ReglaNegocio`  [INFERRED]
  backend/apps/estructura/servicios.py → backend/apps/core/excepciones.py
- `ServicioPeriodos` --uses--> `Periodo`  [INFERRED]
  backend/apps/estructura/servicios.py → backend/apps/estructura/models.py
- `ServicioPeriodosTest` --uses--> `ReglaNegocio`  [INFERRED]
  backend/apps/estructura/tests/test_periodos.py → backend/apps/core/excepciones.py

## Import Cycles
- None detected.

## Communities (199 total, 134 thin omitted)

### Community 0 - "Admin · pruebas de Playwright (ayudantes y migraciones)"
Cohesion: 0.24
Nodes (10): CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), NOCHE, diferencias(), CAMPOS (+2 more)

### Community 1 - "Login · API de acceso (vistas y serializers)"
Cohesion: 0.06
Nodes (22): AccesoSerializer, ActivacionSerializer, ActivarSerializer, AltaUsuarioSerializer, DesafioIdSerializer, RecuperacionSerializer, RestablecerSerializer, UsuarioSerializer (+14 more)

### Community 2 - "Admin · Bitácora (controlador)"
Cohesion: 0.14
Nodes (10): crearControladorBitacora(), exportar(), init(), render(), ADR-0006, nxBitacora(), crearModeloBitacora(), ADR-0006 (+2 more)

### Community 3 - "Config Angular (angular.json)"
Cohesion: 0.04
Nodes (47): build, serve, test, builder, configurations, defaultConfiguration, options, cli (+39 more)

### Community 4 - "Docker Compose (con Mailpit)"
Cohesion: 0.04
Nodes (46): build, command, depends_on, env_file, environment, ports, volumes, context (+38 more)

### Community 5 - "Login · pantallas y componentes comunes"
Cohesion: 0.08
Nodes (16): COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), AccesoPage, ActivarPage, CampoCodigo, soloDigitos() (+8 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Login · repositorio de sesión (http y demo)"
Cohesion: 0.10
Nodes (7): CredencialesAcceso, Desafio, Perfil, DesafioDemo, fallo(), SesionHttpRepository, SesionMemoriaRepository

### Community 8 - "Login · dominio, servicios y repositorios"
Cohesion: 0.06
Nodes (12): DesafioEmitido, DesafioVerificacion, Meta, RepositorioDesafios, RepositorioDesafiosDjango, RepositorioDesafiosMemoria, hash_codigo(), ServicioAcceso (+4 more)

### Community 9 - "Front · repositorios y Administración"
Cohesion: 0.13
Nodes (8): PeriodosHttpRepository, PeriodosMemoriaRepository, PeriodosRepository, cargarModulo(), ModuloAdministracion, NuevoPeriodo, Periodo, PeriodosPage

### Community 10 - "Apps Django por contexto"
Cohesion: 0.05
Nodes (12): AdministracionConfig, BitacoraConfig, CatalogoConfig, CoreConfig, DocentesConfig, DocumentosConfig, EstructuraConfig, IdentidadConfig (+4 more)

### Community 11 - "Generador de diagramas del modelo"
Cohesion: 0.16
Nodes (17): badge(), byName, dot(), edge(), esc(), fs, G, GROUPS (+9 more)

### Community 12 - "Admin · Usuarios"
Cohesion: 0.08
Nodes (21): crearControladorUsuarios(), abrir(), dibujarPermisos(), importar(), init(), render(), renderPermisos(), ADR-0006 (+13 more)

### Community 13 - "Backend · modelo y repositorio de periodos"
Cohesion: 0.15
Nodes (3): RepositorioPeriodos, ServicioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Identidad · modelos, migraciones y datos demo"
Cohesion: 0.06
Nodes (16): ModeloBase, Meta, redactar_codigo(), CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, CredencialesInvalidas, DesafioInvalido (+8 more)

### Community 16 - "Identidad · usuario, repositorios y servicios"
Cohesion: 0.05
Nodes (10): Usuario, Meta, _error_de_duplicado(), RepositorioUsuarios, RepositorioUsuariosMemoria, crear_servicio_usuarios(), _normalizar(), PerfilSesion (+2 more)

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "CI y arranque de Django"
Cohesion: 0.20
Nodes (12): defaults, runs-on, run, defaults, runs-on, jobs, backend, frontend (+4 more)

### Community 19 - "Front · arranque e interceptor HTTP"
Cohesion: 0.08
Nodes (21): App, appConfig, API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, CODIGO_DEMO (+13 more)

### Community 20 - "Herramientas · ADRs (build-adrs.py)"
Cohesion: 0.11
Nodes (3): cover(), center(), P()

### Community 21 - "Login · pruebas del servicio"
Cohesion: 0.15
Nodes (3): ReenvioNoPermitido, enmascarar_correo(), ServicioAccesoTest

### Community 22 - "Informe · páginas, rutas y marco común"
Cohesion: 0.11
Nodes (10): ModuloActivoService, EnConstruccion, PanelPage, RevisionListaPage, VistaPreviaPage, BarraSuperior, Marca, MenuLateral (+2 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.11
Nodes (17): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+9 more)

### Community 24 - "Admin · almacén local, semilla y formulario"
Cohesion: 0.31
Nodes (6): NXD, enrichDemoSeed(), makeSeed(), CLAVE_BD, crearAlmacenLocal(), cargar()

### Community 25 - "Admin · Periodos (modelo)"
Cohesion: 0.11
Nodes (12): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006 (+4 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.13
Nodes (13): Alcance, EstadoCaptura, EstadoDocumento, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo, TipoDocumento (+5 more)

### Community 27 - "Informe · panel del docente y errores"
Cohesion: 0.22
Nodes (3): PanelDelDocente, leerErrorInforme(), mensajeDeError()

### Community 28 - "Backend · patrón repositorio (base)"
Cohesion: 0.20
Nodes (3): NoEncontrado, RepositorioDjango, RepositorioPeriodosDjango

### Community 30 - "Admin · Usuarios (modelo)"
Cohesion: 0.10
Nodes (21): hoyLocal(), includes(), crearModeloCatalogos(), coincide(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion() (+13 more)

### Community 31 - "Admin · app principal (funciones)"
Cohesion: 0.13
Nodes (16): nxApp(), fillPeriods(), irConFiltro(), navigate(), render(), renderAudit(), renderCatalogs(), renderHome() (+8 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.29
Nodes (5): PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "Informe · contenido de solo lectura (bloques)"
Cohesion: 0.16
Nodes (24): ContenidoSeccionVista, Bloque, bloques(), bloquesDocencia(), bloquesInvestigacion(), celda(), ContenidoSeccion, contenidoSeccion() (+16 more)

### Community 34 - "Identidad · repositorio Django de usuarios y permisos"
Cohesion: 0.09
Nodes (8): _servicio_sesion(), acceso_a_modulo(), has_permission(), RepositorioUsuariosDjango, ServicioSesion, BusquedasTest, CrearConRolTest, _usuario()

### Community 35 - "Informe · datos de ejemplo, textos y pruebas de reglas"
Cohesion: 0.08
Nodes (28): informe(), informe(), borrador(), AlmacenInforme, armarInforme(), Contenido, Curso, Datos (+20 more)

### Community 36 - "Front · servicio de sesión y guard por rol del Informe"
Cohesion: 0.17
Nodes (3): SesionService, ADR-0006, Window

### Community 37 - "Informe · contrato del repositorio y datos en memoria"
Cohesion: 0.12
Nodes (17): ObservacionesLaterales, TIPO_EVIDENCIA_PDF, InformeRepository, CatalogoInforme, CapturaSeccion, ClaveSeccion, DatosGenerales, Docencia (+9 more)

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 40 - "Login · tiempo y estado del desafío; modelo de módulos"
Cohesion: 0.14
Nodes (13): ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, ErrorAcceso, NOMBRE_ROL, desafioGuard() (+5 more)

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.11
Nodes (17): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearModeloSolicitudes(), ejecutarGestion() (+9 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "Informe · repositorio en memoria (errores)"
Cohesion: 0.16
Nodes (6): copia(), fallo(), InformeMemoriaRepository, Rechazo, recientes(), regla()

### Community 44 - "Admin · montaje en el SIGD (NxApi)"
Cohesion: 0.23
Nodes (10): isActive(), MOD, nav(), navItems(), NAVS, open(), out(), render() (+2 more)

### Community 46 - "Admin · app principal, utilidades y formulario"
Cohesion: 0.17
Nodes (14): esc(), esFechaValida(), fechaDMA(), fechaLegible(), fmt(), stateTag(), input(), select() (+6 more)

### Community 47 - "Informe · reglas de negocio"
Cohesion: 0.11
Nodes (25): IndiceSecciones, avance(), cursoConProblema(), editable(), errorArticulo(), errorConfirmarSeccion(), errorCurso(), errorDocencia() (+17 more)

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.15
Nodes (11): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+3 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.20
Nodes (3): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest

### Community 51 - "Informe · permisos por rol y marco del módulo"
Cohesion: 0.17
Nodes (8): proveerRepositorio(), AvisoFlotante, RolInforme, rolInformeGuard(), correr(), vistaPrevia(), InformeModulo, environment

### Community 52 - "Informe · catálogo en memoria (B–I)"
Cohesion: 0.13
Nodes (15): ACTIVIDADES, C, campo(), CATALOGO_MEMORIA, COMISION, COMITE, DESC, EJE (+7 more)

### Community 53 - "Backend · ids (UUID v7) y migraciones iniciales"
Cohesion: 0.21
Nodes (3): nuevo_id(), uuid7(), Migration

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 166 - "Admin · montaje en el SIGD (host.js)"
Cohesion: 0.11
Nodes (3): NxApi, NX, vistaAdmin

### Community 167 - "Informe · secciones del editor (A, B y registros)"
Cohesion: 0.08
Nodes (26): CampoCatalogo, GrupoActividades, ArticuloAgregado, CapturaB, Casilla, ProyectoAgregado, SeccionInvestigacion, SeccionRegistros (+18 more)

### Community 173 - "Backend · errores de dominio y manejador de la API"
Cohesion: 0.08
Nodes (10): manejador_errores(), ConflictoVersion, ErrorDominio, ReglaNegocio, SinPermiso, Migration, Migration, Migration (+2 more)

### Community 176 - "Backend · modelo, repositorio y servicio de periodos"
Cohesion: 0.23
Nodes (3): EstadoRegistro, Periodo, Meta

### Community 179 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.32
Nodes (12): crearVistaDialogosSolicitudes(), openRequest(), openRequestDetail(), v39AvailableTypes(), v39BindTarget(), v39ShowCurrent(), v39TargetFields(), v39UpdateField() (+4 more)

### Community 180 - "Informe · textos, presentación y avisos"
Cohesion: 0.14
Nodes (13): EstadoPill, AvisosService, accionesFila(), AccionFila, alertasDocente(), informeActivo(), disponibleEnEtapa(), PILDORA_ESTADO (+5 more)

### Community 181 - "CI · trabajos del frontend"
Cohesion: 0.25
Nodes (11): steps, DJANGO_SETTINGS_MODULE, steps, steps, env, name, run, uses (+3 more)

### Community 182 - "Admin · repositorio y migraciones"
Cohesion: 0.31
Nodes (8): idOf(), ADR-0006, crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006, normalizeLegacyRelations(), v41Initialize()

### Community 184 - "Informe · sección A y pestañas"
Cohesion: 0.12
Nodes (9): Pestanas, CampoCurso, SeccionDocencia, Apartado, cursoNuevo(), alternarSinodal(), MIN_JUSTIFICACION, TEXTO_SINODAL (+1 more)

### Community 185 - "Front · guards de sesión y selector de módulos"
Cohesion: 0.13
Nodes (7): routes, invitadoGuard(), moduloGuard(), sesionGuard(), SelectorModulo, Shell, PaginaPendiente

### Community 188 - "Admin · paquete y build"
Cohesion: 0.29
Nodes (7): scripts, build, build:sigd, dev, preview, test, test:actualizar

### Community 191 - "Admin · pruebas de capturas"
Cohesion: 0.33
Nodes (3): entrar(), PANTALLAS, VISTAS

### Community 196 - "Admin · pruebas del encabezado"
Cohesion: 0.50
Nodes (3): ANCHOS, entrar(), VISTAS

## Knowledge Gaps
- **30 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+25 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 863 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **134 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NxApi` connect `Admin · montaje en el SIGD (host.js)` to `Front · servicio de sesión y guard por rol del Informe`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `Usuario` (e.g. with `PeriodosApiTest` and `reiniciar_cuenta_demo_si_toca()`) actually correct?**
  _`Usuario` has 21 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _30 weakly-connected nodes found - possible missing edges._
- **Should `Login · API de acceso (vistas y serializers)` be split into smaller, more focused modules?**
  _Cohesion score 0.058699101004759384 - nodes in this community are weakly interconnected._
- **Why does `NX` connect `Admin · montaje en el SIGD (host.js)` to `Admin · montaje en el SIGD (NxApi)`, `Admin · app principal (funciones)`?**
  _High betweenness centrality (0.105) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `nxApp()` (e.g. with `esFechaValida()` and `fechaDMA()`) actually correct?**
  _`nxApp()` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `Admin · Bitácora (controlador)` be split into smaller, more focused modules?**
  _Cohesion score 0.14210526315789473 - nodes in this community are weakly interconnected._