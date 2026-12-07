# Graph Report - sigd-sistema  (2026-12-06)

## Corpus Check
- 376 files · ~392,659 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 63 file(s) not represented in the graph (top: (none) 25, .dot 25, .scss 3)

## Summary
- 2259 nodes · 4543 edges · 207 communities (61 shown, 146 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 551 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `82e7d315`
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
- Usuario
- Login · pruebas de la API (acceso, código y activación)
- CI y arranque de Django
- Front · arranque e interceptor HTTP
- build-adrs.py
- RepositorioDocentesDjango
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
- identidad/servicios.py
- Identidad · roles, asignaciones y errores
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- migraciones.js
- ServicioActivacionTest
- sesion.service.ts
- sesion/reglas-contrasena.ts
- Docente
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- RepositorioUsuariosMemoria
- Backend · endpoint de salud
- RepositorioDocentesMemoria
- sigd.js
- EventoAuditoria
- ActualizarTest
- RepositorioMemoria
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
- VistaAccesoPublica
- enmascarar_correo
- CuentaActivaConRolTest
- crearModeloSolicitudes
- _Casos
- ListarConRolesTest
- ids.py
- GestorUsuarios
- ConVigencia
- Asignacion
- ListaConsultasFijasTest
- base.py
- idOf
- opciones
- PeriodosPage
- 0003_datos_iniciales.py
- .opciones
- 0002_categorias_iniciales.py
- 0006_correo_sin_mayusculas.py
- 0007_roles_iniciales.py
- 0009_roles_secretarias.py
- errores.py
- RepositorioPeriodosMemoria
- UsuarioSerializer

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
- `input()` --calls--> `esc()`  [EXTRACTED]
  modulos/administracion/src/modules/admin/app.js → modulos/administracion/src/core/utilidades.js
- `select()` --calls--> `esc()`  [EXTRACTED]
  modulos/administracion/src/modules/admin/app.js → modulos/administracion/src/core/utilidades.js
- `nxApp()` --indirect_call--> `includes()`  [INFERRED]
  modulos/administracion/src/modules/admin/app.js → modulos/administracion/src/core/utilidades.js
- `nxApp()` --indirect_call--> `fmt()`  [INFERRED]
  modulos/administracion/src/modules/admin/app.js → modulos/administracion/src/core/utilidades.js
- `nxApp()` --indirect_call--> `idOf()`  [INFERRED]
  modulos/administracion/src/modules/admin/app.js → modulos/administracion/src/core/utilidades.js

## Import Cycles
- None detected.

## Communities (207 total, 146 thin omitted)

### Community 0 - "ayudantes.mjs"
Cohesion: 0.05
Nodes (36): entrar(), VISTAS, CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), entrar() (+28 more)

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
Cohesion: 0.14
Nodes (5): Periodo, Meta, RepositorioPeriodos, ServicioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Docentes · modelos y repositorios (Chen V2)"
Cohesion: 0.05
Nodes (21): EstadoRegistro, ModeloBase, Meta, CategoriaDocente, Meta, RepositoriosMemoriaTest, Campus, Meta (+13 more)

### Community 16 - "Usuario"
Cohesion: 0.07
Nodes (11): Ficha, id_de(), revisar(), _vigente_o_actual(), Usuario, Meta, RepositorioUsuarios, Edicion (+3 more)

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
Cohesion: 0.12
Nodes (3): cover(), center(), P()

### Community 21 - "RepositorioDocentesDjango"
Cohesion: 0.12
Nodes (3): RepositorioDocentesDjango, RepositoriosDjangoTest, RepositorioEstructuraDjango

