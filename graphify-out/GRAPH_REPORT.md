# Graph Report - sigd-informe-2  (2026-12-07)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2885 nodes · 6446 edges · 207 communities (78 shown, 129 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 638 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `df7759e0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Admin · ayudantes de pruebas
- Identidad · serializers de la API
- bitacora/index.js
- Config Angular (angular.json)
- Docker Compose (con Mailpit)
- Informe · paneles del docente y jefatura
- Dependencias del frontend
- Front · servicio y repositorio de sesión
- Login · dominio y correo
- Front · repositorios y Administración
- Apps Django por contexto
- Generador de diagramas del modelo
- Admin · Usuarios
- Backend · repositorio genérico y periodos
- Admin · Catálogos
- Docentes · modelos y repositorios (Chen V2)
- Identidad · usuarios, repositorio y servicio
- Login · pruebas de la API (acceso, código y activación)
- run
- Front · arranque e interceptor HTTP
- build-adrs.py
- _Casos
- Front · rutas, guards y módulo activo
- Admin · paquete y build
- app.js
- crearModeloPeriodos
- Backend · enums y exportación
- Login · pruebas de acceso
- nxApp
- ServicioAcceso
- Admin · reglas de Usuarios y Catálogos
- Admin · adaptador HTTP de cuentas
- Backend · manejador de errores y API de periodos
- Login · desafíos en memoria (pruebas)
- RepositorioUsuariosDjango
- .detalle
- Informe · editor y sección investigación
- Informe · reglas y sección docencia
- Herramientas · PDF (pdf.cjs)
- django_db
- Identidad · roles, asignaciones y errores
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- Admin · almacenamiento local y migraciones
- Reportes · motor de Vicerrectoría (front)
- Informe · repositorio en memoria
- Login · pantallas de acceso (front)
- Identidad · datos demo
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- Informe · contrato del repositorio
- Backend · endpoint de salud
- Informe · modelos y revisión del jefe
- sigd.js
- EventoAuditoria
- Reportes · simulación y modelo del tablero (front)
- .editar
- AltaCompletaTest
- Reportes · pruebas del padrón
- steps
- Backend · repositorio genérico
- Reportes · padrón: servicio y repositorios
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- Informe · bloques y fechas
- Backend · repositorio genérico y periodos
- Herramientas · diagrama E-R (generate-er.cjs)
- AltaUsuarioTest
- Identidad · pruebas de la API de alta de usuarios
- postgres
- Informe · datos de ejemplo
- backend
- host.js
- Login · pruebas de activación
- SesionTest
- crear_servicio_acceso
- Informe · catálogos en memoria
- Informe · pantalla Mi informe
- cuenta
- identidad/api/urls.py
- PeriodosApiTest
- Identidad · pruebas de los roles iniciales
- Identidad · vistas de la API
- Informe · repositorio http (para cuando exista la API)
- Front · repositorio de sesión
- Estructura · campus y carreras
- Admin · pruebas de Usuarios en el SIGD
- Admin · Solicitudes (diálogos)
- Reportes · padrón: servicio y repositorios
- GestorUsuarios
- ConVigencia
- Admin · pruebas del repositorio
- ListaConsultasFijasTest
- base.py
- ComposicionValidator
- VistaPreviaPage
- accesibilidad.spec.mjs
- Pestanas
- mi-informe.page.spec.ts
- revision.page.spec.ts
- capturas.spec.mjs
- tipografia.spec.mjs
- opciones
- Reportes · API del padrón y permiso de módulo
- flujos.spec.mjs
- Command
- encabezado.spec.mjs
- datos-guardados.spec.mjs

## God Nodes (most connected - your core abstractions)
1. `Usuario` - 100 edges
2. `@angular/core` - 71 edges
3. `crearMotorVicerrectoria()` - 70 edges
4. `Rol` - 57 edges
5. `nxApp()` - 51 edges
6. `SesionService` - 47 edges
7. `InformeMemoriaRepository` - 43 edges
8. `RepositorioUsuariosMemoria` - 43 edges
9. `ServicioAcceso` - 42 edges
10. `ServicioUsuarios` - 41 edges

