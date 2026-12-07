# Graph Report - sigd-informe-integracion  (2026-12-07)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2689 nodes · 5954 edges · 211 communities (73 shown, 138 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 617 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9291496f`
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
- CategoriaDocente
- Usuario
- Login · pruebas de la API (acceso, código y activación)
- ci.yml
- Front · sesión e interceptor HTTP
- build-adrs.py
- .opciones
- Front · rutas, guards y módulo activo
- Admin · paquete y build
- app.js
- crearModeloPeriodos
- Backend · enums y exportación
- ServicioAccesoTest
- Informe · textos y panel de jefatura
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
- django_db
- Identidad · roles, asignaciones y errores
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- migraciones.js
- ServicioActivacionTest
- sesion.service.ts
- Informe · repositorios (memoria y http)
- identidad/repositorios.py
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- crearVistaDialogosSolicitudes
- Backend · endpoint de salud
- RepositorioDocentesDjango
- sigd.js
- EventoAuditoria
- Informe · modelos y editor
- usuarios-sigd.spec.mjs
- AltaCompletaTest
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- Informe · reglas y bloques
- Herramientas · diagrama E-R (generate-er.cjs)
- AltaUsuarioTest
- Identidad · pruebas de la API de alta de usuarios
- ComposicionValidator
- Docente
- Informe · contrato del repositorio
- host.js
- permisos.py
- Informe · datos de ejemplo
- crear_servicio_acceso
- modulo-administracion.ts
- Informe · panel del docente
- crear_servicio_usuarios
- SesionView
- Informe · pantalla Mi informe
- Identidad · pruebas de los roles iniciales
- Informe · sección investigación y registros
- RepositorioUsuariosMemoria
- Informe · catálogos en memoria
- repositorio.spec.mjs
- RepositorioMemoria
- accesibilidad.spec.mjs
- GestorUsuarios
- ConVigencia
- Informe · sección docencia
- ListaConsultasFijasTest
- capturas.spec.mjs
- tipografia.spec.mjs
- crearControladorUsuarios
- PeriodosPage
- flujos.spec.mjs
- 0003_datos_iniciales.py
- encabezado.spec.mjs
- base.py
- steps
- RevisionPage
- postgres
- diferencias
- diferencias
- VistaPreviaPage
- backend
- main.ts
- UsuarioSerializer
- montar
- montar
- marca.ts

## God Nodes (most connected - your core abstractions)
1. `Usuario` - 98 edges
2. `@angular/core` - 68 edges
3. `Rol` - 57 edges
4. `nxApp()` - 51 edges
5. `SesionService` - 46 edges
6. `InformeMemoriaRepository` - 43 edges
7. `RepositorioUsuariosMemoria` - 43 edges
8. `ServicioAcceso` - 42 edges
9. `ServicioUsuarios` - 41 edges
10. `Informe` - 40 edges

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

## Communities (211 total, 138 thin omitted)

