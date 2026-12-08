# Graph Report - sigd-sistema  (2026-12-07)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 3065 nodes · 6725 edges · 235 communities (97 shown, 138 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 522 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1501dcfc`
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
- Informe · modelo de datos
- Login · pruebas de la API (acceso, código y activación)
- run
- @angular/core
- build-adrs.py
- bloques.ts
- shell.ts
- Admin · paquete y build
- Admin · ayudantes de identificadores
- crearModeloPeriodos
- Backend · enums y exportación
- Login · pruebas del servicio de acceso
- nxApp
- ServicioAcceso
- Admin · reglas de Usuarios y Catálogos
- Admin · adaptador HTTP de cuentas
- crearMotorPlan
- RepositorioDesafiosMemoria
- ActualizarTest
- .detalle
- RegistroActividad
- reglas.ts
- Herramientas · PDF (pdf.cjs)
- Identidad · cuenta demo
- Identidad · modelos
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- Docentes · categorías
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
- Identidad · reglas de alta y edición de usuarios
- steps
- Backend · repositorio genérico
- Reportes · padrón: servicio y repositorios
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- Identidad · servicio de usuarios y modelo Usuario
- Informe · panel del docente
- Herramientas · diagrama E-R (generate-er.cjs)
- Identidad · rutas de la API
- Identidad · pruebas de la API de alta de usuarios
- postgres
- Reportes · montaje en el SIGD
- backend
- Admin · montaje en el SIGD (host.js)
- Reportes · pruebas del servicio del padrón
- SesionTest
- crear_servicio_acceso
- Informe · catálogos en memoria
- Informe · pantalla Mi informe
- Identidad · armado del servicio de usuarios
- BusquedasTest
- Dependencias (package.json)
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
- Identidad · alta de usuarios
- base.py
- Admin · diálogos de Solicitudes
- RepositorioDocentesMemoria
- accesibilidad.spec.mjs
- renderDlg
- sesion.repository.ts
- .listar_con_vigentes
- capturas.spec.mjs
- tipografia.spec.mjs
- Front · dependencias de Angular
- Reportes · API del padrón y permiso de módulo
- flujos.spec.mjs
- Admin · controlador de Usuarios
- encabezado.spec.mjs
- datos-guardados.spec.mjs
- makePdf
- 0003_datos_iniciales.py
- PadronApiTest
- ids.py
- Identidad · repositorio Django de usuarios
- CuentaActivaConRolTest
- P
- Reportes · datos de simulación
- Reportes · motor de Vicerrectoría (clase)
- Admin · diálogos de Usuarios
- .crear_con_rol
- basePlan
- renderConflict
- pdfName
- CampoCodigo
- RevisionPage
- Reportes · archivo del motor (front)
- Identidad · opciones del formulario de usuarios
- JefaturaPorCarreraTest
- Scripts (package.json)
- ConVigencia
- SesionView
- PeriodosApiTest
- 0002_categorias_iniciales.py
- 0006_correo_sin_mayusculas.py
- 0007_roles_iniciales.py
- 0009_roles_secretarias.py
- montar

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
- `AccesoView` --uses--> `AccesoSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `ActivacionView` --uses--> `ActivacionSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `ActivarView` --uses--> `ActivarSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `UsuariosView` --uses--> `AltaUsuarioSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `UsuarioDetalleView` --uses--> `EdicionUsuarioSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py

## Import Cycles
- None detected.

## Communities (235 total, 138 thin omitted)

### Community 0 - "Admin · ayudantes de pruebas"
Cohesion: 0.23
Nodes (11): CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), NOCHE, diferencias(), estados() (+3 more)

### Community 1 - "identidad/api/views.py"
Cohesion: 0.13
Nodes (7): AccesoSerializer, ActivacionSerializer, ActivarSerializer, AltaUsuarioSerializer, EdicionUsuarioSerializer, RecuperacionSerializer, RestablecerSerializer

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
Cohesion: 0.09
Nodes (19): CampoCatalogo, GrupoActividades, Pestanas, ArticuloAgregado, Casilla, ProyectoAgregado, actividadesGenericas(), aNumero() (+11 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.14
Nodes (19): devDependencies, @angular/build@^22.3.0, @angular/cli@^22.3.0, @angular/compiler-cli@^22.3.0, jsdom@^31.0.0, prettier@^3.8.1, typescript@~6.0.2, vitest@^5.0.0 (+11 more)

### Community 7 - "Front · servicio de sesión"
Cohesion: 0.14
Nodes (5): SesionService, tieneModulos(), RolInforme, rolInformeGuard(), correr()

### Community 8 - "crearDominioPlan"
Cohesion: 0.10
Nodes (23): crearDominioPlan(), A(), be(), C(), de(), E(), F(), ge() (+15 more)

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
Cohesion: 0.13
Nodes (6): ADR-0006, nxUsuarios(), crearVistaUsuarios(), ADR-0006, crearVistaPermisos(), ADR-0006

### Community 13 - "Backend · repositorio genérico y periodos"
Cohesion: 0.12
Nodes (6): Periodo, Meta, RepositorioPeriodos, RepositorioPeriodosMemoria, ServicioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Docentes · modelos y repositorios (Chen V2)"
Cohesion: 0.07
Nodes (16): ModeloBase, Meta, Docente, Meta, _Casos, RepositoriosDjangoTest, RepositoriosMemoriaTest, Campus (+8 more)

### Community 16 - "Informe · modelo de datos"
Cohesion: 0.13
Nodes (21): ContenidoSeccionVista, EstadoPill, IndiceSecciones, ObservacionesLaterales, leerErrorInforme(), mensajeDeError(), PILDORA_ESTADO, SECCIONES (+13 more)

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "run"
Cohesion: 0.17
Nodes (12): defaults, run, defaults, runs-on, jobs, frontend, modulo-administracion, defaults (+4 more)

### Community 19 - "@angular/core"
Cohesion: 0.08
Nodes (21): PASSWORD_DEMO, AvisoFlotante, PanelDeJefatura, AvisosService, disponibleEnEtapa(), InformeModulo, CapturaSeccion, PanelJefatura (+13 more)

### Community 20 - "build-adrs.py"
Cohesion: 0.11
Nodes (3): cover(), center(), P()

### Community 21 - "bloques.ts"
Cohesion: 0.18
Nodes (20): Bloque, bloques(), bloquesInvestigacion(), celda(), ContenidoSeccion, contenidoSeccion(), evidenciaDe(), evidenciasAnexas() (+12 more)

### Community 22 - "shell.ts"
Cohesion: 0.09
Nodes (11): ModuloActivoService, ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, BarraSuperior, MenuLateral (+3 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "Admin · ayudantes de identificadores"
Cohesion: 0.15
Nodes (15): NXD, enrichDemoSeed(), makeSeed(), idOf(), ADR-0006, CLAVE_BD, crearAlmacenLocal(), cargar() (+7 more)

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.15
Nodes (8): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.25
Nodes (6): FormatoExportacion, Archivo, DatosExportacion, Exportable, Exportador, ServicioExportacion

### Community 27 - "Login · pruebas del servicio de acceso"
Cohesion: 0.08
Nodes (3): _normalizar(), ServicioAccesoTest, ServicioActivacionTest

### Community 28 - "nxApp"
Cohesion: 0.11
Nodes (18): nxApp(), fillPeriods(), input(), irConFiltro(), navigate(), render(), renderAudit(), renderCatalogs() (+10 more)

### Community 29 - "ServicioAcceso"
Cohesion: 0.12
Nodes (6): DesafioEmitido, DesafioVerificacion, Meta, RepositorioDesafios, hash_codigo(), ServicioAcceso

### Community 30 - "Admin · reglas de Usuarios y Catálogos"
Cohesion: 0.09
Nodes (23): hoyLocal(), includes(), crearModeloCatalogos(), coincide(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion() (+15 more)

### Community 31 - "Admin · adaptador HTTP de cuentas"
Cohesion: 0.15
Nodes (19): CODIGO_DE, crearCuentasHttp(), darDeAlta(), detalle(), editar(), enviar(), fallo(), leer() (+11 more)

### Community 32 - "crearMotorPlan"
Cohesion: 0.15
Nodes (23): crearMotorPlan(), capFooter(), chipText(), closeDlg(), closeRowAttempt(), derived(), extra(), fieldHtml() (+15 more)

### Community 33 - "RepositorioDesafiosMemoria"
Cohesion: 0.12
Nodes (4): RepositorioDesafiosMemoria, Codigos, Reloj, ServicioAccesoDjangoTest

### Community 35 - ".detalle"
Cohesion: 0.07
Nodes (9): Asignacion, _con_fines(), Detalle, _estado(), FichaListada, _historial_de_estados(), Movimiento, OpcionesUsuario (+1 more)

### Community 36 - "RegistroActividad"
Cohesion: 0.12
Nodes (6): CapturaB, SeccionInvestigacion, SeccionRegistros, errorArticulo(), Proyecto, RegistroActividad

### Community 37 - "reglas.ts"
Cohesion: 0.10
Nodes (32): CampoCurso, SeccionDocencia, bloquesDocencia(), cursoNuevo(), alternarSinodal(), avance(), cursoConProblema(), editable() (+24 more)

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "Identidad · cuenta demo"
Cohesion: 0.12
Nodes (6): Migration, Migration, Migration, Migration, Migration, Migration

### Community 40 - "Identidad · modelos"
Cohesion: 0.07
Nodes (9): NoEncontrado, ReglaNegocio, Migration, Migration, Migration, AsignacionRol, Meta, Rol (+1 more)

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.10
Nodes (18): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearModeloSolicitudes(), ejecutarGestion() (+10 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "Docentes · categorías"
Cohesion: 0.07
Nodes (7): Adscripcion, Meta, CategoriaDocente, Meta, RepositorioDocentes, TablasChenTest, Ficha

### Community 44 - "Reportes · motor de Vicerrectoría (front)"
Cohesion: 0.08
Nodes (67): crearMotorVicerrectoria(), abrirDrawer(), accion(), active(), agrupar(), allowed(), aplicarAvanzadas(), aplicarColumnas() (+59 more)

### Community 45 - "Informe · repositorio en memoria"
Cohesion: 0.09
Nodes (8): InformeHttpRepository, copia(), fallo(), InformeMemoriaRepository, Rechazo, recientes(), regla(), ResultadoDeRevision

### Community 46 - "Login · pantallas de acceso (front)"
Cohesion: 0.06
Nodes (22): ErrorAcceso, COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), NOMBRE_ROL, AccesoPage, ActivarPage (+14 more)

### Community 47 - "Login · reglas del código (dominio_acceso)"
Cohesion: 0.07
Nodes (19): ConflictoVersion, ErrorDominio, SinPermiso, atomico(), redactar_codigo(), redactar_invitacion(), CodigoExpirado, CodigoIncorrecto (+11 more)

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
Cohesion: 0.09
Nodes (27): informe(), informe(), borrador(), AlmacenInforme, armarInforme(), Curso, Datos, datosIniciales() (+19 more)

### Community 53 - "Informe"
Cohesion: 0.11
Nodes (3): InformeRepository, Informe, VistaPreviaPage

### Community 54 - "sigd.js"
Cohesion: 0.23
Nodes (10): isActive(), MOD, nav(), navItems(), NAVS, open(), out(), render() (+2 more)

### Community 64 - "Bitácora · repositorio y eventos"
Cohesion: 0.11
Nodes (9): EventoAuditoria, Meta, RepositorioBitacora, RepositorioBitacoraDjango, RepositorioBitacoraMemoria, BitacoraDjangoTest, BitacoraMemoriaTest, _Casos (+1 more)

### Community 65 - "Reportes · simulación y modelo del tablero (front)"
Cohesion: 0.17
Nodes (16): ACTIVIDADES, datosDesdePadron(), estadoPara(), generador(), periodosParaComparar(), SEMESTRES, simularDocente(), ana (+8 more)

### Community 104 - "Identidad · reglas de alta y edición de usuarios"
Cohesion: 0.05
Nodes (9): id_de(), revisar(), _vigente_o_actual(), Edicion, PerfilSesion, pedido(), valor(), EditarUsuarioTest (+1 more)

### Community 105 - "steps"
Cohesion: 0.33
Nodes (9): steps, steps, steps, name, run, uses, with, node-version (+1 more)

### Community 109 - "Reportes · padrón: servicio y repositorios"
Cohesion: 0.08
Nodes (17): Alcance, EstadoCaptura, EstadoDocumento, EstadoRegistro, EstadoSeccion, EstadoUsuario, Modulo, TipoDocumento (+9 more)

### Community 156 - "Identidad · servicio de usuarios y modelo Usuario"
Cohesion: 0.08
Nodes (11): Usuario, Meta, _error_de_duplicado(), RepositorioUsuariosMemoria, ServicioUsuarios, ficha_de_prueba(), FichaDePrueba, _cuenta() (+3 more)

### Community 162 - "Informe · panel del docente"
Cohesion: 0.17
Nodes (7): PanelDelDocente, accionesFila(), AccionFila, alertasDocente(), informeActivo(), PanelDocente, ResumenInforme

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 164 - "Identidad · rutas de la API"
Cohesion: 0.15
Nodes (7): DesafioIdSerializer, AccesoView, ActivarView, DemasiadasSolicitudes, ReenviarCodigoView, RestablecerView, VistaAccesoPublica

### Community 165 - "Identidad · pruebas de la API de alta de usuarios"
Cohesion: 0.07
Nodes (5): _alta(), AltaUsuarioApiTest, EditarUsuarioApiTest, FichaApiTest, ListaUsuariosApiTest

### Community 166 - "postgres"
Cohesion: 0.25
Nodes (8): POSTGRES_DB, POSTGRES_PASSWORD, POSTGRES_USER, env, image, options, ports, postgres

### Community 167 - "Reportes · montaje en el SIGD"
Cohesion: 0.13
Nodes (10): App, appConfig, routes, proveerRepositorio(), VicerrectoriaHttpRepository, VicerrectoriaMemoriaRepository, VicerrectoriaRepository, PANTALLAS (+2 more)

### Community 168 - "backend"
Cohesion: 0.33
Nodes (6): env, runs-on, services, DJANGO_SETTINGS_MODULE, POSTGRES_HOST, backend

### Community 169 - "Admin · montaje en el SIGD (host.js)"
Cohesion: 0.11
Nodes (3): NxApi, NX, vistaAdmin

### Community 170 - "Reportes · pruebas del servicio del padrón"
Cohesion: 0.15
Nodes (3): RepositorioPadronMemoria, _docente(), ServicioReportesTest

### Community 172 - "crear_servicio_acceso"
Cohesion: 0.18
Nodes (6): ActivacionView, DatosInvalidos, _desafio(), RecuperacionView, _validar(), crear_servicio_acceso()

### Community 173 - "Informe · catálogos en memoria"
Cohesion: 0.11
Nodes (21): ACTIVIDADES, C, campo(), CATALOGO_MEMORIA, COMISION, COMITE, DESC, EJE (+13 more)

### Community 175 - "Identidad · armado del servicio de usuarios"
Cohesion: 0.13
Nodes (6): cuenta(), detalle(), UsuarioSerializer, UsuarioDetalleView, UsuariosView, crear_servicio_usuarios()

### Community 177 - "Dependencias (package.json)"
Cohesion: 0.14
Nodes (14): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+6 more)

### Community 181 - "Front · repositorio de sesión"
Cohesion: 0.09
Nodes (8): CredencialesAcceso, Desafio, Perfil, DesafioDemo, fallo(), SesionHttpRepository, SesionMemoriaRepository, SesionRepository

### Community 182 - "Estructura · campus y carreras"
Cohesion: 0.11
Nodes (3): Opciones, RepositorioEstructura, RepositorioEstructuraMemoria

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

### Community 189 - "Identidad · alta de usuarios"
Cohesion: 0.09
Nodes (4): RepositorioUsuarios, Vigente, _nombre(), _revisar_correo()

### Community 192 - "Admin · diálogos de Solicitudes"
Cohesion: 0.32
Nodes (12): crearVistaDialogosSolicitudes(), openRequest(), openRequestDetail(), v39AvailableTypes(), v39BindTarget(), v39ShowCurrent(), v39TargetFields(), v39UpdateField() (+4 more)

### Community 196 - "renderDlg"
Cohesion: 0.20
Nodes (15): canView(), decidable(), decide(), fail(), openDlg(), openRowDlg(), recordVisit(), renderDlg() (+7 more)

### Community 197 - "sesion.repository.ts"
Cohesion: 0.16
Nodes (11): API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, CODIGO_DEMO, DEMO, enmascararCorreo() (+3 more)

### Community 199 - "capturas.spec.mjs"
Cohesion: 0.33
Nodes (3): entrar(), PANTALLAS, VISTAS

### Community 201 - "Front · dependencias de Angular"
Cohesion: 0.13
Nodes (13): invitadoGuard(), moduloGuard(), sesionGuard(), desafioGuard(), ADR-0006, Window, ModuloPlan, PANTALLA_A_RUTA (+5 more)

### Community 202 - "Reportes · API del padrón y permiso de módulo"
Cohesion: 0.11
Nodes (8): manejador_errores(), PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio(), padron(), PadronView

### Community 204 - "Admin · controlador de Usuarios"
Cohesion: 0.26
Nodes (12): crearControladorUsuarios(), abrir(), alMostrar(), dibujarPermisos(), guardar(), guardarEnSigd(), importar(), init() (+4 more)

### Community 205 - "encabezado.spec.mjs"
Cohesion: 0.50
Nodes (3): ANCHOS, entrar(), VISTAS

### Community 207 - "makePdf"
Cohesion: 0.33
Nodes (10): makePdf(), hex(), hs(), need(), page(), rect(), tab(), text() (+2 more)

### Community 211 - "Identidad · repositorio Django de usuarios"
Cohesion: 0.24
Nodes (5): _servicio_sesion(), acceso_a_modulo(), has_permission(), RepositorioUsuariosDjango, ServicioSesion

### Community 213 - "P"
Cohesion: 0.39
Nodes (8): b(), L(), P(), saveHtml(), tile(), vCatalog(), vHome(), vSummary()

### Community 214 - "Reportes · datos de simulación"
Cohesion: 0.20
Nodes (9): BASE_DOCENTES, CAMPUS_PROTOTIPO, datosPrototipo(), DISTINCIONES, EVAL_CARRERA_PROTOTIPO, EXTRA_DOC, PERIODOS_PROTOTIPO, montar() (+1 more)

### Community 215 - "Reportes · motor de Vicerrectoría (clase)"
Cohesion: 0.18
Nodes (3): ModuloVicerrectoria, rolDelTablero(), MotorVicerrectoria

### Community 216 - "Admin · diálogos de Usuarios"
Cohesion: 0.27
Nodes (8): crearVistaDialogosUsuarios(), abrirAlta(), abrirUsuario(), historiales(), selectInstitutionalArea(), v36Assignments(), v41TeachingOptions(), v41UpdateTeaching()

### Community 218 - "basePlan"
Cohesion: 0.70
Nodes (5): allDone(), basePlan(), hist(), other(), seed()

### Community 223 - "Reportes · archivo del motor (front)"
Cohesion: 0.39
Nodes (4): ESTILOS, ICONOS, BODY, HD

### Community 224 - "Identidad · opciones del formulario de usuarios"
Cohesion: 0.29
Nodes (3): opciones(), _ref(), OpcionesUsuariosView

### Community 226 - "Scripts (package.json)"
Cohesion: 0.29
Nodes (7): scripts, build, ng, start, start:demo, test, watch

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1128 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **138 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NxApi` connect `Admin · montaje en el SIGD (host.js)` to `Front · dependencias de Angular`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `crearMotorPlan()` (e.g. with `logout()` and `mount()`) actually correct?**
  _`crearMotorPlan()` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `identidad/api/views.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `NX` connect `Admin · montaje en el SIGD (host.js)` to `nxApp`, `sigd.js`?**
  _High betweenness centrality (0.074) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `Usuario` (e.g. with `PeriodosApiTest` and `reiniciar_cuenta_demo_si_toca()`) actually correct?**
  _`Usuario` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `bitacora/index.js` be split into smaller, more focused modules?**
  _Cohesion score 0.14210526315789473 - nodes in this community are weakly interconnected._