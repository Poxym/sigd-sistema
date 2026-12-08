# Graph Report - sigd-sistema  (2026-12-07)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2906 nodes · 6397 edges · 207 communities (76 shown, 131 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 528 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1bea64e0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Admin · ayudantes de pruebas
- Identidad · serializers de la API
- bitacora/index.js
- Config Angular (angular.json)
- Docker Compose (con Mailpit)
- mi-informe.page.ts
- Dependencias del frontend
- Front · servicio de sesión
- enmascarar_correo
- Front · repositorios y Administración
- Apps Django por contexto
- Generador de diagramas del modelo
- Admin · Usuarios
- Backend · repositorio genérico y periodos
- Admin · Catálogos
- Docentes · modelos y repositorios (Chen V2)
- RepositorioUsuarios
- Login · pruebas de la API (acceso, código y activación)
- run
- @angular/core
- build-adrs.py
- bloques.ts
- Front · rutas, guards y módulo activo
- Admin · paquete y build
- crearAlmacenLocal
- crearModeloPeriodos
- Backend · enums y exportación
- Login · pruebas de acceso
- nxApp
- ServicioAcceso
- Admin · reglas de Usuarios y Catálogos
- Admin · adaptador HTTP de cuentas
- Backend · manejador de errores y API de periodos
- Login · desafíos en memoria (pruebas)
- Identidad · repositorio de usuarios y sus pruebas
- .detalle
- seccion-investigacion.ts
- reglas.ts
- Herramientas · PDF (pdf.cjs)
- django_db
- Identidad · roles, asignaciones y errores
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- utilidades.js
- Reportes · motor de Vicerrectoría (front)
- Informe · repositorio en memoria
- Login · pantallas de acceso (front)
- Login · reglas del código (dominio_acceso)
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- Informe · contrato del repositorio
- Backend · endpoint de salud
- RevisionPage
- sigd.js
- Bitácora · repositorio y eventos
- Reportes · simulación y modelo del tablero (front)
- Identidad · pruebas de movimientos y estados
- AltaCompletaTest
- AltaUsuarioTest
- steps
- Backend · repositorio genérico
- Reportes · padrón: servicio y repositorios
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- Usuario
- Informe · panel del docente
- Herramientas · diagrama E-R (generate-er.cjs)
- Identidad · reglas de alta y edición de usuarios
- Identidad · pruebas de la API de alta de usuarios
- postgres
- estado-desafio.ts
- backend
- Admin · montaje en el SIGD (host.js)
- Login · pruebas de activación
- SesionTest
- Identidad · vistas de la API
- Informe · catálogos en memoria
- Informe · pantalla Mi informe
- Identidad · armado del servicio de usuarios
- SesionView
- PanelDeJefatura
- Identidad · pruebas de los roles iniciales
- ListaConsultasFijasTest
- Informe · repositorio http (para cuando exista la API)
- Front · repositorio de sesión
- Estructura · campus y carreras
- Admin · pruebas de Usuarios en el SIGD
- RepositorioDesafiosMemoria
- Admin · diálogos de Usuarios
- GestorUsuarios
- ConVigencia
- Admin · pruebas del repositorio
- montar
- base.py
- ComposicionValidator
- VistaPreviaPage
- accesibilidad.spec.mjs
- montar
- app.config.ts
- marca.ts
- capturas.spec.mjs
- tipografia.spec.mjs
- Reportes · API del padrón y permiso de módulo
- flujos.spec.mjs
- modulo-administracion.ts
- encabezado.spec.mjs
- datos-guardados.spec.mjs
- 0003_datos_iniciales.py

## God Nodes (most connected - your core abstractions)
1. `Usuario` - 80 edges
2. `@angular/core` - 72 edges
3. `crearMotorVicerrectoria()` - 70 edges
4. `nxApp()` - 51 edges
5. `SesionService` - 48 edges
6. `Rol` - 46 edges
7. `InformeMemoriaRepository` - 43 edges
8. `Informe` - 40 edges
9. `@angular/router` - 40 edges
10. `RepositorioUsuariosDjango` - 39 edges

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

## Communities (207 total, 131 thin omitted)

### Community 0 - "Admin · ayudantes de pruebas"
Cohesion: 0.23
Nodes (11): CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), NOCHE, diferencias(), estados() (+3 more)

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

