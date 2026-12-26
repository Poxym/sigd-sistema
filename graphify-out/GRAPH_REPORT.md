# Graph Report - sigd-sistema  (2026-12-25)

## Corpus Check
- 447 files · ~441,597 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 73 file(s) not represented in the graph (top: .dot 25, (none) 19, .scss 19)

## Summary
- 3096 nodes · 6776 edges · 219 communities (88 shown, 131 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 515 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `94d49eb3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Admin · ayudantes de pruebas
- identidad/api/views.py
- bitacora/index.js
- Config Angular (angular.json)
- Docker Compose (con Mailpit)
- informe.model.ts
- frontend/package.json
- Front · servicio de sesión
- crearDominioPlan
- Front · repositorios y Administración
- Apps Django por contexto
- Generador de diagramas del modelo
- Admin · Usuarios
- Backend · repositorio genérico y periodos
- Admin · Catálogos
- .opciones
- revision.page.ts
- Login · pruebas de la API (acceso, código y activación)
- ci.yml
- Informe · pruebas de la revisión del jefe
- build-adrs.py
- crearVistaDialogosSolicitudes
- @angular/core
- Admin · paquete y build
- crearControladorUsuarios
- crearModeloPeriodos
- Backend · enums y exportación
- ServicioAccesoTest
- nxApp
- identidad/servicios.py
- Admin · reglas de Usuarios y Catálogos
- Admin · adaptador HTTP de cuentas
- crearMotorPlan
- RepositorioDesafiosMemoria
- InformeHttpRepository
- RepositorioUsuariosMemoria
- RegistroActividad
- reglas.ts
- Herramientas · PDF (pdf.cjs)
- ids.py
- test_activacion.py
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- estructura/repositorios.py
- Reportes · motor de Vicerrectoría (front)
- Informe · repositorio en memoria
- Login · pantallas de acceso (front)
- ServicioReportesTest
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- Informe · contrato del repositorio
- PadronApiTest
- Informe
- sigd.js
- Bitácora · repositorio y eventos
- crearControladorCatalogos
- Identidad · pruebas de movimientos y estados
- Identidad · pruebas del alta completa
- Identidad · reglas de alta y edición de usuarios
- avisos.spec.mjs
- Backend · repositorio genérico
- Reportes · padrón: servicio y repositorios
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- Login · correos (código e invitación)
- PanelDelDocente
- Herramientas · diagrama E-R (generate-er.cjs)
- Identidad · rutas de la API
- Identidad · pruebas de la API de alta de usuarios
- steps
- rxjs
- VistaAccesoPublica
- Admin · montaje en el SIGD (host.js)
- Estructura · API de periodos
- SesionTest
- crear_servicio_acceso
- mi-informe.page.ts
- Informe · pantalla Mi informe
- Identidad · cuenta demo
- RevisionPage
- postgres
- Identidad · pruebas de los roles iniciales
- ListaConsultasFijasTest
- core/api/urls.py
- Front · repositorio de sesión
- VistaPreviaPage
- Admin · pruebas de Usuarios en el SIGD
- Identidad · repositorio Django de usuarios
- app.js
- GestorUsuarios
- render
- Admin · pruebas del repositorio
- Identidad · modelo Usuario
- base.py
- modulo-administracion.ts
- RestablecerPage
- accesibilidad.spec.mjs
- renderDlg
- sesion.repository.ts
- backend
- capturas.spec.mjs
- tipografia.spec.mjs
- Plan · montaje en el SIGD
- Reportes · API del padrón y permiso de módulo
- flujos.spec.mjs
- opciones
- encabezado.spec.mjs
- datos-guardados.spec.mjs
- makePdf
- 0003_datos_iniciales.py
- PeriodosPage
- _Casos
- marca.ts
- P
- utilidades.js
- basePlan
- renderConflict
- pdfName
- 0006_correo_sin_mayusculas.py
- Informe · pruebas de Mi informe

## God Nodes (most connected - your core abstractions)
1. `crearMotorPlan()` - 74 edges
2. `@angular/core` - 73 edges
3. `Usuario` - 71 edges
4. `crearMotorVicerrectoria()` - 70 edges
5. `nxApp()` - 52 edges
6. `SesionService` - 49 edges
7. `InformeMemoriaRepository` - 43 edges
8. `@angular/router` - 41 edges
9. `Informe` - 40 edges
10. `RepositorioUsuariosDjango` - 39 edges

## Surprising Connections (you probably didn't know these)
- `nxApp()` --indirect_call--> `esFechaValida()`  [INFERRED]
  modulos/administracion/src/modules/admin/app.js → modulos/administracion/src/core/utilidades.js
- `nxApp()` --indirect_call--> `fechaDMA()`  [INFERRED]
  modulos/administracion/src/modules/admin/app.js → modulos/administracion/src/core/utilidades.js
- `nxApp()` --indirect_call--> `fechaLegible()`  [INFERRED]
  modulos/administracion/src/modules/admin/app.js → modulos/administracion/src/core/utilidades.js
- `nxApp()` --indirect_call--> `fmt()`  [INFERRED]
  modulos/administracion/src/modules/admin/app.js → modulos/administracion/src/core/utilidades.js
- `nxApp()` --indirect_call--> `hoyLocal()`  [INFERRED]
  modulos/administracion/src/modules/admin/app.js → modulos/administracion/src/core/utilidades.js

## Import Cycles
- None detected.

## Communities (219 total, 131 thin omitted)

### Community 0 - "Admin · ayudantes de pruebas"
Cohesion: 0.22
Nodes (12): aceptarDescartar(), CLAVE_BD, conRespuesta, enviarAcceso(), FECHA_FIJA, normalizar(), NOCHE, diferencias() (+4 more)

### Community 1 - "identidad/api/views.py"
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

### Community 5 - "informe.model.ts"
Cohesion: 0.10
Nodes (15): ObservacionesLaterales, CampoCurso, SeccionDocencia, cursoNuevo(), MIN_JUSTIFICACION, TEXTO_SINODAL, Datos, DatosGenerales (+7 more)

### Community 6 - "frontend/package.json"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Front · servicio de sesión"
Cohesion: 0.14
Nodes (5): SesionService, tieneModulos(), RolInforme, rolInformeGuard(), correr()

### Community 8 - "crearDominioPlan"
Cohesion: 0.10
Nodes (23): crearDominioPlan(), A(), be(), C(), de(), E(), F(), ge() (+15 more)

### Community 9 - "Front · repositorios y Administración"
Cohesion: 0.14
Nodes (9): proveerRepositorio(), PeriodosHttpRepository, PeriodosMemoriaRepository, PeriodosRepository, NuevoPeriodo, Periodo, EncabezadoPagina, PaginaPendiente (+1 more)

### Community 10 - "Apps Django por contexto"
Cohesion: 0.05
Nodes (12): AdministracionConfig, BitacoraConfig, CatalogoConfig, CoreConfig, DocentesConfig, DocumentosConfig, EstructuraConfig, IdentidadConfig (+4 more)

### Community 11 - "Generador de diagramas del modelo"
Cohesion: 0.16
Nodes (17): badge(), byName, dot(), edge(), esc(), fs, G, GROUPS (+9 more)

### Community 12 - "Admin · Usuarios"
Cohesion: 0.09
Nodes (14): ADR-0006, nxUsuarios(), crearVistaUsuarios(), crearVistaDialogosUsuarios(), abrirAlta(), abrirUsuario(), historiales(), selectInstitutionalArea() (+6 more)

### Community 13 - "Backend · repositorio genérico y periodos"
Cohesion: 0.12
Nodes (6): Periodo, Meta, RepositorioPeriodos, RepositorioPeriodosMemoria, ServicioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (18): ADR-0006, nxCatalogos(), crearModeloCatalogos(), guardarRegistro(), v40RecordDirectHistory(), ADR-0006, crearVistaCatalogos(), etiquetas() (+10 more)

### Community 16 - "revision.page.ts"
Cohesion: 0.09
Nodes (21): ContenidoSeccionVista, EstadoPill, IndiceSecciones, PanelDeJefatura, AvisosService, leerErrorInforme(), mensajeDeError(), dos() (+13 more)

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "ci.yml"
Cohesion: 0.17
Nodes (12): defaults, run, defaults, runs-on, jobs, frontend, modulo-administracion, defaults (+4 more)

### Community 19 - "Informe · pruebas de la revisión del jefe"
Cohesion: 0.40
Nodes (3): montar(), texto(), textos()

### Community 20 - "build-adrs.py"
Cohesion: 0.11
Nodes (3): cover(), center(), P()

### Community 21 - "crearVistaDialogosSolicitudes"
Cohesion: 0.32
Nodes (12): crearVistaDialogosSolicitudes(), openRequest(), openRequestDetail(), v39AvailableTypes(), v39BindTarget(), v39ShowCurrent(), v39TargetFields(), v39UpdateField() (+4 more)

### Community 22 - "@angular/core"
Cohesion: 0.09
Nodes (15): ModuloActivoService, ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, invitadoGuard(), moduloGuard() (+7 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "crearControladorUsuarios"
Cohesion: 0.26
Nodes (12): crearControladorUsuarios(), abrir(), alMostrar(), dibujarPermisos(), guardar(), guardarEnSigd(), importar(), init() (+4 more)

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.15
Nodes (8): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.13
Nodes (13): Alcance, EstadoCaptura, EstadoDocumento, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo, TipoDocumento (+5 more)

### Community 27 - "ServicioAccesoTest"
Cohesion: 0.06
Nodes (4): ServicioAccesoTest, ComposicionTest, ServicioActivacionTest, ComposicionValidator

### Community 28 - "nxApp"
Cohesion: 0.09
Nodes (25): esc(), nxApp(), fillPeriods(), input(), irConFiltro(), navigate(), render(), renderAudit() (+17 more)

### Community 29 - "identidad/servicios.py"
Cohesion: 0.06
Nodes (20): ConflictoVersion, ErrorDominio, SinPermiso, CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, CorreoNoEnviado, CredencialesInvalidas (+12 more)

### Community 30 - "Admin · reglas de Usuarios y Catálogos"
Cohesion: 0.11
Nodes (18): hoyLocal(), historialRelacion(), revisar(), revisarRelacion(), crearModeloUsuarios(), guardarCuenta(), historialAdscripcion(), historialCarrera() (+10 more)

### Community 31 - "Admin · adaptador HTTP de cuentas"
Cohesion: 0.15
Nodes (19): CODIGO_DE, crearCuentasHttp(), darDeAlta(), detalle(), editar(), enviar(), fallo(), leer() (+11 more)

### Community 32 - "crearMotorPlan"
Cohesion: 0.15
Nodes (23): crearMotorPlan(), capFooter(), chipText(), closeDlg(), closeRowAttempt(), derived(), extra(), fieldHtml() (+15 more)

### Community 33 - "RepositorioDesafiosMemoria"
Cohesion: 0.15
Nodes (3): RepositorioDesafiosMemoria, Codigos, Reloj

### Community 35 - "RepositorioUsuariosMemoria"
Cohesion: 0.05
Nodes (15): Asignacion, _error_de_duplicado(), RepositorioUsuariosMemoria, _con_fines(), Detalle, _estado(), FichaListada, _historial_de_estados() (+7 more)

### Community 36 - "RegistroActividad"
Cohesion: 0.13
Nodes (5): CapturaB, SeccionInvestigacion, SeccionRegistros, Proyecto, RegistroActividad

### Community 37 - "reglas.ts"
Cohesion: 0.10
Nodes (42): Bloque, bloques(), bloquesDocencia(), bloquesInvestigacion(), celda(), ContenidoSeccion, contenidoSeccion(), evidenciaDe() (+34 more)

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "ids.py"
Cohesion: 0.08
Nodes (11): Migration, nuevo_id(), uuid7(), ConVigencia, Meta, Migration, Migration, Migration (+3 more)

### Community 40 - "test_activacion.py"
Cohesion: 0.07
Nodes (8): NoEncontrado, ReglaNegocio, PeriodosApiTest, Proposito, AsignacionRol, Meta, Rol, Meta

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.08
Nodes (24): esFechaValida(), fechaLegible(), includes(), coincide(), crearControladorSolicitudes(), elegir(), render(), ADR-0006 (+16 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "estructura/repositorios.py"
Cohesion: 0.03
Nodes (34): EstadoRegistro, ModeloBase, Meta, atomico(), Migration, Adscripcion, Meta, CategoriaDocente (+26 more)

### Community 44 - "Reportes · motor de Vicerrectoría (front)"
Cohesion: 0.08
Nodes (67): crearMotorVicerrectoria(), abrirDrawer(), accion(), active(), agrupar(), allowed(), aplicarAvanzadas(), aplicarColumnas() (+59 more)

### Community 45 - "Informe · repositorio en memoria"
Cohesion: 0.16
Nodes (6): copia(), fallo(), InformeMemoriaRepository, Rechazo, recientes(), regla()

### Community 46 - "Login · pantallas de acceso (front)"
Cohesion: 0.06
Nodes (23): ErrorAcceso, COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), AccesoPage, ActivarPage, CampoCodigo (+15 more)

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.18
Nodes (10): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+2 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.15
Nodes (4): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest, SembrarDemoFichaTest

### Community 51 - "Informe · contrato del repositorio"
Cohesion: 0.09
Nodes (25): informe(), informe(), borrador(), armarInforme(), Contenido, Curso, datosIniciales(), DOCENTES_DEMO (+17 more)

### Community 53 - "Informe"
Cohesion: 0.16
Nodes (11): AlmacenInforme, InformeRepository, CatalogoInforme, CapturaSeccion, ClaveSeccion, Docencia, Evidencia, Informe (+3 more)

### Community 54 - "sigd.js"
Cohesion: 0.23
Nodes (10): isActive(), MOD, nav(), navItems(), NAVS, open(), out(), render() (+2 more)

### Community 64 - "Bitácora · repositorio y eventos"
Cohesion: 0.10
Nodes (11): EventoAuditoria, Meta, RepositorioBitacora, RepositorioBitacoraDjango, RepositorioBitacoraMemoria, BitacoraDjangoTest, BitacoraMemoriaTest, _Casos (+3 more)

### Community 65 - "crearControladorCatalogos"
Cohesion: 0.36
Nodes (7): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006

### Community 105 - "avisos.spec.mjs"
Cohesion: 0.24
Nodes (7): CAMPOS, CAMPOS_API, camposDeError(), CELULAR, irA(), numeroRepetido(), CUENTA_DEMO

### Community 109 - "Reportes · padrón: servicio y repositorios"
Cohesion: 0.12
Nodes (8): CampusOferta, DocentePadron, RepositorioPadron, RepositorioPadronDjango, crear_servicio_reportes(), Padron, ServicioReportes, _docente()

### Community 156 - "Login · correos (código e invitación)"
Cohesion: 0.14
Nodes (4): enviar_correo(), redactar_codigo(), redactar_invitacion(), CorreosTest

### Community 162 - "PanelDelDocente"
Cohesion: 0.15
Nodes (6): PanelDelDocente, accionesFila(), AccionFila, alertasDocente(), informeActivo(), ResumenInforme

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 164 - "Identidad · rutas de la API"
Cohesion: 0.16
Nodes (4): AccesoView, OpcionesUsuariosView, _servicio_sesion(), SesionView

### Community 165 - "Identidad · pruebas de la API de alta de usuarios"
Cohesion: 0.07
Nodes (5): _alta(), AltaUsuarioApiTest, EditarUsuarioApiTest, FichaApiTest, ListaUsuariosApiTest

### Community 166 - "steps"
Cohesion: 0.33
Nodes (9): steps, steps, steps, name, run, uses, with, node-version (+1 more)

### Community 167 - "rxjs"
Cohesion: 0.06
Nodes (38): ACTIVIDADES, datosDesdePadron(), estadoPara(), generador(), periodosParaComparar(), SEMESTRES, simularDocente(), ana (+30 more)

### Community 168 - "VistaAccesoPublica"
Cohesion: 0.25
Nodes (3): ActivarView, DemasiadasSolicitudes, VistaAccesoPublica

### Community 169 - "Admin · montaje en el SIGD (host.js)"
Cohesion: 0.11
Nodes (3): NxApi, NX, vistaAdmin

### Community 170 - "Estructura · API de periodos"
Cohesion: 0.31
Nodes (5): PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 172 - "crear_servicio_acceso"
Cohesion: 0.17
Nodes (7): DatosInvalidos, _desafio(), RecuperacionView, ReenviarCodigoView, RestablecerView, _validar(), crear_servicio_acceso()

### Community 173 - "mi-informe.page.ts"
Cohesion: 0.06
Nodes (39): CampoCatalogo, GrupoActividades, Pestanas, ArticuloAgregado, Casilla, ProyectoAgregado, actividadesGenericas(), aNumero() (+31 more)

### Community 175 - "Identidad · cuenta demo"
Cohesion: 0.13
Nodes (6): cuenta(), detalle(), UsuarioSerializer, UsuarioDetalleView, UsuariosView, crear_servicio_usuarios()

### Community 177 - "postgres"
Cohesion: 0.25
Nodes (8): POSTGRES_DB, POSTGRES_PASSWORD, POSTGRES_USER, env, image, options, ports, postgres

### Community 181 - "Front · repositorio de sesión"
Cohesion: 0.09
Nodes (8): CredencialesAcceso, Desafio, Perfil, DesafioDemo, fallo(), SesionHttpRepository, SesionMemoriaRepository, SesionRepository

### Community 183 - "Admin · pruebas de Usuarios en el SIGD"
Cohesion: 0.14
Nodes (11): avisos(), ELENA, entrarAUsuarios(), HISTORIAL_LUIS, IXT, limpio(), LISTA, OPCIONES (+3 more)

### Community 184 - "Identidad · repositorio Django de usuarios"
Cohesion: 0.05
Nodes (11): RepositorioDjango, RepositorioPeriodosDjango, RepositorioDesafiosDjango, RepositorioUsuariosDjango, ActualizarTest, BusquedasTest, CrearConRolTest, CuentaActivaConRolTest (+3 more)

### Community 185 - "app.js"
Cohesion: 0.11
Nodes (19): NXD, FUENTE_CUENTAS, enrichDemoSeed(), makeSeed(), idOf(), nxFormulario(), CLAVE_BD, crearAlmacenLocal() (+11 more)

### Community 187 - "render"
Cohesion: 0.18
Nodes (16): badRev(), createPlan(), flush(), go(), logout(), navGo(), paintSave(), persist() (+8 more)

### Community 189 - "Identidad · modelo Usuario"
Cohesion: 0.04
Nodes (18): Docente, Meta, RepositorioDocentes, Ficha, id_de(), revisar(), _vigente_o_actual(), Usuario (+10 more)

### Community 192 - "modulo-administracion.ts"
Cohesion: 0.28
Nodes (4): cargarModulo(), ModuloAdministracion, ADR-0006, Window

### Community 196 - "renderDlg"
Cohesion: 0.20
Nodes (15): canView(), decidable(), decide(), fail(), openDlg(), openRowDlg(), recordVisit(), renderDlg() (+7 more)

### Community 197 - "sesion.repository.ts"
Cohesion: 0.09
Nodes (17): App, appConfig, routes, API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO (+9 more)

### Community 198 - "backend"
Cohesion: 0.33
Nodes (6): env, runs-on, services, DJANGO_SETTINGS_MODULE, POSTGRES_HOST, backend

### Community 199 - "capturas.spec.mjs"
Cohesion: 0.33
Nodes (3): entrar(), PANTALLAS, VISTAS

### Community 201 - "Plan · montaje en el SIGD"
Cohesion: 0.15
Nodes (8): AvisoFlotante, InformeModulo, ModuloPlan, PANTALLA_A_RUTA, RUTA_A_PANTALLA, usuarioDelPlan(), ICONOS, PTCSS

### Community 202 - "Reportes · API del padrón y permiso de módulo"
Cohesion: 0.11
Nodes (6): manejador_errores(), acceso_a_modulo(), has_permission(), ServicioSesion, padron(), PadronView

### Community 205 - "encabezado.spec.mjs"
Cohesion: 0.50
Nodes (3): ANCHOS, entrar(), VISTAS

### Community 207 - "makePdf"
Cohesion: 0.33
Nodes (10): makePdf(), hex(), hs(), need(), page(), rect(), tab(), text() (+2 more)

### Community 213 - "P"
Cohesion: 0.39
Nodes (8): b(), L(), P(), saveHtml(), tile(), vCatalog(), vHome(), vSummary()

### Community 216 - "utilidades.js"
Cohesion: 0.14
Nodes (11): estadoDeVentana(), fechaDMA(), fmt(), stateTag(), pintar(), ADR-0006, crearVistaPeriodos(), llenar() (+3 more)

### Community 218 - "basePlan"
Cohesion: 0.70
Nodes (5): allDone(), basePlan(), hist(), other(), seed()

### Community 234 - "Informe · pruebas de Mi informe"
Cohesion: 0.40
Nodes (3): montar(), texto(), textos()

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1143 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **131 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NxApi` connect `Admin · montaje en el SIGD (host.js)` to `modulo-administracion.ts`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `crearMotorPlan()` (e.g. with `logout()` and `mount()`) actually correct?**
  _`crearMotorPlan()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `identidad/api/views.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `NX` connect `Admin · montaje en el SIGD (host.js)` to `nxApp`, `sigd.js`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `Usuario` (e.g. with `PeriodosApiTest` and `reiniciar_cuenta_demo_si_toca()`) actually correct?**
  _`Usuario` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `bitacora/index.js` be split into smaller, more focused modules?**
  _Cohesion score 0.14210526315789473 - nodes in this community are weakly interconnected._