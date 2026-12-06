# Graph Report - sigd-sistema  (2026-12-06)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2193 nodes · 4691 edges · 201 communities (58 shown, 143 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 376 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `a081ce9f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Admin · pruebas de Playwright (ayudantes y migraciones)
- Login · serializers de la API de acceso
- Admin · montaje en el SIGD y Bitácora
- Config Angular (angular.json)
- Docker Compose (con Mailpit)
- Login · pantallas y componentes comunes
- Dependencias del frontend
- Informe · sección A (docencia) y reglas
- Login · vistas de activación y recuperación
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
- Front · modelo de módulos, barra superior y guards
- Admin · paquete y build
- Admin · almacén local, semilla y formulario
- Admin · Periodos (modelo)
- Backend · enums y exportación
- Informe · panel del docente y presentación
- Backend · patrón repositorio (base)
- Backend · repositorio genérico
- Admin · Usuarios (modelo)
- Admin · app principal (funciones)
- Backend · manejador de errores y API de periodos
- Informe · contenido de solo lectura (bloques)
- Identidad · repositorio Django de usuarios y permisos
- Informe · datos de ejemplo, textos y pruebas de reglas
- Front · servicio de sesión y guard por rol del Informe
- Informe · contrato del repositorio, modelos y textos
- Herramientas · PDF (pdf.cjs)
- Login · dominio y servicio de acceso
- Informe · secciones B y C–I
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- Informe · repositorio en memoria (errores)
- Identidad · alta de usuarios (vista y serializer)
- Informe · editor (página Mi informe y guardado)
- Admin · utilidades y modelo de solicitudes
- Informe · reglas de negocio
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- Informe · vista previa
- Login · vistas y rutas de la API
- Backend · ids (UUID v7) y migraciones iniciales
- Backend · gestor de usuarios
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- Login · reglas de composición de contraseña
- Herramientas · diagrama E-R (generate-er.cjs)
- Identidad · pruebas del alta de usuarios (servicio)
- Identidad · pruebas de la API de alta de usuarios
- Login · vistas públicas
- Informe · secciones del editor (A, B y registros)
- Backend · configuración (settings)
- Login · pruebas de sesión
- Informe · repositorio HTTP
- Backend · modelo base y vigencia
- Identidad · migración de correo sin mayúsculas
- Backend · ruta de salud
- Backend · pruebas de la API de periodos
- Backend · errores de dominio y repositorio genérico
- Login · repositorios en memoria y pruebas del servicio
- Identidad · serializer de usuario
- Admin · Solicitudes (diálogos)
- Informe · pruebas del editor
- CI · trabajos del frontend
- Admin · repositorio y migraciones
- Informe · pruebas de la revisión
- Informe · pestañas de apartados
- Informe · panel de Jefatura y permisos por rol
- Front · marca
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
- Front · selector de módulos
- Admin · pruebas de datos guardados
- Front · shell (marco común)

## God Nodes (most connected - your core abstractions)
1. `@angular/core` - 69 edges
2. `Usuario` - 66 edges
3. `nxApp()` - 49 edges
4. `SesionService` - 47 edges
5. `InformeMemoriaRepository` - 43 edges
6. `ServicioAcceso` - 41 edges
7. `Informe` - 40 edges
8. `@angular/router` - 39 edges
9. `ClaveSeccion` - 35 edges
10. `ServicioAccesoTest` - 34 edges

