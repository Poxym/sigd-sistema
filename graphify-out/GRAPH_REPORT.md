# Graph Report - sigd-sistema  (2026-12-07)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 3065 nodes · 6725 edges · 221 communities (88 shown, 133 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 522 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `de654896`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Admin · ayudantes de pruebas
- identidad/api/views.py
- bitacora/index.js
- Config Angular (angular.json)
- Docker Compose (con Mailpit)
- informe.model.ts
- Dependencias del frontend
- Front · servicio de sesión
- crearDominioPlan
- Front · repositorios y Administración
- Apps Django por contexto
- Generador de diagramas del modelo
- Admin · Usuarios
- Backend · repositorio genérico y periodos
- Admin · Catálogos
- Docentes · modelos y repositorios (Chen V2)
- .editar
- Login · pruebas de la API (acceso, código y activación)
- run
- @angular/core
- build-adrs.py
- bloques.ts
- shell.ts
- Admin · paquete y build
- crearAlmacenLocal
- crearModeloPeriodos
- Backend · enums y exportación
- Login · pruebas de acceso
- nxApp
- ServicioAcceso
- Admin · reglas de Usuarios y Catálogos
- Admin · adaptador HTTP de cuentas
- crearMotorPlan
- RepositorioDesafiosMemoria
- date
- .detalle
- RegistroActividad
- reglas.ts
- Herramientas · PDF (pdf.cjs)
- django_db
- test_api_usuarios.py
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
- Informe
- sigd.js
- Bitácora · repositorio y eventos
- Reportes · simulación y modelo del tablero (front)
- Identidad · pruebas de movimientos y estados
- Identidad · pruebas del alta completa
- AltaUsuarioTest
- steps
- Backend · repositorio genérico
- Reportes · padrón: servicio y repositorios
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- Identidad · servicio de usuarios y modelo Usuario
- Informe · panel del docente
- Herramientas · diagrama E-R (generate-er.cjs)
- EditarUsuarioTest
- Identidad · pruebas de la API de alta de usuarios
- postgres
- sesion.service.ts
- backend
- Admin · montaje en el SIGD (host.js)
- Login · pruebas de activación
- SesionTest
- crear_servicio_acceso
- Informe · catálogos en memoria
- Informe · pantalla Mi informe
- Identidad · armado del servicio de usuarios
- Identidad · repositorio Django de usuarios
- @angular/core
- Identidad · pruebas de los roles iniciales
- ListaConsultasFijasTest
- RepositorioDocentesDjango
- Front · repositorio de sesión
- Estructura · campus y carreras
- Admin · pruebas de Usuarios en el SIGD
- RepositorioDjango
- app.js
- GestorUsuarios
- render
- Admin · pruebas del repositorio
- RepositorioUsuarios
- base.py
- ComposicionValidator
- VistaPreviaPage
- accesibilidad.spec.mjs
- renderDlg
- sesion.repository.ts
- .listar_con_vigentes
- capturas.spec.mjs
- tipografia.spec.mjs
- modulo-plan.ts
- Reportes · API del padrón y permiso de módulo
- flujos.spec.mjs
- crearControladorUsuarios
- encabezado.spec.mjs
- datos-guardados.spec.mjs
- makePdf
- 0003_datos_iniciales.py
- PadronApiTest
- enums.py
- revisar
- CuentaActivaConRolTest
- P
- .iniciar_acceso
- manage.py
- Pestanas
- basePlan
- renderConflict
- pdfName

## God Nodes (most connected - your core abstractions)
1. `crearMotorPlan()` - 74 edges
2. `@angular/core` - 73 edges
3. `Usuario` - 71 edges
4. `crearMotorVicerrectoria()` - 70 edges
5. `nxApp()` - 51 edges
6. `SesionService` - 49 edges
7. `InformeMemoriaRepository` - 43 edges
8. `@angular/router` - 41 edges
9. `Informe` - 40 edges
10. `RepositorioUsuariosDjango` - 39 edges