### Community 0 - "ayudantes.mjs"
Cohesion: 0.24
Nodes (10): CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), ADR-0006, NOCHE, CAMPOS (+2 more)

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
Cohesion: 0.06
Nodes (18): ErrorAcceso, COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), AccesoPage, ActivarPage, CampoCodigo (+10 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Login · repositorio de sesión (http y demo)"
Cohesion: 0.09
Nodes (8): CredencialesAcceso, Desafio, Perfil, DesafioDemo, enmascararCorreo(), fallo(), SesionHttpRepository, SesionMemoriaRepository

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
Cohesion: 0.08
Nodes (15): ADR-0006, nxUsuarios(), crearVistaUsuarios(), crearVistaDialogosUsuarios(), abrirAlta(), abrirUsuario(), historiales(), selectInstitutionalArea() (+7 more)

### Community 13 - "Backend · repositorio genérico y periodos"
Cohesion: 0.10
Nodes (6): Periodo, Meta, RepositorioPeriodos, RepositorioPeriodosMemoria, ServicioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "CategoriaDocente"
Cohesion: 0.05
Nodes (21): ModeloBase, Meta, CategoriaDocente, Meta, _Casos, RepositoriosDjangoTest, RepositoriosMemoriaTest, Campus (+13 more)

### Community 16 - "Usuario"
Cohesion: 0.08
Nodes (6): Usuario, Meta, _error_de_duplicado(), RepositorioUsuarios, Vigente, ActualizarTest

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "ci.yml"
Cohesion: 0.17
Nodes (12): defaults, run, defaults, runs-on, jobs, frontend, modulo-administracion, defaults (+4 more)

### Community 19 - "Front · sesión e interceptor HTTP"
Cohesion: 0.09
Nodes (24): API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, CODIGO_DEMO, DEMO, PASSWORD_DEMO (+16 more)

### Community 20 - "build-adrs.py"
Cohesion: 0.11
Nodes (3): cover(), center(), P()

### Community 22 - "Front · rutas, guards y módulo activo"
Cohesion: 0.08
Nodes (16): routes, ModuloActivoService, ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, invitadoGuard() (+8 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "app.js"
Cohesion: 0.08
Nodes (32): FUENTE_CUENTAS, esc(), esFechaValida(), fechaDMA(), fechaLegible(), fmt(), stateTag(), nxApp() (+24 more)

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.11
Nodes (12): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006 (+4 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.25
Nodes (6): FormatoExportacion, Archivo, DatosExportacion, Exportable, Exportador, ServicioExportacion

### Community 28 - "Informe · textos y panel de jefatura"
Cohesion: 0.07
Nodes (30): AvisoFlotante, ContenidoSeccionVista, EstadoPill, IndiceSecciones, ObservacionesLaterales, PanelDeJefatura, AvisosService, etiquetaSeccion() (+22 more)

### Community 29 - "ServicioAcceso"
Cohesion: 0.11
Nodes (6): DesafioEmitido, DesafioVerificacion, Meta, RepositorioDesafios, hash_codigo(), ServicioAcceso

### Community 30 - "Admin · reglas de Usuarios y Catálogos"
Cohesion: 0.08
Nodes (25): hoyLocal(), includes(), crearModeloCatalogos(), coincide(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion() (+17 more)

### Community 31 - "Admin · adaptador HTTP de cuentas"
Cohesion: 0.16
Nodes (18): CODIGO_DE, crearCuentasHttp(), darDeAlta(), detalle(), editar(), enviar(), fallo(), leer() (+10 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.19
Nodes (6): manejador_errores(), PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "Login · desafíos en memoria (pruebas)"
Cohesion: 0.10
Nodes (5): RepositorioDesafiosDjango, RepositorioDesafiosMemoria, Codigos, Reloj, ServicioAccesoDjangoTest

### Community 34 - "RepositorioUsuariosDjango"
Cohesion: 0.07
Nodes (8): RepositorioDjango, RepositorioPeriodosDjango, RepositorioUsuariosDjango, BusquedasTest, CrearConRolTest, CuentaActivaConRolTest, ListarConRolesTest, _usuario()

### Community 35 - "Identidad · lista e historial de usuarios"
Cohesion: 0.08
Nodes (8): Asignacion, _con_fines(), Detalle, _estado(), FichaListada, _historial_de_estados(), Movimiento, HistorialTest

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "django_db"
Cohesion: 0.04
Nodes (23): Migration, Alcance, EstadoCaptura, EstadoDocumento, EstadoSeccion, EstadoUsuario, Modulo, TipoDocumento (+15 more)

### Community 40 - "Identidad · roles, asignaciones y errores"
Cohesion: 0.08
Nodes (6): PeriodosApiTest, AsignacionRol, Meta, Rol, Meta, SesionTest

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.11
Nodes (17): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearModeloSolicitudes(), ejecutarGestion() (+9 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "migraciones.js"
Cohesion: 0.18
Nodes (13): NXD, enrichDemoSeed(), makeSeed(), idOf(), CLAVE_BD, crearAlmacenLocal(), cargar(), crearRepositorio() (+5 more)

### Community 45 - "sesion.service.ts"
Cohesion: 0.29
Nodes (5): EstadoDesafio, minutosEnPalabras(), mmss(), relojPorSegundo(), segundosHasta()

### Community 46 - "Informe · repositorios (memoria y http)"
Cohesion: 0.09
Nodes (8): InformeHttpRepository, copia(), fallo(), InformeMemoriaRepository, Rechazo, recientes(), regla(), ResultadoDeRevision

### Community 47 - "identidad/repositorios.py"
Cohesion: 0.13
Nodes (8): EstadoRegistro, NoEncontrado, ReglaNegocio, Ficha, id_de(), revisar(), _vigente_o_actual(), pedido()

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

### Community 53 - "RepositorioDocentesDjango"
Cohesion: 0.10
Nodes (3): _orden_categorias(), RepositorioDocentesDjango, RepositorioDocentesMemoria

### Community 54 - "sigd.js"
Cohesion: 0.16
Nodes (12): NxApi, NX, isActive(), MOD, nav(), navItems(), NAVS, open() (+4 more)

### Community 64 - "EventoAuditoria"
Cohesion: 0.09
Nodes (11): EventoAuditoria, Meta, RepositorioBitacora, RepositorioBitacoraDjango, RepositorioBitacoraMemoria, BitacoraDjangoTest, BitacoraMemoriaTest, _Casos (+3 more)

### Community 65 - "Informe · modelos y editor"
Cohesion: 0.08
Nodes (31): CampoCatalogo, GrupoActividades, Pestanas, CampoCurso, ArticuloAgregado, CapturaB, Casilla, ProyectoAgregado (+23 more)

### Community 76 - "usuarios-sigd.spec.mjs"
Cohesion: 0.14
Nodes (11): avisos(), ELENA, entrarAUsuarios(), HISTORIAL_LUIS, IXT, limpio(), LISTA, OPCIONES (+3 more)

### Community 162 - "Informe · reglas y bloques"
Cohesion: 0.11
Nodes (42): Bloque, bloques(), bloquesDocencia(), bloquesInvestigacion(), celda(), ContenidoSeccion, contenidoSeccion(), evidenciaDe() (+34 more)

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 164 - "AltaUsuarioTest"
Cohesion: 0.06
Nodes (3): Edicion, EditarUsuarioTest, AltaUsuarioTest

### Community 165 - "Identidad · pruebas de la API de alta de usuarios"
Cohesion: 0.07
Nodes (5): _alta(), AltaUsuarioApiTest, EditarUsuarioApiTest, FichaApiTest, ListaUsuariosApiTest

### Community 167 - "Docente"
Cohesion: 0.08
Nodes (8): Adscripcion, Meta, Docente, Meta, RepositorioDocentes, Command, _dar_ficha(), SembrarDemoFichaTest

### Community 168 - "Informe · contrato del repositorio"
Cohesion: 0.16
Nodes (9): AlmacenInforme, InformeRepository, CatalogoInforme, CapturaSeccion, ClaveSeccion, Docencia, Evidencia, Informe (+1 more)

### Community 170 - "permisos.py"
Cohesion: 0.22
Nodes (4): acceso_a_modulo(), has_permission(), PerfilSesion, ServicioSesion

### Community 171 - "Informe · datos de ejemplo"
Cohesion: 0.09
Nodes (25): informe(), informe(), borrador(), armarInforme(), Contenido, Curso, datosIniciales(), DOCENTES_DEMO (+17 more)

### Community 172 - "crear_servicio_acceso"
Cohesion: 0.11
Nodes (12): AccesoView, ActivacionView, ActivarView, DatosInvalidos, DemasiadasSolicitudes, _desafio(), RecuperacionView, ReenviarCodigoView (+4 more)

### Community 173 - "modulo-administracion.ts"
Cohesion: 0.28
Nodes (4): cargarModulo(), ModuloAdministracion, ADR-0006, Window

### Community 174 - "Informe · panel del docente"
Cohesion: 0.14
Nodes (8): PanelDelDocente, accionesFila(), AccionFila, alertasDocente(), informeActivo(), PanelDocente, ResumenInforme, EncabezadoPagina

### Community 175 - "crear_servicio_usuarios"
Cohesion: 0.12
Nodes (8): cuenta(), detalle(), opciones(), _ref(), OpcionesUsuariosView, UsuarioDetalleView, UsuariosView, crear_servicio_usuarios()

### Community 179 - "Informe · sección investigación y registros"
Cohesion: 0.13
Nodes (4): SeccionInvestigacion, SeccionRegistros, errorArticulo(), RegistroActividad

### Community 180 - "RepositorioUsuariosMemoria"
Cohesion: 0.14
Nodes (6): RepositorioUsuariosMemoria, ficha_de_prueba(), _cuenta(), _cuenta(), _cuenta(), ListaUsuariosTest

### Community 181 - "Informe · catálogos en memoria"
Cohesion: 0.13
Nodes (16): ACTIVIDADES, C, campo(), CATALOGO_MEMORIA, COMISION, COMITE, DESC, EJE (+8 more)

### Community 191 - "capturas.spec.mjs"
Cohesion: 0.33
Nodes (3): entrar(), PANTALLAS, VISTAS

### Community 193 - "crearControladorUsuarios"
Cohesion: 0.27
Nodes (11): crearControladorUsuarios(), abrir(), dibujarPermisos(), guardar(), guardarEnSigd(), importar(), init(), recargar() (+3 more)

### Community 197 - "encabezado.spec.mjs"
Cohesion: 0.50
Nodes (3): ANCHOS, entrar(), VISTAS

### Community 199 - "steps"
Cohesion: 0.33
Nodes (9): steps, steps, steps, name, run, uses, with, node-version (+1 more)

### Community 201 - "postgres"
Cohesion: 0.25
Nodes (8): POSTGRES_DB, POSTGRES_PASSWORD, POSTGRES_USER, env, image, options, ports, postgres

### Community 205 - "backend"
Cohesion: 0.33
Nodes (6): env, runs-on, services, DJANGO_SETTINGS_MODULE, POSTGRES_HOST, backend

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1046 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **138 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NxApi` connect `sigd.js` to `modulo-administracion.ts`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 36 inferred relationships involving `Usuario` (e.g. with `BitacoraDjangoTest` and `BitacoraMemoriaTest`) actually correct?**
  _`Usuario` has 36 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `Identidad · serializers de la API` be split into smaller, more focused modules?**
  _Cohesion score 0.12987012987012986 - nodes in this community are weakly interconnected._
- **Why does `NX` connect `sigd.js` to `app.js`, `host.js`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Are the 25 inferred relationships involving `Rol` (e.g. with `PeriodosApiTest` and `TablasChenTest`) actually correct?**
  _`Rol` has 25 INFERRED edges - model-reasoned connections that need verification._
- **Should `bitacora/index.js` be split into smaller, more focused modules?**
  _Cohesion score 0.14210526315789473 - nodes in this community are weakly interconnected._