## Surprising Connections (you probably didn't know these)
- `AccesoView` --uses--> `AccesoSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `ActivarView` --uses--> `ActivarSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `UsuariosView` --uses--> `AltaUsuarioSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `ReenviarCodigoView` --uses--> `DesafioIdSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `UsuarioDetalleView` --uses--> `EdicionUsuarioSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py

## Import Cycles
- None detected.

## Communities (207 total, 129 thin omitted)

### Community 0 - "Admin · ayudantes de pruebas"
Cohesion: 0.23
Nodes (11): CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), NOCHE, diferencias(), estados() (+3 more)

### Community 1 - "Identidad · serializers de la API"
Cohesion: 0.12
Nodes (9): AccesoSerializer, ActivacionSerializer, ActivarSerializer, AltaUsuarioSerializer, DesafioIdSerializer, EdicionUsuarioSerializer, RecuperacionSerializer, RestablecerSerializer (+1 more)

### Community 2 - "bitacora/index.js"
Cohesion: 0.14
Nodes (10): crearControladorBitacora(), exportar(), init(), render(), ADR-0006, nxBitacora(), crearModeloBitacora(), ADR-0006 (+2 more)

### Community 3 - "Config Angular (angular.json)"
Cohesion: 0.04
Nodes (47): build, serve, test, builder, configurations, defaultConfiguration, options, cli (+39 more)

### Community 4 - "Docker Compose (con Mailpit)"
Cohesion: 0.04
Nodes (46): build, command, depends_on, env_file, environment, ports, volumes, context (+38 more)

### Community 5 - "Informe · paneles del docente y jefatura"
Cohesion: 0.06
Nodes (22): AvisoFlotante, EstadoPill, PanelDelDocente, PanelDeJefatura, AvisosService, leerErrorInforme(), mensajeDeError(), accionesFila() (+14 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Front · servicio y repositorio de sesión"
Cohesion: 0.06
Nodes (14): CredencialesAcceso, Desafio, DesafioDemo, SesionHttpRepository, SesionRepository, NOMBRE_ROL, SesionService, tieneModulos() (+6 more)

### Community 8 - "Login · dominio y correo"
Cohesion: 0.09
Nodes (16): ErrorDominio, redactar_codigo(), redactar_invitacion(), CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, CorreoNoEnviado, CredencialesInvalidas (+8 more)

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
Cohesion: 0.07
Nodes (26): crearControladorUsuarios(), abrir(), dibujarPermisos(), guardar(), guardarEnSigd(), importar(), init(), recargar() (+18 more)

### Community 13 - "Backend · repositorio genérico y periodos"
Cohesion: 0.10
Nodes (10): ConflictoVersion, NoEncontrado, ReglaNegocio, SinPermiso, Periodo, Meta, RepositorioPeriodos, RepositorioPeriodosMemoria (+2 more)

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Docentes · modelos y repositorios (Chen V2)"
Cohesion: 0.04
Nodes (24): EstadoRegistro, ModeloBase, Meta, CategoriaDocente, Meta, Docente, Meta, _orden_categorias() (+16 more)

### Community 16 - "Identidad · usuarios, repositorio y servicio"
Cohesion: 0.05
Nodes (15): Ficha, id_de(), revisar(), _vigente_o_actual(), _error_de_duplicado(), RepositorioUsuarios, RepositorioUsuariosMemoria, Vigente (+7 more)

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "run"
Cohesion: 0.17
Nodes (12): defaults, run, defaults, runs-on, jobs, frontend, modulo-administracion, defaults (+4 more)

### Community 19 - "Front · arranque e interceptor HTTP"
Cohesion: 0.12
Nodes (13): API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, CODIGO_DEMO, DEMO, PASSWORD_DEMO (+5 more)

### Community 20 - "build-adrs.py"
Cohesion: 0.11
Nodes (3): cover(), center(), P()

### Community 22 - "Front · rutas, guards y módulo activo"
Cohesion: 0.08
Nodes (17): App, appConfig, routes, ModuloActivoService, ElementoNav, ModuloId, ModuloSigd, MODULOS (+9 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "app.js"
Cohesion: 0.15
Nodes (16): FUENTE_CUENTAS, esc(), esFechaValida(), fechaDMA(), fechaLegible(), fmt(), stateTag(), nxFormulario() (+8 more)

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.11
Nodes (13): estadoDeVentana(), crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos() (+5 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.13
Nodes (13): Alcance, EstadoCaptura, EstadoDocumento, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo, TipoDocumento (+5 more)

### Community 28 - "nxApp"
Cohesion: 0.11
Nodes (18): nxApp(), fillPeriods(), input(), irConFiltro(), navigate(), render(), renderAudit(), renderCatalogs() (+10 more)

### Community 29 - "ServicioAcceso"
Cohesion: 0.12
Nodes (5): DesafioEmitido, DesafioVerificacion, Meta, RepositorioDesafios, ServicioAcceso

### Community 30 - "Admin · reglas de Usuarios y Catálogos"
Cohesion: 0.09
Nodes (23): hoyLocal(), includes(), crearModeloCatalogos(), coincide(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion() (+15 more)

### Community 31 - "Admin · adaptador HTTP de cuentas"
Cohesion: 0.15
Nodes (19): CODIGO_DE, crearCuentasHttp(), darDeAlta(), detalle(), editar(), enviar(), fallo(), leer() (+11 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.15
Nodes (8): PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio(), acceso_a_modulo(), has_permission(), ServicioSesion

### Community 33 - "Login · desafíos en memoria (pruebas)"
Cohesion: 0.11
Nodes (5): RepositorioDesafiosDjango, RepositorioDesafiosMemoria, Codigos, Reloj, ServicioAccesoDjangoTest

### Community 34 - "RepositorioUsuariosDjango"
Cohesion: 0.07
Nodes (11): Usuario, Meta, RepositorioUsuariosDjango, _cuenta(), _cuenta(), ActualizarTest, BusquedasTest, CrearConRolTest (+3 more)

### Community 35 - ".detalle"
Cohesion: 0.08
Nodes (8): Asignacion, _con_fines(), Detalle, _estado(), FichaListada, _historial_de_estados(), Movimiento, HistorialTest

### Community 36 - "Informe · editor y sección investigación"
Cohesion: 0.08
Nodes (22): CampoCatalogo, GrupoActividades, ArticuloAgregado, CapturaB, Casilla, ProyectoAgregado, SeccionInvestigacion, SeccionRegistros (+14 more)

### Community 37 - "Informe · reglas y sección docencia"
Cohesion: 0.10
Nodes (31): CampoCurso, SeccionDocencia, bloquesDocencia(), cursoNuevo(), alternarSinodal(), avance(), cursoConProblema(), editable() (+23 more)

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "django_db"
Cohesion: 0.06
Nodes (16): Migration, uuid7(), Migration, Migration, Migration, Migration, Migration, Migration (+8 more)

### Community 40 - "Identidad · roles, asignaciones y errores"
Cohesion: 0.08
Nodes (4): AsignacionRol, Meta, Rol, Meta

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.11
Nodes (17): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearModeloSolicitudes(), ejecutarGestion() (+9 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "Admin · almacenamiento local y migraciones"
Cohesion: 0.17
Nodes (14): NXD, enrichDemoSeed(), makeSeed(), idOf(), CLAVE_BD, crearAlmacenLocal(), cargar(), crearRepositorio() (+6 more)

### Community 44 - "Reportes · motor de Vicerrectoría (front)"
Cohesion: 0.08
Nodes (67): crearMotorVicerrectoria(), abrirDrawer(), accion(), active(), agrupar(), allowed(), aplicarAvanzadas(), aplicarColumnas() (+59 more)

### Community 45 - "Informe · repositorio en memoria"
Cohesion: 0.16
Nodes (6): Perfil, copia(), InformeMemoriaRepository, Rechazo, recientes(), regla()

### Community 46 - "Login · pantallas de acceso (front)"
Cohesion: 0.06
Nodes (23): ErrorAcceso, COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), AccesoPage, ActivarPage, CampoCodigo (+15 more)

### Community 47 - "Identidad · datos demo"
Cohesion: 0.11
Nodes (4): Adscripcion, Meta, RepositorioDocentes, SembrarDemoFichaTest

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.16
Nodes (11): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+3 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.20
Nodes (3): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest

### Community 51 - "Informe · contrato del repositorio"
Cohesion: 0.14
Nodes (12): AlmacenInforme, fallo(), TIPO_EVIDENCIA_PDF, InformeRepository, CatalogoInforme, CapturaSeccion, Docencia, Evidencia (+4 more)

### Community 53 - "Informe · modelos y revisión del jefe"
Cohesion: 0.12
Nodes (16): IndiceSecciones, ObservacionesLaterales, ICONO_ESTADO, SECCIONES, TEXTO_ESTADO_SECCION, TEXTO_SIN_ACTIVIDAD, Contenido, CLAVES_SECCION (+8 more)

### Community 54 - "sigd.js"
Cohesion: 0.23
Nodes (10): isActive(), MOD, nav(), navItems(), NAVS, open(), out(), render() (+2 more)

### Community 64 - "EventoAuditoria"
Cohesion: 0.10
Nodes (10): EventoAuditoria, Meta, RepositorioBitacora, RepositorioBitacoraDjango, RepositorioBitacoraMemoria, BitacoraDjangoTest, BitacoraMemoriaTest, _Casos (+2 more)

### Community 65 - "Reportes · simulación y modelo del tablero (front)"
Cohesion: 0.06
Nodes (37): ACTIVIDADES, datosDesdePadron(), estadoPara(), generador(), periodosParaComparar(), SEMESTRES, simularDocente(), ana (+29 more)

### Community 105 - "steps"
Cohesion: 0.33
Nodes (9): steps, steps, steps, name, run, uses, with, node-version (+1 more)

### Community 108 - "Backend · repositorio genérico"
Cohesion: 0.13
Nodes (3): atomico(), Repositorio, RepositorioMemoria

### Community 109 - "Reportes · padrón: servicio y repositorios"
Cohesion: 0.12
Nodes (10): CarreraCampus, Meta, CampusOferta, DocentePadron, RepositorioPadron, RepositorioPadronDjango, crear_servicio_reportes(), Padron (+2 more)

### Community 156 - "Informe · bloques y fechas"
Cohesion: 0.16
Nodes (22): ContenidoSeccionVista, Bloque, bloques(), bloquesInvestigacion(), celda(), ContenidoSeccion, contenidoSeccion(), evidenciaDe() (+14 more)

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 165 - "Identidad · pruebas de la API de alta de usuarios"
Cohesion: 0.07
Nodes (5): _alta(), AltaUsuarioApiTest, EditarUsuarioApiTest, FichaApiTest, ListaUsuariosApiTest

### Community 166 - "postgres"
Cohesion: 0.25
Nodes (8): POSTGRES_DB, POSTGRES_PASSWORD, POSTGRES_USER, env, image, options, ports, postgres

### Community 167 - "Informe · datos de ejemplo"
Cohesion: 0.09
Nodes (26): informe(), informe(), borrador(), armarInforme(), Curso, Datos, datosIniciales(), DOCENTES_DEMO (+18 more)

### Community 168 - "backend"
Cohesion: 0.33
Nodes (6): env, runs-on, services, DJANGO_SETTINGS_MODULE, POSTGRES_HOST, backend

### Community 169 - "host.js"
Cohesion: 0.11
Nodes (3): NxApi, NX, vistaAdmin

### Community 172 - "crear_servicio_acceso"
Cohesion: 0.17
Nodes (7): DatosInvalidos, _desafio(), RecuperacionView, ReenviarCodigoView, RestablecerView, _validar(), crear_servicio_acceso()

### Community 173 - "Informe · catálogos en memoria"
Cohesion: 0.11
Nodes (20): ACTIVIDADES, C, campo(), CATALOGO_MEMORIA, COMISION, COMITE, DESC, EJE (+12 more)

### Community 175 - "cuenta"
Cohesion: 0.13
Nodes (6): cuenta(), detalle(), UsuarioSerializer, UsuarioDetalleView, UsuariosView, crear_servicio_usuarios()

### Community 176 - "identidad/api/urls.py"
Cohesion: 0.16
Nodes (4): AccesoView, OpcionesUsuariosView, _servicio_sesion(), SesionView

### Community 179 - "Identidad · vistas de la API"
Cohesion: 0.25
Nodes (3): ActivarView, DemasiadasSolicitudes, VistaAccesoPublica

### Community 181 - "Front · repositorio de sesión"
Cohesion: 0.22
Nodes (3): enmascararCorreo(), fallo(), SesionMemoriaRepository

### Community 182 - "Estructura · campus y carreras"
Cohesion: 0.11
Nodes (3): Opciones, RepositorioEstructura, OpcionesUsuario

### Community 183 - "Admin · pruebas de Usuarios en el SIGD"
Cohesion: 0.14
Nodes (11): avisos(), ELENA, entrarAUsuarios(), HISTORIAL_LUIS, IXT, limpio(), LISTA, OPCIONES (+3 more)

### Community 184 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.32
Nodes (12): crearVistaDialogosSolicitudes(), openRequest(), openRequestDetail(), v39AvailableTypes(), v39BindTarget(), v39ShowCurrent(), v39TargetFields(), v39UpdateField() (+4 more)

### Community 197 - "mi-informe.page.spec.ts"
Cohesion: 0.40
Nodes (3): montar(), texto(), textos()

### Community 198 - "revision.page.spec.ts"
Cohesion: 0.40
Nodes (3): montar(), texto(), textos()

### Community 199 - "capturas.spec.mjs"
Cohesion: 0.33
Nodes (3): entrar(), PANTALLAS, VISTAS

### Community 202 - "Reportes · API del padrón y permiso de módulo"
Cohesion: 0.17
Nodes (3): manejador_errores(), padron(), PadronView

### Community 205 - "encabezado.spec.mjs"
Cohesion: 0.50
Nodes (3): ANCHOS, entrar(), VISTAS

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1097 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **129 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NxApi` connect `host.js` to `Front · servicio y repositorio de sesión`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 37 inferred relationships involving `Usuario` (e.g. with `BitacoraDjangoTest` and `BitacoraMemoriaTest`) actually correct?**
  _`Usuario` has 37 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `Identidad · serializers de la API` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `NX` connect `host.js` to `nxApp`, `sigd.js`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `crearMotorVicerrectoria()` (e.g. with `mount()` and `navGo()`) actually correct?**
  _`crearMotorVicerrectoria()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `bitacora/index.js` be split into smaller, more focused modules?**
  _Cohesion score 0.14210526315789473 - nodes in this community are weakly interconnected._