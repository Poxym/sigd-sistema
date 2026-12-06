# Graph Report - sigd-sistema  (2026-12-06)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2035 nodes · 4088 edges · 179 communities (55 shown, 124 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 373 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `365fa863`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Admin · pruebas de Playwright
- Login · serializers de la API de acceso
- Admin · Bitácora (controlador)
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
- Admin · app principal (nxApp)
- Admin · Periodos (modelo)
- Backend · enums y exportación
- Informe · panel del docente y estado
- Backend · patrón repositorio (base)
- Backend · repositorio genérico
- Admin · Usuarios (modelo)
- Admin · app principal (funciones)
- Backend · manejador de errores y API de periodos
- Login · repositorios en memoria y pruebas del servicio
- Identidad · repositorio Django de usuarios y permisos
- Informe · datos de ejemplo, textos y pruebas de reglas
- Front · servicio de sesión y selector de módulos
- Informe · contrato del repositorio y datos en memoria
- Herramientas · PDF (pdf.cjs)
- Backend · enums y migraciones
- Front · modelo de módulos, shell y rutas
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- Informe · repositorio en memoria (errores)
- Admin · montaje en el SIGD (NxApi)
- Login · pantalla restablecer y estado del desafío
- Admin · repositorio y migraciones
- Informe · reglas de negocio
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- Login · servicio de acceso y desafíos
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
- Informe · marco del módulo y avisos
- Backend · configuración (settings)
- Login · pruebas de sesión
- InformeHttpRepository
- Backend · modelo base y vigencia
- Backend · errores de dominio
- Backend · ruta de salud
- Admin · Solicitudes (diálogos)
- Backend · pruebas de la API de periodos
- Identidad · migración inicial

## God Nodes (most connected - your core abstractions)
1. `Usuario` - 66 edges
2. `@angular/core` - 56 edges
3. `nxApp()` - 49 edges
4. `SesionService` - 42 edges
5. `ServicioAcceso` - 41 edges
6. `InformeMemoriaRepository` - 39 edges
7. `ServicioAccesoTest` - 34 edges
8. `Rol` - 33 edges
9. `AltaUsuarioTest` - 32 edges
10. `RepositorioUsuariosDjango` - 31 edges

## Surprising Connections (you probably didn't know these)
- `PeriodoSerializer` --uses--> `Periodo`  [INFERRED]
  backend/apps/estructura/api/serializers.py → backend/apps/estructura/models.py
- `Periodo` --uses--> `EstadoRegistro`  [INFERRED]
  backend/apps/estructura/models.py → backend/apps/core/enums.py
- `RepositorioPeriodosDjango` --uses--> `Periodo`  [INFERRED]
  backend/apps/estructura/repositorios.py → backend/apps/estructura/models.py
- `Command` --uses--> `Periodo`  [INFERRED]
  backend/apps/identidad/management/commands/sembrar_demo.py → backend/apps/estructura/models.py
- `ServicioPeriodos` --uses--> `NoEncontrado`  [INFERRED]
  backend/apps/estructura/servicios.py → backend/apps/core/excepciones.py

## Import Cycles
- None detected.

## Communities (179 total, 124 thin omitted)

### Community 0 - "Admin · pruebas de Playwright"
Cohesion: 0.08
Nodes (23): entrar(), VISTAS, CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), entrar() (+15 more)