### Community 22 - "Front · rutas, guards y módulo activo"
Cohesion: 0.11
Nodes (9): ModuloActivoService, ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, BarraSuperior, MenuLateral (+1 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "app.js"
Cohesion: 0.14
Nodes (15): FUENTE_CUENTAS, esc(), estadoDeVentana(), fechaDMA(), fmt(), stateTag(), nxFormulario(), pintar() (+7 more)

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.11
Nodes (11): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006 (+3 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.13
Nodes (13): Alcance, EstadoCaptura, EstadoDocumento, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo, TipoDocumento (+5 more)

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

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.31
Nodes (5): PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "Login · desafíos en memoria (pruebas)"
Cohesion: 0.15
Nodes (3): RepositorioDesafiosMemoria, Codigos, Reloj

### Community 35 - "Identidad · lista e historial de usuarios"
Cohesion: 0.11
Nodes (7): _con_fines(), Detalle, _estado(), FichaListada, _historial_de_estados(), Movimiento, HistorialTest

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "identidad/servicios.py"
Cohesion: 0.07
Nodes (8): Migration, atomico(), Migration, Migration, Migration, Migration, Migration, generar_codigo_seguro()

### Community 40 - "Identidad · roles, asignaciones y errores"
Cohesion: 0.11
Nodes (6): NoEncontrado, ReglaNegocio, AsignacionRol, Meta, Rol, Meta

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.11
Nodes (22): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearVistaSolicitudes(), pintarDetalle() (+14 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "migraciones.js"
Cohesion: 0.31
Nodes (6): NXD, enrichDemoSeed(), makeSeed(), CLAVE_BD, crearAlmacenLocal(), cargar()

### Community 45 - "sesion.service.ts"
Cohesion: 0.19
Nodes (8): ErrorAcceso, NOMBRE_ROL, desafioGuard(), EstadoDesafio, minutosEnPalabras(), mmss(), relojPorSegundo(), segundosHasta()

### Community 46 - "sesion/reglas-contrasena.ts"
Cohesion: 0.12
Nodes (6): COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), CrearContrasenaPage, RestablecerPage

### Community 47 - "Docente"
Cohesion: 0.10
Nodes (7): Adscripcion, Meta, Docente, Meta, RepositorioDocentes, Command, _dar_ficha()

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.18
Nodes (10): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+2 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.15
Nodes (4): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest, SembrarDemoFichaTest

### Community 51 - "RepositorioUsuariosMemoria"
Cohesion: 0.12
Nodes (9): _error_de_duplicado(), RepositorioUsuariosMemoria, ServicioUsuarios, ficha_de_prueba(), FichaDePrueba, _cuenta(), _cuenta(), _cuenta() (+1 more)

### Community 54 - "sigd.js"
Cohesion: 0.16
Nodes (12): NxApi, NX, isActive(), MOD, nav(), navItems(), NAVS, open() (+4 more)

### Community 64 - "EventoAuditoria"
Cohesion: 0.10
Nodes (10): EventoAuditoria, Meta, RepositorioBitacora, RepositorioBitacoraDjango, RepositorioBitacoraMemoria, BitacoraDjangoTest, BitacoraMemoriaTest, _Casos (+2 more)

### Community 162 - "RepositorioDjango"
Cohesion: 0.20
Nodes (3): RepositorioDjango, RepositorioPeriodosDjango, RepositorioDesafiosDjango

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 164 - "AltaUsuarioTest"
Cohesion: 0.06
Nodes (3): redactar_invitacion(), EditarUsuarioTest, AltaUsuarioTest

### Community 165 - "Identidad · pruebas de la API de alta de usuarios"
Cohesion: 0.07
Nodes (5): _alta(), AltaUsuarioApiTest, EditarUsuarioApiTest, FichaApiTest, ListaUsuariosApiTest

### Community 170 - "permisos.py"
Cohesion: 0.18
Nodes (4): acceso_a_modulo(), has_permission(), PerfilSesion, ServicioSesion

### Community 172 - "crear_servicio_acceso"
Cohesion: 0.17
Nodes (7): ActivacionView, DatosInvalidos, _desafio(), RecuperacionView, RestablecerView, _validar(), crear_servicio_acceso()

### Community 173 - "modulo-administracion.ts"
Cohesion: 0.22
Nodes (5): cargarModulo(), ModuloAdministracion, ADR-0006, Window, Marca

### Community 175 - "cuenta"
Cohesion: 0.18
Nodes (5): cuenta(), detalle(), UsuarioDetalleView, UsuariosView, crear_servicio_usuarios()

### Community 176 - "identidad/api/urls.py"
Cohesion: 0.16
Nodes (4): AccesoView, OpcionesUsuariosView, _servicio_sesion(), SesionView

### Community 179 - "VistaAccesoPublica"
Cohesion: 0.25
Nodes (3): ActivarView, DemasiadasSolicitudes, VistaAccesoPublica

### Community 182 - "crearModeloSolicitudes"
Cohesion: 0.23
Nodes (11): esFechaValida(), fechaLegible(), crearModeloSolicitudes(), ejecutarGestion(), registrarNueva(), revisarGestion(), revisarNueva(), v39ApplyRequest() (+3 more)

### Community 192 - "idOf"
Cohesion: 0.36
Nodes (8): idOf(), crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006, normalizeLegacyRelations(), v41Initialize(), guardarCuenta()

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 937 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **146 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Usuario` connect `Usuario` to `Login · dominio y correo`, `Docentes · modelos y repositorios (Chen V2)`, `RepositorioDocentesDjango`, `ServicioAccesoTest`, `ServicioAcceso`, `Login · desafíos en memoria (pruebas)`, `RepositorioUsuariosDjango`, `Identidad · lista e historial de usuarios`, `AltaUsuarioTest`, `Identidad · pruebas de la API de alta de usuarios`, `identidad/servicios.py`, `Identidad · roles, asignaciones y errores`, `ServicioAccesoDjangoTest`, `CrearConRolTest`, `Docente`, `Login · cuenta demo que se reinicia`, `RepositorioUsuariosMemoria`, `CuentaActivaConRolTest`, `ListarConRolesTest`, `ListaConsultasFijasTest`, `EventoAuditoria`, `ActualizarTest`, `AltaCompletaTest`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `Usuario` (e.g. with `BitacoraDjangoTest` and `BitacoraMemoriaTest`) actually correct?**
  _`Usuario` has 30 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `ayudantes.mjs` be split into smaller, more focused modules?**
  _Cohesion score 0.05389876880984952 - nodes in this community are weakly interconnected._
- **Why does `NX` connect `sigd.js` to `host.js`, `nxApp`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `Rol` (e.g. with `TablasChenTest` and `Command`) actually correct?**
  _`Rol` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `Identidad · serializers de la API` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._