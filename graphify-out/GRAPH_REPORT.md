# Graph Report - sigd-sistema  (2026-12-06)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2187 nodes · 4647 edges · 204 communities (66 shown, 138 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 375 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d9c14b92`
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
- Identidad · usuario, repositorios y servicios
- Front · repositorios y Administración
- Apps Django por contexto
- Generador de diagramas del modelo
- Admin · Usuarios
- Backend · modelo y repositorio de periodos
- Admin · Catálogos
- Identidad · modelos y modelo base
- Identidad · usuario, repositorios y servicios
- Login · pruebas de la API (acceso, código y activación)
- CI y arranque de Django
- Front · arranque e interceptor HTTP
- Herramientas · ADRs (build-adrs.py)
- Login · pruebas del servicio
- Front · modelo de módulos, barra superior y guards
- Admin · paquete y build
- Admin · almacén local, semilla y formulario
- Admin · Periodos (modelo)
- Backend · enums y exportación
- Informe · paneles del docente y de Jefatura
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
- Login · dominio y servicio de acceso
- Informe · secciones B y C–I
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- Informe · repositorio en memoria (errores)
- Admin · montaje en el SIGD (NxApi)
- Informe · editor (página Mi informe y guardado)
- Admin · utilidades y modelo de solicitudes
- Informe · reglas de negocio
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- Informe · vista previa y «en construcción»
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
- Identidad · datos demo y migraciones
- Backend · ruta de salud
- Login · activación de cuenta (servicio y pruebas)
- Backend · errores de dominio y repositorio genérico
- Login · repositorios en memoria y pruebas del servicio
- Backend · repositorio de periodos en memoria
- Admin · Solicitudes (diálogos)
- Informe · textos y píldora de estado
- CI · trabajos del frontend
- Admin · repositorio y migraciones
- Identidad · pruebas del repositorio Django de usuarios
- Informe · pestañas de apartados
- Login · pantallas y componentes comunes
- Login · pantalla restablecer
- Informe · revisión del jefe
- Admin · paquete y build
- Admin · pruebas de accesibilidad
- CI · arranque del backend
- Admin · pruebas de capturas
- Admin · pruebas del repositorio
- Admin · pruebas de tipografía
- Identidad · permisos por módulo y sesión
- Admin · pruebas de flujos
- Admin · pruebas del encabezado
- Login · pruebas de activación
- Admin · pruebas de datos guardados
- Admin · Usuarios (controlador)
- Login · pruebas de acceso
- Login · pantalla de acceso
- Front · arranque de la app
- Front · shell (marco común)

## God Nodes (most connected - your core abstractions)
1. `@angular/core` - 69 edges
2. `Usuario` - 66 edges
3. `nxApp()` - 49 edges
4. `SesionService` - 46 edges
5. `InformeMemoriaRepository` - 42 edges
6. `ServicioAcceso` - 41 edges
7. `Informe` - 38 edges
8. `@angular/router` - 37 edges
9. `ClaveSeccion` - 35 edges
10. `ServicioAccesoTest` - 34 edges

## Surprising Connections (you probably didn't know these)
- `PeriodoSerializer` --uses--> `Periodo`  [INFERRED]
  backend/apps/estructura/api/serializers.py → backend/apps/estructura/models.py
- `RepositorioPeriodosDjango` --uses--> `Periodo`  [INFERRED]
  backend/apps/estructura/repositorios.py → backend/apps/estructura/models.py
- `RepositorioPeriodosMemoria` --uses--> `Periodo`  [INFERRED]
  backend/apps/estructura/repositorios.py → backend/apps/estructura/models.py
- `Command` --uses--> `Periodo`  [INFERRED]
  backend/apps/identidad/management/commands/sembrar_demo.py → backend/apps/estructura/models.py
- `ServicioPeriodos` --uses--> `NoEncontrado`  [INFERRED]
  backend/apps/estructura/servicios.py → backend/apps/core/excepciones.py

## Import Cycles
- None detected.

## Communities (204 total, 138 thin omitted)

### Community 0 - "Admin · pruebas de Playwright (ayudantes y migraciones)"
Cohesion: 0.24
Nodes (10): CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), NOCHE, diferencias(), CAMPOS (+2 more)