### Community 1 - "Login · serializers de la API de acceso"
Cohesion: 0.06
Nodes (23): AccesoSerializer, ActivacionSerializer, ActivarSerializer, AltaUsuarioSerializer, DesafioIdSerializer, RecuperacionSerializer, RestablecerSerializer, UsuarioSerializer (+15 more)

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
Cohesion: 0.06
Nodes (18): ErrorAcceso, COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), AccesoPage, ActivarPage, CampoCodigo (+10 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Login · repositorio de sesión (http y demo)"
Cohesion: 0.11
Nodes (5): CredencialesAcceso, Perfil, fallo(), SesionHttpRepository, SesionMemoriaRepository

### Community 8 - "Login · dominio y correo"
Cohesion: 0.11
Nodes (14): ErrorDominio, redactar_codigo(), CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, CredencialesInvalidas, DesafioInvalido, IntentosAgotados (+6 more)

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
Cohesion: 0.12
Nodes (6): Periodo, Meta, RepositorioPeriodos, RepositorioPeriodosMemoria, ServicioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Identidad · modelos, migraciones y datos demo"
Cohesion: 0.09
Nodes (7): ReglaNegocio, Command, Migration, AsignacionRol, Meta, Rol, Meta

### Community 16 - "Identidad · usuario, repositorios y servicios"
Cohesion: 0.07
Nodes (8): Usuario, Meta, _error_de_duplicado(), RepositorioUsuarios, crear_servicio_usuarios(), _normalizar(), PerfilSesion, ServicioUsuarios

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "CI y arranque de Django"
Cohesion: 0.10
Nodes (25): defaults, runs-on, steps, run, DJANGO_SETTINGS_MODULE, defaults, runs-on, steps (+17 more)

### Community 19 - "Front · arranque e interceptor HTTP"
Cohesion: 0.08
Nodes (20): App, appConfig, API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, CODIGO_DEMO (+12 more)

### Community 20 - "Herramientas · ADRs (build-adrs.py)"
Cohesion: 0.11
Nodes (3): cover(), center(), P()

### Community 22 - "Informe · páginas, rutas y marco común"
Cohesion: 0.09
Nodes (15): ModuloActivoService, proveerRepositorio(), EnConstruccion, vistaPrevia(), MiInformePage, PanelPage, RevisionListaPage, RevisionPage (+7 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "Admin · app principal (nxApp)"
Cohesion: 0.11
Nodes (21): NXD, enrichDemoSeed(), makeSeed(), esc(), esFechaValida(), fechaDMA(), fechaLegible(), fmt() (+13 more)

### Community 25 - "Admin · Periodos (modelo)"
Cohesion: 0.11
Nodes (12): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006 (+4 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.25
Nodes (6): FormatoExportacion, Archivo, DatosExportacion, Exportable, Exportador, ServicioExportacion

### Community 27 - "Informe · panel del docente y estado"
Cohesion: 0.12
Nodes (13): EstadoPill, PanelDelDocente, leerErrorInforme(), mensajeDeError(), dos(), fecha(), fechaHora(), accionesFila() (+5 more)

### Community 30 - "Admin · Usuarios (modelo)"
Cohesion: 0.09
Nodes (21): hoyLocal(), includes(), crearModeloCatalogos(), coincide(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion() (+13 more)

### Community 31 - "Admin · app principal (funciones)"
Cohesion: 0.13
Nodes (15): nxApp(), fillPeriods(), irConFiltro(), navigate(), render(), renderAudit(), renderCatalogs(), renderHome() (+7 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.18
Nodes (6): manejador_errores(), PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "Login · repositorios en memoria y pruebas del servicio"
Cohesion: 0.08
Nodes (6): RepositorioDesafiosMemoria, RepositorioUsuariosMemoria, Codigos, Reloj, ServicioActivacionTest, _cuenta()

### Community 34 - "Identidad · repositorio Django de usuarios y permisos"
Cohesion: 0.09
Nodes (8): acceso_a_modulo(), has_permission(), RepositorioUsuariosDjango, ServicioSesion, BusquedasTest, CrearConRolTest, CuentaActivaConRolTest, _usuario()

### Community 35 - "Informe · datos de ejemplo, textos y pruebas de reglas"
Cohesion: 0.07
Nodes (38): borrador(), PILDORA_ESTADO, SECCIONES, TEXTO_ESTADO, TEXTO_ESTADO_SECCION, TEXTO_SIN_ACTIVIDAD, TEXTO_SINODAL, armarInforme() (+30 more)

### Community 36 - "Front · servicio de sesión y selector de módulos"
Cohesion: 0.11
Nodes (7): Desafio, NOMBRE_ROL, SesionService, desafioGuard(), ADR-0006, Window, SelectorModulo

### Community 37 - "Informe · contrato del repositorio y datos en memoria"
Cohesion: 0.12
Nodes (15): AlmacenInforme, DOCENTES_DEMO, PERIODO_ACTIVO, fallo(), recientes(), TIPO_EVIDENCIA_PDF, InformeRepository, CatalogoInforme (+7 more)

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "Backend · enums y migraciones"
Cohesion: 0.09
Nodes (14): Alcance, EstadoCaptura, EstadoDocumento, EstadoRegistro, EstadoSeccion, EstadoUsuario, Modulo, TipoDocumento (+6 more)

### Community 40 - "Front · modelo de módulos, shell y rutas"
Cohesion: 0.12
Nodes (11): routes, ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, invitadoGuard(), moduloGuard() (+3 more)

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.11
Nodes (17): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearModeloSolicitudes(), ejecutarGestion() (+9 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "Informe · repositorio en memoria (errores)"
Cohesion: 0.18
Nodes (4): copia(), InformeMemoriaRepository, Rechazo, regla()

### Community 44 - "Admin · montaje en el SIGD (NxApi)"
Cohesion: 0.16
Nodes (12): NxApi, NX, isActive(), MOD, nav(), navItems(), NAVS, open() (+4 more)

### Community 45 - "Login · pantalla restablecer y estado del desafío"
Cohesion: 0.36
Nodes (5): EstadoDesafio, minutosEnPalabras(), mmss(), relojPorSegundo(), segundosHasta()

### Community 46 - "Admin · repositorio y migraciones"
Cohesion: 0.36
Nodes (8): idOf(), crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006, normalizeLegacyRelations(), v41Initialize(), guardarCuenta()

### Community 47 - "Informe · reglas de negocio"
Cohesion: 0.13
Nodes (30): alternarSinodal(), avance(), cursoConProblema(), editable(), errorArticulo(), errorConfirmarSeccion(), errorCurso(), errorDocencia() (+22 more)

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.15
Nodes (11): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+3 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.20
Nodes (3): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest

### Community 51 - "Login · servicio de acceso y desafíos"
Cohesion: 0.12
Nodes (6): DesafioEmitido, DesafioVerificacion, Meta, RepositorioDesafios, hash_codigo(), ServicioAcceso

### Community 52 - "Informe · catálogo en memoria (B–I)"
Cohesion: 0.11
Nodes (23): ACTIVIDADES, C, campo(), CATALOGO_MEMORIA, COMISION, COMITE, DESC, EJE (+15 more)

### Community 53 - "Backend · ids (UUID v7) y migraciones iniciales"
Cohesion: 0.21
Nodes (3): nuevo_id(), uuid7(), Migration

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 167 - "Informe · marco del módulo y avisos"
Cohesion: 0.23
Nodes (4): AvisoFlotante, AvisosService, disponibleEnEtapa(), InformeModulo

### Community 173 - "Backend · errores de dominio"
Cohesion: 0.23
Nodes (3): ConflictoVersion, NoEncontrado, SinPermiso

### Community 176 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.32
Nodes (12): crearVistaDialogosSolicitudes(), openRequest(), openRequestDetail(), v39AvailableTypes(), v39BindTarget(), v39ShowCurrent(), v39TargetFields(), v39UpdateField() (+4 more)

## Knowledge Gaps
- **30 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+25 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 831 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **124 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NX` connect `Admin · montaje en el SIGD (NxApi)` to `Admin · montaje en el SIGD (host.js)`, `Admin · app principal (funciones)`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `Usuario` (e.g. with `PeriodosApiTest` and `reiniciar_cuenta_demo_si_toca()`) actually correct?**
  _`Usuario` has 21 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _30 weakly-connected nodes found - possible missing edges._
- **Should `Admin · pruebas de Playwright` be split into smaller, more focused modules?**
  _Cohesion score 0.075990675990676 - nodes in this community are weakly interconnected._
- **Why does `NxApi` connect `Admin · montaje en el SIGD (NxApi)` to `Front · servicio de sesión y selector de módulos`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `nxApp()` (e.g. with `esFechaValida()` and `fechaDMA()`) actually correct?**
  _`nxApp()` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `Login · serializers de la API de acceso` be split into smaller, more focused modules?**
  _Cohesion score 0.05576923076923077 - nodes in this community are weakly interconnected._