## Surprising Connections (you probably didn't know these)
- `AccesoView` --uses--> `AccesoSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `ActivacionView` --uses--> `ActivacionSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `ActivarView` --uses--> `ActivarSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `UsuariosView` --uses--> `AltaUsuarioSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `RecuperacionView` --uses--> `RecuperacionSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py

## Import Cycles
- None detected.

## Communities (201 total, 143 thin omitted)

### Community 0 - "Admin · pruebas de Playwright (ayudantes y migraciones)"
Cohesion: 0.24
Nodes (10): CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), NOCHE, diferencias(), CAMPOS (+2 more)

### Community 1 - "Login · serializers de la API de acceso"
Cohesion: 0.15
Nodes (7): AccesoSerializer, ActivacionSerializer, ActivarSerializer, AltaUsuarioSerializer, RecuperacionSerializer, RestablecerSerializer, RestablecerView

### Community 2 - "Admin · montaje en el SIGD y Bitácora"
Cohesion: 0.05
Nodes (23): NxApi, crearControladorBitacora(), exportar(), init(), render(), ADR-0006, nxBitacora(), crearModeloBitacora() (+15 more)

### Community 3 - "Config Angular (angular.json)"
Cohesion: 0.04
Nodes (47): build, serve, test, builder, configurations, defaultConfiguration, options, cli (+39 more)

### Community 4 - "Docker Compose (con Mailpit)"
Cohesion: 0.04
Nodes (46): build, command, depends_on, env_file, environment, ports, volumes, context (+38 more)

### Community 5 - "Login · pantallas y componentes comunes"
Cohesion: 0.06
Nodes (23): ErrorAcceso, COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), AccesoPage, ActivarPage, CampoCodigo (+15 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (42): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+34 more)

### Community 7 - "Informe · sección A (docencia) y reglas"
Cohesion: 0.16
Nodes (11): CampoCurso, SeccionDocencia, bloquesDocencia(), cursoNuevo(), alternarSinodal(), faltaJustificacion(), MIN_JUSTIFICACION, porcentajeReprobacion() (+3 more)

### Community 8 - "Login · vistas de activación y recuperación"
Cohesion: 0.20
Nodes (5): ActivacionView, DatosInvalidos, _desafio(), RecuperacionView, _validar()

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
Cohesion: 0.11
Nodes (7): EstadoRegistro, Periodo, Meta, RepositorioPeriodos, RepositorioPeriodosMemoria, ServicioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Identidad · modelos, migraciones y datos demo"
Cohesion: 0.06
Nodes (13): ReglaNegocio, ModeloBase, Meta, Command, Migration, Migration, Migration, Migration (+5 more)

### Community 16 - "Identidad · usuario, repositorios y servicios"
Cohesion: 0.06
Nodes (9): Usuario, Meta, _error_de_duplicado(), RepositorioUsuarios, crear_servicio_usuarios(), _normalizar(), PerfilSesion, ServicioUsuarios (+1 more)

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "CI y arranque de Django"
Cohesion: 0.20
Nodes (12): defaults, runs-on, run, defaults, runs-on, jobs, backend, frontend (+4 more)

### Community 19 - "Front · arranque e interceptor HTTP"
Cohesion: 0.07
Nodes (21): API, ErrorApi, Desafio, CODIGO_DEMO, DEMO, DesafioDemo, enmascararCorreo(), fallo() (+13 more)

### Community 20 - "Herramientas · ADRs (build-adrs.py)"
Cohesion: 0.11
Nodes (3): cover(), center(), P()

### Community 22 - "Front · modelo de módulos, barra superior y guards"
Cohesion: 0.09
Nodes (23): routes, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, ModuloActivoService, ElementoNav, ModuloId, ModuloSigd (+15 more)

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

### Community 27 - "Informe · panel del docente y presentación"
Cohesion: 0.15
Nodes (6): PanelDelDocente, accionesFila(), AccionFila, alertasDocente(), informeActivo(), ResumenInforme

### Community 29 - "Backend · repositorio genérico"
Cohesion: 0.17
Nodes (3): NoEncontrado, Repositorio, RepositorioMemoria

### Community 30 - "Admin · Usuarios (modelo)"
Cohesion: 0.10
Nodes (20): hoyLocal(), includes(), crearModeloCatalogos(), coincide(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion() (+12 more)

### Community 31 - "Admin · app principal (funciones)"
Cohesion: 0.09
Nodes (24): esc(), fechaDMA(), fmt(), stateTag(), nxApp(), fillPeriods(), input(), render() (+16 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.18
Nodes (6): manejador_errores(), PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "Informe · contenido de solo lectura (bloques)"
Cohesion: 0.22
Nodes (16): Bloque, bloques(), bloquesInvestigacion(), celda(), contenidoSeccion(), evidenciaDe(), evidenciasAnexas(), fila() (+8 more)

### Community 34 - "Identidad · repositorio Django de usuarios y permisos"
Cohesion: 0.11
Nodes (5): RepositorioUsuariosDjango, BusquedasTest, CrearConRolTest, CuentaActivaConRolTest, _usuario()

### Community 35 - "Informe · datos de ejemplo, textos y pruebas de reglas"
Cohesion: 0.09
Nodes (26): informe(), informe(), borrador(), armarInforme(), Curso, Datos, datosIniciales(), DOCENTES_DEMO (+18 more)

### Community 37 - "Informe · contrato del repositorio, modelos y textos"
Cohesion: 0.08
Nodes (32): ContenidoSeccionVista, EstadoPill, IndiceSecciones, ObservacionesLaterales, AvisosService, ContenidoSeccion, leerErrorInforme(), mensajeDeError() (+24 more)

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "Login · dominio y servicio de acceso"
Cohesion: 0.08
Nodes (21): ErrorDominio, redactar_codigo(), CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, CredencialesInvalidas, DesafioEmitido, DesafioInvalido (+13 more)

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.15
Nodes (10): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearVistaSolicitudes(), pintarDetalle() (+2 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "Informe · repositorio en memoria (errores)"
Cohesion: 0.09
Nodes (9): CredencialesAcceso, Perfil, SesionHttpRepository, copia(), fallo(), InformeMemoriaRepository, Rechazo, recientes() (+1 more)

### Community 44 - "Identidad · alta de usuarios (vista y serializer)"
Cohesion: 0.18
Nodes (5): DesafioIdSerializer, ActivarView, DemasiadasSolicitudes, ReenviarCodigoView, VistaAccesoPublica

### Community 46 - "Admin · utilidades y modelo de solicitudes"
Cohesion: 0.29
Nodes (10): esFechaValida(), fechaLegible(), crearModeloSolicitudes(), ejecutarGestion(), registrarNueva(), revisarGestion(), revisarNueva(), v39ApplyRequest() (+2 more)

### Community 47 - "Informe · reglas de negocio"
Cohesion: 0.14
Nodes (23): avance(), cursoConProblema(), editable(), errorArticulo(), errorConfirmarSeccion(), errorCurso(), errorDocencia(), errorEnvio() (+15 more)

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.14
Nodes (13): irConFiltro(), navigate(), crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio() (+5 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.20
Nodes (3): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest

### Community 53 - "Backend · ids (UUID v7) y migraciones iniciales"
Cohesion: 0.21
Nodes (3): nuevo_id(), uuid7(), Migration

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 167 - "Informe · secciones del editor (A, B y registros)"
Cohesion: 0.06
Nodes (43): CampoCatalogo, GrupoActividades, ArticuloAgregado, CapturaB, Casilla, ProyectoAgregado, SeccionRegistros, actividadesGenericas() (+35 more)

### Community 177 - "Login · repositorios en memoria y pruebas del servicio"
Cohesion: 0.08
Nodes (5): RepositorioDesafiosMemoria, RepositorioUsuariosMemoria, Codigos, Reloj, ServicioActivacionTest

### Community 179 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.32
Nodes (12): crearVistaDialogosSolicitudes(), openRequest(), openRequestDetail(), v39AvailableTypes(), v39BindTarget(), v39ShowCurrent(), v39TargetFields(), v39UpdateField() (+4 more)

### Community 181 - "CI · trabajos del frontend"
Cohesion: 0.25
Nodes (11): steps, DJANGO_SETTINGS_MODULE, steps, steps, env, name, run, uses (+3 more)

### Community 182 - "Admin · repositorio y migraciones"
Cohesion: 0.23
Nodes (10): idOf(), ADR-0006, crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006, normalizeLegacyRelations(), v41Initialize() (+2 more)

### Community 185 - "Informe · panel de Jefatura y permisos por rol"
Cohesion: 0.09
Nodes (12): proveerRepositorio(), AvisoFlotante, PanelDeJefatura, RolInforme, rolInformeGuard(), correr(), vistaPrevia(), InformeModulo (+4 more)

### Community 188 - "Admin · paquete y build"
Cohesion: 0.29
Nodes (7): scripts, build, build:sigd, dev, preview, test, test:actualizar

### Community 191 - "Admin · pruebas de capturas"
Cohesion: 0.33
Nodes (3): entrar(), PANTALLAS, VISTAS

### Community 194 - "Identidad · permisos por módulo y sesión"
Cohesion: 0.28
Nodes (3): acceso_a_modulo(), has_permission(), ServicioSesion

### Community 196 - "Admin · pruebas del encabezado"
Cohesion: 0.50
Nodes (3): ANCHOS, entrar(), VISTAS

## Knowledge Gaps
- **30 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+25 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 869 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **143 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NxApi` connect `Admin · montaje en el SIGD y Bitácora` to `Front · modelo de módulos, barra superior y guards`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `Usuario` (e.g. with `PeriodosApiTest` and `reiniciar_cuenta_demo_si_toca()`) actually correct?**
  _`Usuario` has 21 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _30 weakly-connected nodes found - possible missing edges._
- **Should `Admin · montaje en el SIGD y Bitácora` be split into smaller, more focused modules?**
  _Cohesion score 0.05052790346907994 - nodes in this community are weakly interconnected._
- **Why does `NX` connect `Admin · montaje en el SIGD y Bitácora` to `Admin · app principal (funciones)`?**
  _High betweenness centrality (0.100) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `nxApp()` (e.g. with `esFechaValida()` and `fechaDMA()`) actually correct?**
  _`nxApp()` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `Config Angular (angular.json)` be split into smaller, more focused modules?**
  _Cohesion score 0.044326241134751775 - nodes in this community are weakly interconnected._