## Surprising Connections (you probably didn't know these)
- `UsuariosView` --uses--> `AltaUsuarioSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `UsuarioDetalleView` --uses--> `EdicionUsuarioSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `AltaUsuarioTest` --uses--> `ServicioAcceso`  [INFERRED]
  backend/apps/identidad/tests/test_usuarios.py → backend/apps/identidad/servicios.py
- `AltaUsuarioTest` --uses--> `ServicioUsuarios`  [INFERRED]
  backend/apps/identidad/tests/test_usuarios.py → backend/apps/identidad/servicios.py
- `RepositorioPadronDjango` --uses--> `EstadoRegistro`  [INFERRED]
  backend/apps/reportes/repositorios.py → backend/apps/core/enums.py

## Import Cycles
- None detected.

## Communities (221 total, 133 thin omitted)

### Community 0 - "Admin · ayudantes de pruebas"
Cohesion: 0.23
Nodes (11): CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), NOCHE, diferencias(), estados() (+3 more)

### Community 1 - "identidad/api/views.py"
Cohesion: 0.07
Nodes (20): AccesoSerializer, ActivacionSerializer, ActivarSerializer, AltaUsuarioSerializer, DesafioIdSerializer, EdicionUsuarioSerializer, opciones(), RecuperacionSerializer (+12 more)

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
Nodes (28): CampoCatalogo, GrupoActividades, IndiceSecciones, ArticuloAgregado, Casilla, ProyectoAgregado, actividadesGenericas(), aNumero() (+20 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Front · servicio de sesión"
Cohesion: 0.13
Nodes (6): SesionService, tieneModulos(), ADR-0006, Window, PANTALLAS, RESTRINGIDAS_SECRETARIA

### Community 8 - "crearDominioPlan"
Cohesion: 0.10
Nodes (23): crearDominioPlan(), A(), be(), C(), de(), E(), F(), ge() (+15 more)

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
Cohesion: 0.09
Nodes (14): ADR-0006, nxUsuarios(), crearVistaUsuarios(), crearVistaDialogosUsuarios(), abrirAlta(), abrirUsuario(), historiales(), selectInstitutionalArea() (+6 more)

### Community 13 - "Backend · repositorio genérico y periodos"
Cohesion: 0.07
Nodes (16): EstadoRegistro, NoEncontrado, atomico(), PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio() (+8 more)

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Docentes · modelos y repositorios (Chen V2)"
Cohesion: 0.04
Nodes (23): ModeloBase, Meta, Adscripcion, Meta, CategoriaDocente, Meta, Docente, Meta (+15 more)

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "run"
Cohesion: 0.22
Nodes (10): defaults, run, defaults, runs-on, jobs, frontend, modulo-administracion, defaults (+2 more)

### Community 19 - "@angular/core"
Cohesion: 0.09
Nodes (20): PASSWORD_DEMO, AvisoFlotante, AvisosService, RolInforme, rolInformeGuard(), correr(), disponibleEnEtapa(), InformeModulo (+12 more)

### Community 20 - "build-adrs.py"
Cohesion: 0.11
Nodes (3): cover(), center(), P()

### Community 21 - "bloques.ts"
Cohesion: 0.12
Nodes (30): ContenidoSeccionVista, EstadoPill, Bloque, bloques(), bloquesInvestigacion(), celda(), ContenidoSeccion, contenidoSeccion() (+22 more)

### Community 22 - "shell.ts"
Cohesion: 0.13
Nodes (4): ModuloActivoService, BarraSuperior, MenuLateral, Shell

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "crearAlmacenLocal"
Cohesion: 0.31
Nodes (6): NXD, enrichDemoSeed(), makeSeed(), CLAVE_BD, crearAlmacenLocal(), cargar()

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.15
Nodes (8): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.25
Nodes (6): FormatoExportacion, Archivo, DatosExportacion, Exportable, Exportador, ServicioExportacion

### Community 28 - "nxApp"
Cohesion: 0.11
Nodes (18): nxApp(), fillPeriods(), input(), irConFiltro(), navigate(), render(), renderAudit(), renderCatalogs() (+10 more)

### Community 29 - "ServicioAcceso"
Cohesion: 0.13
Nodes (4): DesafioEmitido, enmascarar_correo(), ServicioAcceso, ServicioAccesoDjangoTest

### Community 30 - "Admin · reglas de Usuarios y Catálogos"
Cohesion: 0.08
Nodes (25): hoyLocal(), includes(), crearModeloCatalogos(), coincide(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion() (+17 more)

### Community 31 - "Admin · adaptador HTTP de cuentas"
Cohesion: 0.15
Nodes (19): CODIGO_DE, crearCuentasHttp(), darDeAlta(), detalle(), editar(), enviar(), fallo(), leer() (+11 more)

### Community 32 - "crearMotorPlan"
Cohesion: 0.15
Nodes (23): crearMotorPlan(), capFooter(), chipText(), closeDlg(), closeRowAttempt(), derived(), extra(), fieldHtml() (+15 more)

### Community 33 - "RepositorioDesafiosMemoria"
Cohesion: 0.15
Nodes (3): RepositorioDesafiosMemoria, Codigos, Reloj

### Community 34 - "date"
Cohesion: 0.14
Nodes (3): ActualizarTest, CrearConRolTest, _usuario()

### Community 35 - ".detalle"
Cohesion: 0.08
Nodes (7): Asignacion, _con_fines(), Detalle, FichaListada, _historial_de_estados(), Movimiento, HistorialTest

### Community 36 - "RegistroActividad"
Cohesion: 0.12
Nodes (6): CapturaB, SeccionInvestigacion, SeccionRegistros, errorArticulo(), Proyecto, RegistroActividad

### Community 37 - "reglas.ts"
Cohesion: 0.10
Nodes (32): CampoCurso, SeccionDocencia, bloquesDocencia(), cursoNuevo(), alternarSinodal(), avance(), cursoConProblema(), editable() (+24 more)

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "django_db"
Cohesion: 0.05
Nodes (18): Migration, nuevo_id(), uuid7(), ConVigencia, Meta, Migration, Migration, Migration (+10 more)

### Community 40 - "test_api_usuarios.py"
Cohesion: 0.11
Nodes (3): PeriodosApiTest, AsignacionRol, Meta

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.11
Nodes (22): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearVistaSolicitudes(), pintarDetalle() (+14 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "utilidades.js"
Cohesion: 0.18
Nodes (15): idOf(), crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006, normalizeLegacyRelations(), v41Initialize(), crearModeloSolicitudes() (+7 more)

### Community 44 - "Reportes · motor de Vicerrectoría (front)"
Cohesion: 0.08
Nodes (67): crearMotorVicerrectoria(), abrirDrawer(), accion(), active(), agrupar(), allowed(), aplicarAvanzadas(), aplicarColumnas() (+59 more)

### Community 45 - "Informe · repositorio en memoria"
Cohesion: 0.09
Nodes (8): InformeHttpRepository, copia(), fallo(), InformeMemoriaRepository, Rechazo, recientes(), regla(), ResultadoDeRevision

### Community 46 - "Login · pantallas de acceso (front)"
Cohesion: 0.06
Nodes (23): ErrorAcceso, COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), AccesoPage, ActivarPage, CampoCodigo (+15 more)

### Community 47 - "Login · reglas del código (dominio_acceso)"
Cohesion: 0.07
Nodes (19): ConflictoVersion, ErrorDominio, SinPermiso, redactar_codigo(), redactar_invitacion(), CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida (+11 more)

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.11
Nodes (17): estadoDeVentana(), crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy() (+9 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.15
Nodes (4): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest, SembrarDemoFichaTest

### Community 51 - "Informe · contrato del repositorio"
Cohesion: 0.08
Nodes (29): informe(), informe(), borrador(), AlmacenInforme, armarInforme(), Contenido, Curso, Datos (+21 more)

### Community 53 - "Informe"
Cohesion: 0.09
Nodes (6): ObservacionesLaterales, InformeRepository, ClaveSeccion, Informe, Observacion, RevisionPage

### Community 54 - "sigd.js"
Cohesion: 0.23
Nodes (10): isActive(), MOD, nav(), navItems(), NAVS, open(), out(), render() (+2 more)

### Community 64 - "Bitácora · repositorio y eventos"
Cohesion: 0.12
Nodes (9): EventoAuditoria, Meta, RepositorioBitacora, RepositorioBitacoraDjango, RepositorioBitacoraMemoria, BitacoraDjangoTest, BitacoraMemoriaTest, _Casos (+1 more)

### Community 65 - "Reportes · simulación y modelo del tablero (front)"
Cohesion: 0.06
Nodes (35): ACTIVIDADES, datosDesdePadron(), estadoPara(), generador(), periodosParaComparar(), SEMESTRES, simularDocente(), ana (+27 more)

### Community 105 - "steps"
Cohesion: 0.33
Nodes (9): steps, steps, steps, name, run, uses, with, node-version (+1 more)

### Community 109 - "Reportes · padrón: servicio y repositorios"
Cohesion: 0.08
Nodes (11): crear_servicio_usuarios(), CampusOferta, DocentePadron, RepositorioPadron, RepositorioPadronDjango, RepositorioPadronMemoria, crear_servicio_reportes(), Padron (+3 more)

### Community 156 - "Identidad · servicio de usuarios y modelo Usuario"
Cohesion: 0.05
Nodes (17): ReglaNegocio, RepositorioEstructuraMemoria, Rol, Meta, Usuario, Meta, _error_de_duplicado(), RepositorioUsuariosMemoria (+9 more)

### Community 162 - "Informe · panel del docente"
Cohesion: 0.15
Nodes (9): PanelDelDocente, leerErrorInforme(), mensajeDeError(), accionesFila(), AccionFila, alertasDocente(), informeActivo(), PanelDocente (+1 more)

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 165 - "Identidad · pruebas de la API de alta de usuarios"
Cohesion: 0.07
Nodes (5): _alta(), AltaUsuarioApiTest, EditarUsuarioApiTest, FichaApiTest, ListaUsuariosApiTest

### Community 166 - "postgres"
Cohesion: 0.25
Nodes (8): POSTGRES_DB, POSTGRES_PASSWORD, POSTGRES_USER, env, image, options, ports, postgres

### Community 167 - "sesion.service.ts"
Cohesion: 0.15
Nodes (11): routes, ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, invitadoGuard(), moduloGuard() (+3 more)

### Community 168 - "backend"
Cohesion: 0.33
Nodes (6): env, runs-on, services, DJANGO_SETTINGS_MODULE, POSTGRES_HOST, backend

### Community 169 - "Admin · montaje en el SIGD (host.js)"
Cohesion: 0.11
Nodes (3): NxApi, NX, vistaAdmin

### Community 172 - "crear_servicio_acceso"
Cohesion: 0.18
Nodes (5): DatosInvalidos, _desafio(), _servicio_sesion(), _validar(), crear_servicio_acceso()

### Community 173 - "Informe · catálogos en memoria"
Cohesion: 0.13
Nodes (15): ACTIVIDADES, C, campo(), CATALOGO_MEMORIA, COMISION, COMITE, DESC, EJE (+7 more)

### Community 175 - "Identidad · armado del servicio de usuarios"
Cohesion: 0.13
Nodes (5): cuenta(), detalle(), UsuarioSerializer, UsuarioDetalleView, UsuariosView

### Community 176 - "Identidad · repositorio Django de usuarios"
Cohesion: 0.12
Nodes (3): RepositorioUsuariosDjango, BusquedasTest, JefaturaPorCarreraTest

### Community 177 - "@angular/core"
Cohesion: 0.13
Nodes (8): PanelDeJefatura, ResumenRevision, PanelPage, RevisionListaPage, Marca, EncabezadoPagina, PaginaPendiente, @angular/core

### Community 180 - "RepositorioDocentesDjango"
Cohesion: 0.10
Nodes (3): _orden_categorias(), RepositorioDocentesDjango, RepositorioDocentesMemoria

### Community 181 - "Front · repositorio de sesión"
Cohesion: 0.09
Nodes (8): CredencialesAcceso, Desafio, Perfil, DesafioDemo, fallo(), SesionHttpRepository, SesionMemoriaRepository, SesionRepository

### Community 182 - "Estructura · campus y carreras"
Cohesion: 0.11
Nodes (3): Opciones, RepositorioEstructuraDjango, OpcionesUsuario

### Community 183 - "Admin · pruebas de Usuarios en el SIGD"
Cohesion: 0.14
Nodes (11): avisos(), ELENA, entrarAUsuarios(), HISTORIAL_LUIS, IXT, limpio(), LISTA, OPCIONES (+3 more)

### Community 184 - "RepositorioDjango"
Cohesion: 0.21
Nodes (3): RepositorioDjango, RepositorioPeriodosDjango, RepositorioDesafiosDjango

### Community 185 - "app.js"
Cohesion: 0.15
Nodes (15): FUENTE_CUENTAS, esc(), esFechaValida(), fechaDMA(), fechaLegible(), fmt(), stateTag(), nxFormulario() (+7 more)

### Community 187 - "render"
Cohesion: 0.18
Nodes (16): badRev(), createPlan(), flush(), go(), logout(), navGo(), paintSave(), persist() (+8 more)

### Community 196 - "renderDlg"
Cohesion: 0.20
Nodes (15): canView(), decidable(), decide(), fail(), openDlg(), openRowDlg(), recordVisit(), renderDlg() (+7 more)

### Community 197 - "sesion.repository.ts"
Cohesion: 0.13
Nodes (13): App, appConfig, API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, CODIGO_DEMO (+5 more)

### Community 199 - "capturas.spec.mjs"
Cohesion: 0.33
Nodes (3): entrar(), PANTALLAS, VISTAS

### Community 201 - "modulo-plan.ts"
Cohesion: 0.22
Nodes (6): ModuloPlan, PANTALLA_A_RUTA, RUTA_A_PANTALLA, usuarioDelPlan(), ICONOS, PTCSS

### Community 202 - "Reportes · API del padrón y permiso de módulo"
Cohesion: 0.10
Nodes (7): manejador_errores(), acceso_a_modulo(), has_permission(), PerfilSesion, ServicioSesion, padron(), PadronView

### Community 204 - "crearControladorUsuarios"
Cohesion: 0.26
Nodes (12): crearControladorUsuarios(), abrir(), alMostrar(), dibujarPermisos(), guardar(), guardarEnSigd(), importar(), init() (+4 more)

### Community 205 - "encabezado.spec.mjs"
Cohesion: 0.50
Nodes (3): ANCHOS, entrar(), VISTAS

### Community 207 - "makePdf"
Cohesion: 0.33
Nodes (10): makePdf(), hex(), hs(), need(), page(), rect(), tab(), text() (+2 more)

### Community 210 - "enums.py"
Cohesion: 0.22
Nodes (7): Alcance, EstadoCaptura, EstadoDocumento, EstadoSeccion, EstadoUsuario, Modulo, TipoDocumento

### Community 211 - "revisar"
Cohesion: 0.25
Nodes (5): id_de(), revisar(), _vigente_o_actual(), pedido(), valor()

### Community 213 - "P"
Cohesion: 0.39
Nodes (8): b(), L(), P(), saveHtml(), tile(), vCatalog(), vHome(), vSummary()

### Community 218 - "basePlan"
Cohesion: 0.70
Nodes (5): allDone(), basePlan(), hist(), other(), seed()

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1128 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **133 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NxApi` connect `Admin · montaje en el SIGD (host.js)` to `Front · servicio de sesión`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `crearMotorPlan()` (e.g. with `logout()` and `mount()`) actually correct?**
  _`crearMotorPlan()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `identidad/api/views.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06666666666666667 - nodes in this community are weakly interconnected._
- **Why does `NX` connect `Admin · montaje en el SIGD (host.js)` to `nxApp`, `sigd.js`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `Usuario` (e.g. with `PeriodosApiTest` and `reiniciar_cuenta_demo_si_toca()`) actually correct?**
  _`Usuario` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `bitacora/index.js` be split into smaller, more focused modules?**
  _Cohesion score 0.14210526315789473 - nodes in this community are weakly interconnected._