### Community 1 - "Login · API de acceso (vistas y serializers)"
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
Cohesion: 0.10
Nodes (17): ErrorAcceso, COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), CampoCodigo, soloDigitos(), falloDeCodigo() (+9 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Login · repositorio de sesión (http y demo)"
Cohesion: 0.12
Nodes (6): CredencialesAcceso, Desafio, Perfil, fallo(), SesionHttpRepository, SesionMemoriaRepository

### Community 8 - "Identidad · usuario, repositorios y servicios"
Cohesion: 0.12
Nodes (7): DesafioEmitido, IntentosAgotados, DesafioVerificacion, Meta, RepositorioDesafios, hash_codigo(), ServicioAcceso

### Community 9 - "Front · repositorios y Administración"
Cohesion: 0.11
Nodes (10): proveerRepositorio(), PeriodosHttpRepository, PeriodosMemoriaRepository, PeriodosRepository, cargarModulo(), ModuloAdministracion, NuevoPeriodo, Periodo (+2 more)

### Community 10 - "Apps Django por contexto"
Cohesion: 0.05
Nodes (12): AdministracionConfig, BitacoraConfig, CatalogoConfig, CoreConfig, DocentesConfig, DocumentosConfig, EstructuraConfig, IdentidadConfig (+4 more)

### Community 11 - "Generador de diagramas del modelo"
Cohesion: 0.16
Nodes (17): badge(), byName, dot(), edge(), esc(), fs, G, GROUPS (+9 more)

### Community 12 - "Admin · Usuarios"
Cohesion: 0.11
Nodes (13): ADR-0006, nxUsuarios(), crearVistaUsuarios(), crearVistaDialogosUsuarios(), abrirUsuario(), selectInstitutionalArea(), v36Assignments(), v41TeachingOptions() (+5 more)

### Community 13 - "Backend · modelo y repositorio de periodos"
Cohesion: 0.12
Nodes (6): EstadoRegistro, Periodo, Meta, RepositorioPeriodos, ServicioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Identidad · modelos y modelo base"
Cohesion: 0.11
Nodes (7): ModeloBase, Meta, PeriodosApiTest, AsignacionRol, Meta, Rol, Meta

### Community 16 - "Identidad · usuario, repositorios y servicios"
Cohesion: 0.07
Nodes (9): ReglaNegocio, Usuario, Meta, _error_de_duplicado(), RepositorioUsuarios, RepositorioUsuariosMemoria, crear_servicio_usuarios(), ServicioUsuarios (+1 more)

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.11
Nodes (8): AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo(), RecuperacionTest

### Community 18 - "CI y arranque de Django"
Cohesion: 0.20
Nodes (12): defaults, runs-on, run, defaults, runs-on, jobs, backend, frontend (+4 more)

### Community 19 - "Front · arranque e interceptor HTTP"
Cohesion: 0.07
Nodes (22): routes, API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, CODIGO_DEMO, DEMO (+14 more)

### Community 20 - "Herramientas · ADRs (build-adrs.py)"
Cohesion: 0.11
Nodes (3): cover(), center(), P()

### Community 22 - "Front · modelo de módulos, barra superior y guards"
Cohesion: 0.11
Nodes (12): ModuloActivoService, ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, invitadoGuard(), moduloGuard() (+4 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.11
Nodes (17): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+9 more)

### Community 24 - "Admin · almacén local, semilla y formulario"
Cohesion: 0.18
Nodes (9): NXD, enrichDemoSeed(), makeSeed(), nxFormulario(), CLAVE_BD, crearAlmacenLocal(), cargar(), crearPreferencias() (+1 more)

### Community 25 - "Admin · Periodos (modelo)"
Cohesion: 0.11
Nodes (12): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006 (+4 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.13
Nodes (13): Alcance, EstadoCaptura, EstadoDocumento, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo, TipoDocumento (+5 more)

### Community 27 - "Informe · paneles del docente y de Jefatura"
Cohesion: 0.09
Nodes (13): PanelDelDocente, PanelDeJefatura, leerErrorInforme(), mensajeDeError(), accionesFila(), AccionFila, alertasDocente(), informeActivo() (+5 more)

### Community 30 - "Admin · Usuarios (modelo)"
Cohesion: 0.10
Nodes (21): hoyLocal(), includes(), crearModeloCatalogos(), coincide(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion() (+13 more)

### Community 31 - "Admin · app principal (funciones)"
Cohesion: 0.11
Nodes (21): esc(), stateTag(), nxApp(), fillPeriods(), input(), irConFiltro(), navigate(), render() (+13 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.18
Nodes (6): manejador_errores(), PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "Informe · contenido de solo lectura (bloques)"
Cohesion: 0.19
Nodes (19): Bloque, bloques(), bloquesInvestigacion(), celda(), ContenidoSeccion, contenidoSeccion(), evidenciaDe(), evidenciasAnexas() (+11 more)

### Community 34 - "Identidad · repositorio Django de usuarios y permisos"
Cohesion: 0.13
Nodes (4): RepositorioUsuariosDjango, BusquedasTest, CrearConRolTest, _usuario()

### Community 35 - "Informe · datos de ejemplo, textos y pruebas de reglas"
Cohesion: 0.08
Nodes (29): informe(), informe(), borrador(), armarInforme(), Contenido, Curso, Datos, datosIniciales() (+21 more)

### Community 36 - "Front · servicio de sesión y guard por rol del Informe"
Cohesion: 0.14
Nodes (4): SesionService, RolInforme, rolInformeGuard(), correr()

### Community 37 - "Informe · contrato del repositorio y datos en memoria"
Cohesion: 0.13
Nodes (15): ObservacionesLaterales, AlmacenInforme, InformeRepository, CatalogoInforme, CapturaSeccion, ClaveSeccion, Docencia, Evidencia (+7 more)

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "Login · dominio y servicio de acceso"
Cohesion: 0.11
Nodes (10): ErrorDominio, redactar_codigo(), CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, DesafioInvalido, Proposito, ReenvioNoPermitido (+2 more)

### Community 40 - "Informe · secciones B y C–I"
Cohesion: 0.13
Nodes (5): CapturaB, SeccionInvestigacion, SeccionRegistros, Proyecto, RegistroActividad

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.15
Nodes (10): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearVistaSolicitudes(), pintarDetalle() (+2 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "Informe · repositorio en memoria (errores)"
Cohesion: 0.16
Nodes (6): copia(), fallo(), InformeMemoriaRepository, Rechazo, recientes(), regla()

### Community 44 - "Admin · montaje en el SIGD (NxApi)"
Cohesion: 0.16
Nodes (12): NxApi, NX, isActive(), MOD, nav(), navItems(), NAVS, open() (+4 more)

### Community 46 - "Admin · utilidades y modelo de solicitudes"
Cohesion: 0.29
Nodes (10): esFechaValida(), fechaLegible(), crearModeloSolicitudes(), ejecutarGestion(), registrarNueva(), revisarGestion(), revisarNueva(), v39ApplyRequest() (+2 more)

### Community 47 - "Informe · reglas de negocio"
Cohesion: 0.10
Nodes (32): CampoCurso, SeccionDocencia, bloquesDocencia(), cursoNuevo(), alternarSinodal(), avance(), cursoConProblema(), editable() (+24 more)

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.15
Nodes (11): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+3 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.20
Nodes (3): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest

### Community 51 - "Informe · vista previa y «en construcción»"
Cohesion: 0.33
Nodes (3): EnConstruccion, vistaPrevia(), VistaPreviaPage

### Community 52 - "Informe · catálogo en memoria (B–I)"
Cohesion: 0.13
Nodes (15): ACTIVIDADES, C, campo(), CATALOGO_MEMORIA, COMISION, COMITE, DESC, EJE (+7 more)

### Community 53 - "Backend · ids (UUID v7) y migraciones iniciales"
Cohesion: 0.21
Nodes (3): nuevo_id(), uuid7(), Migration

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 167 - "Informe · secciones del editor (A, B y registros)"
Cohesion: 0.09
Nodes (24): CampoCatalogo, GrupoActividades, ArticuloAgregado, Casilla, ProyectoAgregado, AvisosService, actividadesGenericas(), aNumero() (+16 more)

### Community 173 - "Identidad · datos demo y migraciones"
Cohesion: 0.08
Nodes (7): Command, Migration, Migration, Migration, Migration, Migration, Migration

### Community 175 - "Login · activación de cuenta (servicio y pruebas)"
Cohesion: 0.17
Nodes (3): CredencialesInvalidas, _normalizar(), ServicioActivacionTest

### Community 176 - "Backend · errores de dominio y repositorio genérico"
Cohesion: 0.23
Nodes (3): ConflictoVersion, NoEncontrado, SinPermiso

### Community 177 - "Login · repositorios en memoria y pruebas del servicio"
Cohesion: 0.15
Nodes (3): RepositorioDesafiosMemoria, Codigos, Reloj

### Community 179 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.32
Nodes (12): crearVistaDialogosSolicitudes(), openRequest(), openRequestDetail(), v39AvailableTypes(), v39BindTarget(), v39ShowCurrent(), v39TargetFields(), v39UpdateField() (+4 more)

### Community 180 - "Informe · textos y píldora de estado"
Cohesion: 0.17
Nodes (11): ContenidoSeccionVista, EstadoPill, IndiceSecciones, ICONO_ESTADO, PILDORA_ESTADO, SECCIONES, TEXTO_ESTADO, TEXTO_ESTADO_SECCION (+3 more)

### Community 181 - "CI · trabajos del frontend"
Cohesion: 0.25
Nodes (11): steps, DJANGO_SETTINGS_MODULE, steps, steps, env, name, run, uses (+3 more)

### Community 182 - "Admin · repositorio y migraciones"
Cohesion: 0.22
Nodes (11): fechaDMA(), fmt(), idOf(), ADR-0006, crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006 (+3 more)

### Community 185 - "Login · pantallas y componentes comunes"
Cohesion: 0.08
Nodes (14): ActivarPage, desafioGuard(), errorDeCorreo(), MarcoAcceso, RecuperarPage, ADR-0006, Window, AvisoFlotante (+6 more)

### Community 188 - "Admin · paquete y build"
Cohesion: 0.29
Nodes (7): scripts, build, build:sigd, dev, preview, test, test:actualizar

### Community 191 - "Admin · pruebas de capturas"
Cohesion: 0.33
Nodes (3): entrar(), PANTALLAS, VISTAS

### Community 194 - "Identidad · permisos por módulo y sesión"
Cohesion: 0.20
Nodes (4): acceso_a_modulo(), has_permission(), PerfilSesion, ServicioSesion

### Community 196 - "Admin · pruebas del encabezado"
Cohesion: 0.50
Nodes (3): ANCHOS, entrar(), VISTAS

### Community 199 - "Admin · Usuarios (controlador)"
Cohesion: 0.29
Nodes (8): crearControladorUsuarios(), abrir(), dibujarPermisos(), importar(), init(), render(), renderPermisos(), ADR-0006

## Knowledge Gaps
- **30 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+25 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 866 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **138 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NxApi` connect `Admin · montaje en el SIGD (NxApi)` to `Login · pantallas y componentes comunes`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `Usuario` (e.g. with `PeriodosApiTest` and `reiniciar_cuenta_demo_si_toca()`) actually correct?**
  _`Usuario` has 21 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _30 weakly-connected nodes found - possible missing edges._
- **Should `Login · API de acceso (vistas y serializers)` be split into smaller, more focused modules?**
  _Cohesion score 0.05704365079365079 - nodes in this community are weakly interconnected._
- **Why does `NX` connect `Admin · montaje en el SIGD (NxApi)` to `Admin · montaje en el SIGD (host.js)`, `Admin · app principal (funciones)`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `nxApp()` (e.g. with `esFechaValida()` and `fechaDMA()`) actually correct?**
  _`nxApp()` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `Admin · Bitácora (controlador)` be split into smaller, more focused modules?**
  _Cohesion score 0.14210526315789473 - nodes in this community are weakly interconnected._