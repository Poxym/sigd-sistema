# Graph Report - sigd-sistema  (2026-12-06)

## Corpus Check
- 375 files · ~392,274 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 63 file(s) not represented in the graph (top: (none) 25, .dot 25, .scss 3)

## Summary
- 2255 nodes · 4524 edges · 204 communities (60 shown, 144 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 551 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e12b2868`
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
- Docentes · modelos y repositorios (Chen V2)
- Identidad · usuarios, repositorio y servicio
- Login · pruebas de la API (acceso, código y activación)
- CI y arranque de Django
- Front · arranque e interceptor HTTP
- build-adrs.py
- Identidad · opciones y armado del servicio
- Front · rutas, guards y módulo activo
- Admin · paquete y build
- app.js
- crearModeloPeriodos
- Backend · enums y exportación
- ServicioAccesoTest
- nxApp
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
- sesion/reglas-contrasena.ts
- .editar
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- crearVistaDialogosSolicitudes
- Backend · endpoint de salud
- ficha_de_prueba.py
- sigd.js
- EventoAuditoria
- ActualizarTest
- usuarios-sigd.spec.mjs
- AltaCompletaTest
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- RepositorioDjango
- Herramientas · diagrama E-R (generate-er.cjs)
- AltaUsuarioTest
- Identidad · pruebas de la API de alta de usuarios
- ComposicionValidator
- ServicioAccesoDjangoTest
- AccesoPage
- host.js
- permisos.py
- SesionTest
- crear_servicio_acceso
- modulo-administracion.ts
- CrearConRolTest
- cuenta
- identidad/api/urls.py
- PeriodosApiTest
- Identidad · pruebas de los roles iniciales
- DemasiadasSolicitudes
- enmascarar_correo
- CuentaActivaConRolTest
- repositorio.spec.mjs
- _Casos
- ListarConRolesTest
- accesibilidad.spec.mjs
- GestorUsuarios
- ConVigencia
- Asignacion
- ListaConsultasFijasTest
- capturas.spec.mjs
- tipografia.spec.mjs
- opciones
- PeriodosPage
- flujos.spec.mjs
- 0003_datos_iniciales.py
- encabezado.spec.mjs
- 0002_categorias_iniciales.py
- 0006_correo_sin_mayusculas.py
- 0007_roles_iniciales.py
- 0009_roles_secretarias.py
- diferencias
- diferencias

## God Nodes (most connected - your core abstractions)
1. `Usuario` - 92 edges
2. `Rol` - 52 edges
3. `nxApp()` - 51 edges
4. `RepositorioUsuariosMemoria` - 42 edges
5. `RepositorioUsuariosDjango` - 40 edges
6. `ServicioUsuarios` - 39 edges
7. `@angular/core` - 38 edges
8. `ServicioAccesoTest` - 34 edges
9. `SesionService` - 34 edges
10. `Docente` - 32 edges

## Surprising Connections (you probably didn't know these)
- `entrarAUsuarios()` --calls--> `enviarAcceso()`  [EXTRACTED]
  modulos/administracion/tests/usuarios-sigd.spec.mjs → modulos/administracion/tests/ayudantes.mjs
- `render()` --indirect_call--> `irConFiltro()`  [INFERRED]
  modulos/administracion/src/modules/admin/inicio/controlador.js → modulos/administracion/src/modules/admin/app.js
- `init()` --indirect_call--> `navigate()`  [INFERRED]
  modulos/administracion/src/modules/admin/inicio/controlador.js → modulos/administracion/src/modules/admin/app.js
- `AccesoView` --uses--> `AccesoSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py
- `ActivacionView` --uses--> `ActivacionSerializer`  [INFERRED]
  backend/apps/identidad/api/views.py → backend/apps/identidad/api/serializers.py

## Import Cycles
- None detected.

## Communities (204 total, 144 thin omitted)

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
Cohesion: 0.10
Nodes (17): invitadoGuard(), moduloGuard(), sesionGuard(), ActivarPage, CampoCodigo, soloDigitos(), errorDeCorreo(), falloDeCodigo() (+9 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Login · repositorio de sesión (http y demo)"
Cohesion: 0.09
Nodes (7): CredencialesAcceso, Desafio, Perfil, fallo(), SesionHttpRepository, SesionMemoriaRepository, SesionRepository

### Community 8 - "Login · dominio y correo"
Cohesion: 0.14
Nodes (13): ConflictoVersion, ErrorDominio, SinPermiso, redactar_codigo(), CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, CorreoNoEnviado (+5 more)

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
Cohesion: 0.07
Nodes (26): crearControladorUsuarios(), abrir(), dibujarPermisos(), guardar(), guardarEnSigd(), importar(), init(), recargar() (+18 more)

### Community 13 - "Backend · repositorio genérico y periodos"
Cohesion: 0.06
Nodes (8): Repositorio, RepositorioMemoria, Periodo, Meta, RepositorioPeriodos, RepositorioPeriodosMemoria, ServicioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Docentes · modelos y repositorios (Chen V2)"
Cohesion: 0.04
Nodes (25): EstadoRegistro, ModeloBase, Meta, Adscripcion, Meta, CategoriaDocente, Meta, Docente (+17 more)

### Community 16 - "Identidad · usuarios, repositorio y servicio"
Cohesion: 0.06
Nodes (14): Command, Usuario, Meta, _error_de_duplicado(), RepositorioUsuarios, RepositorioUsuariosMemoria, _normalizar(), ServicioUsuarios (+6 more)

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "CI y arranque de Django"
Cohesion: 0.07
Nodes (35): defaults, env, runs-on, services, steps, run, DJANGO_SETTINGS_MODULE, POSTGRES_DB (+27 more)

### Community 19 - "Front · arranque e interceptor HTTP"
Cohesion: 0.13
Nodes (16): App, appConfig, routes, API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO (+8 more)

### Community 20 - "build-adrs.py"
Cohesion: 0.05
Nodes (7): uuid7(), Migration, env(), env_bool(), cover(), center(), P()

### Community 21 - "Identidad · opciones y armado del servicio"
Cohesion: 0.06
Nodes (7): atomico(), Opciones, RepositorioEstructuraDjango, redactar_invitacion(), crear_servicio_usuarios(), generar_codigo_seguro(), OpcionesUsuario

### Community 22 - "Front · rutas, guards y módulo activo"
Cohesion: 0.11
Nodes (9): ModuloActivoService, ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, BarraSuperior, MenuLateral (+1 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "app.js"
Cohesion: 0.13
Nodes (17): FUENTE_CUENTAS, esc(), esFechaValida(), fechaDMA(), fechaLegible(), fmt(), stateTag(), input() (+9 more)

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.11
Nodes (12): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006 (+4 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.13
Nodes (13): Alcance, EstadoCaptura, EstadoDocumento, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo, TipoDocumento (+5 more)

### Community 28 - "nxApp"
Cohesion: 0.13
Nodes (16): nxApp(), fillPeriods(), irConFiltro(), navigate(), render(), renderAudit(), renderCatalogs(), renderHome() (+8 more)

### Community 29 - "ServicioAcceso"
Cohesion: 0.11
Nodes (5): DesafioVerificacion, Meta, RepositorioDesafios, hash_codigo(), ServicioAcceso

### Community 30 - "Admin · reglas de Usuarios y Catálogos"
Cohesion: 0.08
Nodes (26): hoyLocal(), idOf(), includes(), crearModeloCatalogos(), coincide(), guardarRegistro(), historialRelacion(), revisar() (+18 more)

### Community 31 - "Admin · adaptador HTTP de cuentas"
Cohesion: 0.18
Nodes (17): CODIGO_DE, crearCuentasHttp(), darDeAlta(), detalle(), editar(), enviar(), fallo(), leer() (+9 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.17
Nodes (6): manejador_errores(), PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "Login · desafíos en memoria (pruebas)"
Cohesion: 0.15
Nodes (3): RepositorioDesafiosMemoria, Codigos, Reloj

### Community 35 - "Identidad · lista e historial de usuarios"
Cohesion: 0.11
Nodes (7): _con_fines(), Detalle, _estado(), FichaListada, _historial_de_estados(), Movimiento, HistorialTest

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "django_db"
Cohesion: 0.13
Nodes (9): Migration, Migration, Migration, Migration, Migration, Migration, Migration, Migration (+1 more)

### Community 40 - "Identidad · roles, asignaciones y errores"
Cohesion: 0.10
Nodes (6): NoEncontrado, ReglaNegocio, AsignacionRol, Meta, Rol, Meta

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.11
Nodes (17): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearModeloSolicitudes(), ejecutarGestion() (+9 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "migraciones.js"
Cohesion: 0.18
Nodes (12): NXD, enrichDemoSeed(), makeSeed(), CLAVE_BD, crearAlmacenLocal(), cargar(), crearRepositorio(), ADR-0006 (+4 more)

### Community 45 - "sesion.service.ts"
Cohesion: 0.19
Nodes (8): ErrorAcceso, NOMBRE_ROL, desafioGuard(), EstadoDesafio, minutosEnPalabras(), mmss(), relojPorSegundo(), segundosHasta()

### Community 46 - "sesion/reglas-contrasena.ts"
Cohesion: 0.12
Nodes (6): COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), CrearContrasenaPage, RestablecerPage

### Community 47 - ".editar"
Cohesion: 0.12
Nodes (7): Ficha, id_de(), revisar(), _vigente_o_actual(), Edicion, pedido(), valor()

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

### Community 53 - "ficha_de_prueba.py"
Cohesion: 0.13
Nodes (3): RepositorioDocentesMemoria, RepositorioEstructuraMemoria, FichaDePrueba

### Community 54 - "sigd.js"
Cohesion: 0.16
Nodes (12): NxApi, NX, isActive(), MOD, nav(), navItems(), NAVS, open() (+4 more)

### Community 64 - "EventoAuditoria"
Cohesion: 0.09
Nodes (10): EventoAuditoria, Meta, RepositorioBitacora, RepositorioBitacoraDjango, RepositorioBitacoraMemoria, BitacoraDjangoTest, BitacoraMemoriaTest, _Casos (+2 more)

### Community 76 - "usuarios-sigd.spec.mjs"
Cohesion: 0.14
Nodes (11): avisos(), ELENA, entrarAUsuarios(), HISTORIAL_LUIS, IXT, limpio(), LISTA, OPCIONES (+3 more)

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 165 - "Identidad · pruebas de la API de alta de usuarios"
Cohesion: 0.07
Nodes (5): _alta(), AltaUsuarioApiTest, EditarUsuarioApiTest, FichaApiTest, ListaUsuariosApiTest

### Community 170 - "permisos.py"
Cohesion: 0.20
Nodes (4): acceso_a_modulo(), has_permission(), PerfilSesion, ServicioSesion

### Community 172 - "crear_servicio_acceso"
Cohesion: 0.13
Nodes (10): ActivacionView, ActivarView, DatosInvalidos, _desafio(), RecuperacionView, ReenviarCodigoView, RestablecerView, _validar() (+2 more)

### Community 173 - "modulo-administracion.ts"
Cohesion: 0.22
Nodes (5): cargarModulo(), ModuloAdministracion, ADR-0006, Window, Marca

### Community 175 - "cuenta"
Cohesion: 0.15
Nodes (4): cuenta(), detalle(), UsuarioSerializer, UsuarioDetalleView

### Community 176 - "identidad/api/urls.py"
Cohesion: 0.15
Nodes (5): AccesoView, OpcionesUsuariosView, _servicio_sesion(), SesionView, UsuariosView

### Community 191 - "capturas.spec.mjs"
Cohesion: 0.33
Nodes (3): entrar(), PANTALLAS, VISTAS

### Community 197 - "encabezado.spec.mjs"
Cohesion: 0.50
Nodes (3): ANCHOS, entrar(), VISTAS

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 937 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **144 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Usuario` connect `Identidad · usuarios, repositorio y servicio` to `Login · dominio y correo`, `Docentes · modelos y repositorios (Chen V2)`, `Identidad · opciones y armado del servicio`, `ServicioAccesoTest`, `ServicioAcceso`, `Login · desafíos en memoria (pruebas)`, `RepositorioUsuariosDjango`, `Identidad · lista e historial de usuarios`, `Identidad · pruebas de la API de alta de usuarios`, `ServicioAccesoDjangoTest`, `Identidad · roles, asignaciones y errores`, `CrearConRolTest`, `.editar`, `Login · cuenta demo que se reinicia`, `CuentaActivaConRolTest`, `ListarConRolesTest`, `ListaConsultasFijasTest`, `EventoAuditoria`, `ActualizarTest`, `AltaCompletaTest`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `Usuario` (e.g. with `BitacoraDjangoTest` and `BitacoraMemoriaTest`) actually correct?**
  _`Usuario` has 30 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `Identidad · serializers de la API` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `Rol` connect `Identidad · roles, asignaciones y errores` to `ActualizarTest`, `RepositorioUsuariosDjango`, `Identidad · lista e historial de usuarios`, `AltaUsuarioTest`, `Identidad · pruebas de la API de alta de usuarios`, `MovimientosTest`, `Login · dominio y correo`, `AltaCompletaTest`, `CrearConRolTest`, `Docentes · modelos y repositorios (Chen V2)`, `Identidad · usuarios, repositorio y servicio`, `Identidad · opciones y armado del servicio`, `CuentaActivaConRolTest`, `ListarConRolesTest`, `ListaConsultasFijasTest`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Rol` (e.g. with `TablasChenTest` and `Command`) actually correct?**
  _`Rol` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `bitacora/index.js` be split into smaller, more focused modules?**
  _Cohesion score 0.14210526315789473 - nodes in this community are weakly interconnected._