### Community 5 - "mi-informe.page.ts"
Cohesion: 0.14
Nodes (20): EstadoPill, IndiceSecciones, ObservacionesLaterales, aNumero(), etiquetaSeccion(), ICONO_ESTADO, seccionInicial(), textoFinanciamiento() (+12 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 9 - "Front · repositorios y Administración"
Cohesion: 0.18
Nodes (6): PeriodosHttpRepository, PeriodosMemoriaRepository, PeriodosRepository, NuevoPeriodo, Periodo, PeriodosPage

### Community 10 - "Apps Django por contexto"
Cohesion: 0.05
Nodes (12): AdministracionConfig, BitacoraConfig, CatalogoConfig, CoreConfig, DocentesConfig, DocumentosConfig, EstructuraConfig, IdentidadConfig (+4 more)

### Community 11 - "Generador de diagramas del modelo"
Cohesion: 0.16
Nodes (17): badge(), byName, dot(), edge(), esc(), fs, G, GROUPS (+9 more)

### Community 12 - "Admin · Usuarios"
Cohesion: 0.09
Nodes (18): crearControladorUsuarios(), abrir(), alMostrar(), dibujarPermisos(), guardar(), guardarEnSigd(), importar(), init() (+10 more)

### Community 13 - "Backend · repositorio genérico y periodos"
Cohesion: 0.10
Nodes (7): NoEncontrado, Periodo, Meta, RepositorioPeriodos, RepositorioPeriodosMemoria, ServicioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Docentes · modelos y repositorios (Chen V2)"
Cohesion: 0.04
Nodes (27): EstadoRegistro, ModeloBase, Meta, Adscripcion, Meta, CategoriaDocente, Meta, Docente (+19 more)

### Community 16 - "RepositorioUsuarios"
Cohesion: 0.09
Nodes (4): Asignacion, RepositorioUsuarios, Vigente, PerfilSesion

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "run"
Cohesion: 0.17
Nodes (12): defaults, run, defaults, runs-on, jobs, frontend, modulo-administracion, defaults (+4 more)

### Community 19 - "@angular/core"
Cohesion: 0.07
Nodes (33): API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, CODIGO_DEMO, DEMO, PASSWORD_DEMO (+25 more)

### Community 20 - "build-adrs.py"
Cohesion: 0.11
Nodes (3): cover(), center(), P()

### Community 21 - "bloques.ts"
Cohesion: 0.17
Nodes (21): ContenidoSeccionVista, Bloque, bloques(), bloquesInvestigacion(), celda(), ContenidoSeccion, contenidoSeccion(), evidenciaDe() (+13 more)

### Community 22 - "Front · rutas, guards y módulo activo"
Cohesion: 0.08
Nodes (14): ModuloActivoService, ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, invitadoGuard(), moduloGuard() (+6 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "crearAlmacenLocal"
Cohesion: 0.31
Nodes (6): NXD, enrichDemoSeed(), makeSeed(), CLAVE_BD, crearAlmacenLocal(), cargar()

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.11
Nodes (13): estadoDeVentana(), crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos() (+5 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.13
Nodes (13): Alcance, EstadoCaptura, EstadoDocumento, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo, TipoDocumento (+5 more)

### Community 28 - "nxApp"
Cohesion: 0.08
Nodes (27): FUENTE_CUENTAS, esc(), fmt(), nxApp(), fillPeriods(), input(), irConFiltro(), navigate() (+19 more)

### Community 29 - "ServicioAcceso"
Cohesion: 0.11
Nodes (6): DesafioEmitido, DesafioVerificacion, Meta, RepositorioDesafios, hash_codigo(), ServicioAcceso

### Community 30 - "Admin · reglas de Usuarios y Catálogos"
Cohesion: 0.09
Nodes (24): hoyLocal(), includes(), crearModeloCatalogos(), coincide(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion() (+16 more)

### Community 31 - "Admin · adaptador HTTP de cuentas"
Cohesion: 0.15
Nodes (19): CODIGO_DE, crearCuentasHttp(), darDeAlta(), detalle(), editar(), enviar(), fallo(), leer() (+11 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.20
Nodes (6): manejador_errores(), PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "Login · desafíos en memoria (pruebas)"
Cohesion: 0.14
Nodes (3): Codigos, Reloj, ServicioAccesoDjangoTest

### Community 34 - "Identidad · repositorio de usuarios y sus pruebas"
Cohesion: 0.06
Nodes (10): RepositorioDjango, RepositorioPeriodosDjango, RepositorioDesafiosDjango, RepositorioUsuariosDjango, ActualizarTest, BusquedasTest, CrearConRolTest, CuentaActivaConRolTest (+2 more)

### Community 35 - ".detalle"
Cohesion: 0.07
Nodes (9): RepositorioEstructura, Ficha, _con_fines(), Detalle, _estado(), FichaListada, _historial_de_estados(), Movimiento (+1 more)

### Community 36 - "seccion-investigacion.ts"
Cohesion: 0.07
Nodes (16): GrupoActividades, Pestanas, ArticuloAgregado, CapturaB, Casilla, ProyectoAgregado, SeccionInvestigacion, SeccionRegistros (+8 more)

### Community 37 - "reglas.ts"
Cohesion: 0.10
Nodes (29): CampoCurso, SeccionDocencia, bloquesDocencia(), cursoNuevo(), alternarSinodal(), cursoConProblema(), editable(), errorArticulo() (+21 more)

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "django_db"
Cohesion: 0.05
Nodes (18): Migration, nuevo_id(), uuid7(), atomico(), RepositorioMemoria, Migration, Migration, Migration (+10 more)

### Community 40 - "Identidad · roles, asignaciones y errores"
Cohesion: 0.09
Nodes (6): ReglaNegocio, PeriodosApiTest, AsignacionRol, Meta, Rol, Meta

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.11
Nodes (22): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearVistaSolicitudes(), pintarDetalle() (+14 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "utilidades.js"
Cohesion: 0.15
Nodes (19): esFechaValida(), fechaLegible(), idOf(), ADR-0006, crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006 (+11 more)

### Community 44 - "Reportes · motor de Vicerrectoría (front)"
Cohesion: 0.08
Nodes (67): crearMotorVicerrectoria(), abrirDrawer(), accion(), active(), agrupar(), allowed(), aplicarAvanzadas(), aplicarColumnas() (+59 more)

### Community 45 - "Informe · repositorio en memoria"
Cohesion: 0.16
Nodes (6): copia(), fallo(), InformeMemoriaRepository, Rechazo, recientes(), regla()

### Community 46 - "Login · pantallas de acceso (front)"
Cohesion: 0.06
Nodes (18): ErrorAcceso, COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), AccesoPage, ActivarPage, CampoCodigo (+10 more)

### Community 47 - "Login · reglas del código (dominio_acceso)"
Cohesion: 0.14
Nodes (13): ConflictoVersion, ErrorDominio, SinPermiso, redactar_codigo(), CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, CorreoNoEnviado (+5 more)

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.16
Nodes (11): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+3 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.15
Nodes (4): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest, SembrarDemoFichaTest

### Community 51 - "Informe · contrato del repositorio"
Cohesion: 0.07
Nodes (40): informe(), informe(), borrador(), AlmacenInforme, armarInforme(), Contenido, Curso, Datos (+32 more)

### Community 54 - "sigd.js"
Cohesion: 0.23
Nodes (10): isActive(), MOD, nav(), navItems(), NAVS, open(), out(), render() (+2 more)

### Community 64 - "Bitácora · repositorio y eventos"
Cohesion: 0.07
Nodes (10): EventoAuditoria, Meta, RepositorioBitacora, RepositorioBitacoraDjango, RepositorioBitacoraMemoria, BitacoraDjangoTest, BitacoraMemoriaTest, _Casos (+2 more)

### Community 65 - "Reportes · simulación y modelo del tablero (front)"
Cohesion: 0.06
Nodes (35): ACTIVIDADES, datosDesdePadron(), estadoPara(), generador(), periodosParaComparar(), SEMESTRES, simularDocente(), ana (+27 more)

### Community 105 - "steps"
Cohesion: 0.33
Nodes (9): steps, steps, steps, name, run, uses, with, node-version (+1 more)

### Community 109 - "Reportes · padrón: servicio y repositorios"
Cohesion: 0.06
Nodes (11): CampusOferta, DocentePadron, RepositorioPadron, RepositorioPadronDjango, RepositorioPadronMemoria, crear_servicio_reportes(), Padron, ServicioReportes (+3 more)

### Community 156 - "Usuario"
Cohesion: 0.06
Nodes (13): redactar_invitacion(), Command, Usuario, Meta, _error_de_duplicado(), RepositorioUsuariosMemoria, ServicioUsuarios, ficha_de_prueba() (+5 more)

### Community 162 - "Informe · panel del docente"
Cohesion: 0.14
Nodes (9): PanelDelDocente, leerErrorInforme(), mensajeDeError(), accionesFila(), AccionFila, alertasDocente(), informeActivo(), PanelDocente (+1 more)

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 164 - "Identidad · reglas de alta y edición de usuarios"
Cohesion: 0.08
Nodes (10): id_de(), revisar(), _vigente_o_actual(), Edicion, _nombre(), _normalizar(), _revisar_correo(), pedido() (+2 more)

### Community 165 - "Identidad · pruebas de la API de alta de usuarios"
Cohesion: 0.07
Nodes (5): _alta(), AltaUsuarioApiTest, EditarUsuarioApiTest, FichaApiTest, ListaUsuariosApiTest

### Community 166 - "postgres"
Cohesion: 0.25
Nodes (8): POSTGRES_DB, POSTGRES_PASSWORD, POSTGRES_USER, env, image, options, ports, postgres

### Community 167 - "estado-desafio.ts"
Cohesion: 0.29
Nodes (5): EstadoDesafio, minutosEnPalabras(), mmss(), relojPorSegundo(), segundosHasta()

### Community 168 - "backend"
Cohesion: 0.33
Nodes (6): env, runs-on, services, DJANGO_SETTINGS_MODULE, POSTGRES_HOST, backend

### Community 169 - "Admin · montaje en el SIGD (host.js)"
Cohesion: 0.11
Nodes (3): NxApi, NX, vistaAdmin

### Community 172 - "Identidad · vistas de la API"
Cohesion: 0.09
Nodes (13): AccesoView, ActivacionView, ActivarView, DatosInvalidos, DemasiadasSolicitudes, _desafio(), RecuperacionView, ReenviarCodigoView (+5 more)

### Community 173 - "Informe · catálogos en memoria"
Cohesion: 0.09
Nodes (23): CampoCatalogo, ACTIVIDADES, C, campo(), CATALOGO_MEMORIA, COMISION, COMITE, DESC (+15 more)

### Community 175 - "Identidad · armado del servicio de usuarios"
Cohesion: 0.11
Nodes (7): cuenta(), detalle(), opciones(), _ref(), UsuarioSerializer, UsuariosView, crear_servicio_usuarios()

### Community 176 - "SesionView"
Cohesion: 0.24
Nodes (3): OpcionesUsuariosView, SesionView, UsuarioDetalleView

### Community 177 - "PanelDeJefatura"
Cohesion: 0.29
Nodes (3): PanelDeJefatura, ResumenRevision, RevisionListaPage

### Community 181 - "Front · repositorio de sesión"
Cohesion: 0.08
Nodes (9): CredencialesAcceso, Desafio, Perfil, DesafioDemo, enmascararCorreo(), fallo(), SesionHttpRepository, SesionMemoriaRepository (+1 more)

### Community 182 - "Estructura · campus y carreras"
Cohesion: 0.11
Nodes (3): Opciones, RepositorioEstructuraMemoria, OpcionesUsuario

### Community 183 - "Admin · pruebas de Usuarios en el SIGD"
Cohesion: 0.14
Nodes (11): avisos(), ELENA, entrarAUsuarios(), HISTORIAL_LUIS, IXT, limpio(), LISTA, OPCIONES (+3 more)

### Community 185 - "Admin · diálogos de Usuarios"
Cohesion: 0.18
Nodes (12): fechaDMA(), stateTag(), pintar(), crearVistaDialogosUsuarios(), abrirAlta(), abrirUsuario(), historiales(), selectInstitutionalArea() (+4 more)

### Community 197 - "app.config.ts"
Cohesion: 0.25
Nodes (5): App, appConfig, routes, proveerRepositorio(), environment

### Community 199 - "capturas.spec.mjs"
Cohesion: 0.33
Nodes (3): entrar(), PANTALLAS, VISTAS

### Community 202 - "Reportes · API del padrón y permiso de módulo"
Cohesion: 0.14
Nodes (5): acceso_a_modulo(), has_permission(), ServicioSesion, padron(), PadronView

### Community 205 - "encabezado.spec.mjs"
Cohesion: 0.50
Nodes (3): ANCHOS, entrar(), VISTAS

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1103 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **131 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NxApi` connect `Admin · montaje en el SIGD (host.js)` to `@angular/core`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `Usuario` (e.g. with `PeriodosApiTest` and `reiniciar_cuenta_demo_si_toca()`) actually correct?**
  _`Usuario` has 16 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `Identidad · serializers de la API` be split into smaller, more focused modules?**
  _Cohesion score 0.12987012987012986 - nodes in this community are weakly interconnected._
- **Why does `NX` connect `Admin · montaje en el SIGD (host.js)` to `nxApp`, `sigd.js`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `crearMotorVicerrectoria()` (e.g. with `mount()` and `navGo()`) actually correct?**
  _`crearMotorVicerrectoria()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `bitacora/index.js` be split into smaller, more focused modules?**
  _Cohesion score 0.14210526315789473 - nodes in this community are weakly interconnected._