# Graph Report - sigd-sistema  (2026-12-07)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2447 nodes · 4997 edges · 210 communities (77 shown, 133 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 571 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6b2b11b9`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ayudantes.mjs
- Identidad · serializers de la API
- host.js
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
- ficha_de_prueba.py
- Rol
- Login · pruebas de la API (acceso, código y activación)
- run
- Front · arranque e interceptor HTTP
- build-adrs.py
- test_repositorios.py
- Front · rutas, guards y módulo activo
- Admin · paquete y build
- app.js
- crearModeloPeriodos
- Backend · enums y exportación
- ServicioAccesoTest
- nxApp
- DesafioVerificacion
- Admin · reglas de Usuarios y Catálogos
- Admin · adaptador HTTP de cuentas
- Backend · manejador de errores y API de periodos
- .editar
- RepositorioUsuariosDjango
- Identidad · lista e historial de usuarios
- Front · servicio de sesión
- MovimientosTest
- Herramientas · PDF (pdf.cjs)
- estructura/repositorios.py
- ConVigencia
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- migraciones.js
- RepositorioUsuariosMemoria
- modulo-vicerrectoria.ts
- RestablecerPage
- Docente
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- crearVistaDialogosSolicitudes
- Backend · endpoint de salud
- crearMotorVicerrectoria
- Reportes · simulación y modelo del tablero (front)
- EventoAuditoria
- Usuario
- idOf
- AltaCompletaTest
- RepositorioDjango
- ids.py
- check_contract.py
- Reportes · padrón: servicio y repositorios
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- PadronApiTest
- RepositorioDocentesDjango
- Herramientas · diagrama E-R (generate-er.cjs)
- AltaUsuarioTest
- Identidad · pruebas de la API de alta de usuarios
- ComposicionValidator
- Campus
- base.py
- sesion/reglas-contrasena.ts
- Reportes · API del padrón y permiso de módulo
- SesionTest
- crear_servicio_acceso
- modulo-administracion.ts
- estructura/repositorios.py
- cuenta
- identidad/api/urls.py
- usuarios-sigd.spec.mjs
- Identidad · pruebas de los roles iniciales
- Adscripcion
- Carrera
- CuentaActivaConRolTest
- .dar_de_alta
- ficha.py
- ListarConRolesTest
- RepositorioPadronMemoria
- GestorUsuarios
- ActivacionApiTest
- app.config.ts
- ListaConsultasFijasTest
- crearControladorCatalogos
- steps
- VistaAccesoPublica
- PeriodosPage
- postgres
- repositorio.spec.mjs
- accesibilidad.spec.mjs
- Asignacion
- backend
- capturas.spec.mjs
- tipografia.spec.mjs
- PeriodosApiTest
- opciones
- flujos.spec.mjs
- encabezado.spec.mjs
- diferencias
- diferencias

## God Nodes (most connected - your core abstractions)
1. `Usuario` - 94 edges
2. `crearMotorVicerrectoria()` - 70 edges
3. `Rol` - 56 edges
4. `nxApp()` - 51 edges
5. `RepositorioUsuariosMemoria` - 43 edges
6. `@angular/core` - 41 edges
7. `RepositorioUsuariosDjango` - 40 edges
8. `SesionService` - 35 edges
9. `ServicioAccesoTest` - 34 edges
10. `Docente` - 33 edges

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

## Communities (210 total, 133 thin omitted)

### Community 0 - "ayudantes.mjs"
Cohesion: 0.24
Nodes (10): CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), ADR-0006, NOCHE, CAMPOS (+2 more)

### Community 1 - "Identidad · serializers de la API"
Cohesion: 0.12
Nodes (9): AccesoSerializer, ActivacionSerializer, ActivarSerializer, AltaUsuarioSerializer, DesafioIdSerializer, EdicionUsuarioSerializer, RecuperacionSerializer, RestablecerSerializer (+1 more)

### Community 2 - "host.js"
Cohesion: 0.05
Nodes (23): NxApi, crearControladorBitacora(), exportar(), init(), render(), ADR-0006, nxBitacora(), crearModeloBitacora() (+15 more)

### Community 3 - "Config Angular (angular.json)"
Cohesion: 0.04
Nodes (47): build, serve, test, builder, configurations, defaultConfiguration, options, cli (+39 more)

### Community 4 - "Docker Compose (con Mailpit)"
Cohesion: 0.04
Nodes (46): build, command, depends_on, env_file, environment, ports, volumes, context (+38 more)

### Community 5 - "@angular/core"
Cohesion: 0.09
Nodes (17): AccesoPage, ActivarPage, CampoCodigo, soloDigitos(), errorDeCorreo(), falloDeCodigo(), leerError(), EstadoDesafio (+9 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Login · repositorio de sesión (http y demo)"
Cohesion: 0.09
Nodes (8): Desafio, Perfil, DesafioDemo, enmascararCorreo(), fallo(), SesionHttpRepository, SesionMemoriaRepository, SesionRepository

### Community 8 - "Login · dominio y correo"
Cohesion: 0.07
Nodes (18): ConflictoVersion, ErrorDominio, NoEncontrado, SinPermiso, atomico(), redactar_codigo(), redactar_invitacion(), CodigoExpirado (+10 more)

### Community 9 - "Front · repositorios y Administración"
Cohesion: 0.20
Nodes (6): PeriodosHttpRepository, PeriodosMemoriaRepository, PeriodosRepository, NuevoPeriodo, Periodo, EncabezadoPagina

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
Cohesion: 0.11
Nodes (6): Periodo, Meta, RepositorioPeriodos, RepositorioPeriodosMemoria, ServicioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.12
Nodes (14): ADR-0006, nxCatalogos(), crearVistaCatalogos(), etiquetas(), fila(), pintarLista(), crearVistaDialogosCatalogos(), abrirCatalogo() (+6 more)

### Community 15 - "ficha_de_prueba.py"
Cohesion: 0.15
Nodes (3): _orden_categorias(), RepositorioDocentesMemoria, FichaDePrueba

### Community 16 - "Rol"
Cohesion: 0.14
Nodes (5): ReglaNegocio, AsignacionRol, Meta, Rol, Meta

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.11
Nodes (8): AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo(), RecuperacionTest

### Community 18 - "run"
Cohesion: 0.22
Nodes (10): defaults, run, defaults, runs-on, jobs, frontend, modulo-administracion, defaults (+2 more)

### Community 19 - "Front · arranque e interceptor HTTP"
Cohesion: 0.16
Nodes (13): API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, CredencialesAcceso, ErrorAcceso, CODIGO_DEMO (+5 more)

### Community 20 - "build-adrs.py"
Cohesion: 0.11
Nodes (3): cover(), center(), P()

### Community 21 - "test_repositorios.py"
Cohesion: 0.12
Nodes (5): _Casos, RepositoriosMemoriaTest, Universidad, Meta, RepositorioEstructuraMemoria

### Community 22 - "Front · rutas, guards y módulo activo"
Cohesion: 0.09
Nodes (15): ModuloActivoService, ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, invitadoGuard(), moduloGuard() (+7 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "app.js"
Cohesion: 0.17
Nodes (14): FUENTE_CUENTAS, esc(), esFechaValida(), fechaDMA(), fechaLegible(), fmt(), stateTag(), nxFormulario() (+6 more)

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.11
Nodes (12): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006 (+4 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.25
Nodes (6): FormatoExportacion, Archivo, DatosExportacion, Exportable, Exportador, ServicioExportacion

### Community 27 - "ServicioAccesoTest"
Cohesion: 0.05
Nodes (9): DesafioEmitido, RepositorioDesafiosMemoria, enmascarar_correo(), ServicioAcceso, Codigos, Reloj, ServicioAccesoDjangoTest, ServicioAccesoTest (+1 more)

### Community 28 - "nxApp"
Cohesion: 0.11
Nodes (18): nxApp(), fillPeriods(), input(), irConFiltro(), navigate(), render(), renderAudit(), renderCatalogs() (+10 more)

### Community 29 - "DesafioVerificacion"
Cohesion: 0.15
Nodes (3): DesafioVerificacion, Meta, RepositorioDesafios

### Community 30 - "Admin · reglas de Usuarios y Catálogos"
Cohesion: 0.13
Nodes (15): hoyLocal(), revisarNueva(), crearModeloUsuarios(), guardarCuenta(), historialAdscripcion(), historialCarrera(), importarCSV(), parseUserCSV() (+7 more)

### Community 31 - "Admin · adaptador HTTP de cuentas"
Cohesion: 0.16
Nodes (18): CODIGO_DE, crearCuentasHttp(), darDeAlta(), detalle(), editar(), enviar(), fallo(), leer() (+10 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.31
Nodes (5): PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 34 - "RepositorioUsuariosDjango"
Cohesion: 0.10
Nodes (5): RepositorioUsuariosDjango, ActualizarTest, BusquedasTest, CrearConRolTest, _usuario()

### Community 35 - "Identidad · lista e historial de usuarios"
Cohesion: 0.11
Nodes (7): _con_fines(), Detalle, _estado(), FichaListada, _historial_de_estados(), Movimiento, HistorialTest

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "estructura/repositorios.py"
Cohesion: 0.05
Nodes (14): Migration, Migration, Migration, Migration, Migration, Migration, Migration, Migration (+6 more)

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.09
Nodes (20): includes(), coincide(), crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes() (+12 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "migraciones.js"
Cohesion: 0.31
Nodes (6): NXD, enrichDemoSeed(), makeSeed(), CLAVE_BD, crearAlmacenLocal(), cargar()

### Community 45 - "modulo-vicerrectoria.ts"
Cohesion: 0.20
Nodes (8): VicerrectoriaHttpRepository, VicerrectoriaMemoriaRepository, VicerrectoriaRepository, ModuloVicerrectoria, PANTALLAS, RESTRINGIDAS_SECRETARIA, rolDelTablero(), rxjs

### Community 47 - "Docente"
Cohesion: 0.15
Nodes (6): Docente, Meta, ServicioUsuarios, ficha_de_prueba(), _cuenta(), ListaUsuariosTest

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.15
Nodes (11): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+3 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.15
Nodes (4): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest, SembrarDemoFichaTest

### Community 51 - "crearVistaDialogosSolicitudes"
Cohesion: 0.32
Nodes (12): crearVistaDialogosSolicitudes(), openRequest(), openRequestDetail(), v39AvailableTypes(), v39BindTarget(), v39ShowCurrent(), v39TargetFields(), v39UpdateField() (+4 more)

### Community 53 - "crearMotorVicerrectoria"
Cohesion: 0.08
Nodes (67): crearMotorVicerrectoria(), abrirDrawer(), accion(), active(), agrupar(), allowed(), aplicarAvanzadas(), aplicarColumnas() (+59 more)

### Community 54 - "Reportes · simulación y modelo del tablero (front)"
Cohesion: 0.07
Nodes (30): ACTIVIDADES, datosDesdePadron(), estadoPara(), generador(), periodosParaComparar(), SEMESTRES, simularDocente(), ana (+22 more)

### Community 64 - "EventoAuditoria"
Cohesion: 0.12
Nodes (9): EventoAuditoria, Meta, RepositorioBitacora, RepositorioBitacoraDjango, RepositorioBitacoraMemoria, BitacoraDjangoTest, BitacoraMemoriaTest, _Casos (+1 more)

### Community 65 - "Usuario"
Cohesion: 0.10
Nodes (5): Usuario, Meta, RepositorioUsuarios, _cuenta(), _cuenta()

### Community 76 - "idOf"
Cohesion: 0.16
Nodes (14): idOf(), crearModeloCatalogos(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion(), v40RecordDirectHistory(), ADR-0006 (+6 more)

### Community 104 - "RepositorioDjango"
Cohesion: 0.09
Nodes (5): Repositorio, RepositorioDjango, RepositorioMemoria, RepositorioPeriodosDjango, RepositorioDesafiosDjango

### Community 105 - "ids.py"
Cohesion: 0.15
Nodes (3): nuevo_id(), uuid7(), Migration

### Community 109 - "Reportes · padrón: servicio y repositorios"
Cohesion: 0.12
Nodes (7): CampusOferta, DocentePadron, RepositorioPadron, RepositorioPadronDjango, Padron, ServicioReportes, _docente()

### Community 162 - "RepositorioDocentesDjango"
Cohesion: 0.13
Nodes (3): RepositorioDocentesDjango, RepositoriosDjangoTest, RepositorioEstructuraDjango

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 165 - "Identidad · pruebas de la API de alta de usuarios"
Cohesion: 0.07
Nodes (5): _alta(), AltaUsuarioApiTest, EditarUsuarioApiTest, FichaApiTest, ListaUsuariosApiTest

### Community 167 - "Campus"
Cohesion: 0.09
Nodes (9): ModeloBase, Meta, CategoriaDocente, Meta, Campus, Meta, TablasChenTest, Command (+1 more)

### Community 169 - "sesion/reglas-contrasena.ts"
Cohesion: 0.16
Nodes (6): COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), ReglasContrasena, CrearContrasenaPage

### Community 170 - "Reportes · API del padrón y permiso de módulo"
Cohesion: 0.10
Nodes (8): manejador_errores(), acceso_a_modulo(), has_permission(), PerfilSesion, ServicioSesion, padron(), PadronView, crear_servicio_reportes()

### Community 172 - "crear_servicio_acceso"
Cohesion: 0.17
Nodes (7): DatosInvalidos, _desafio(), RecuperacionView, ReenviarCodigoView, RestablecerView, _validar(), crear_servicio_acceso()

### Community 173 - "modulo-administracion.ts"
Cohesion: 0.28
Nodes (4): cargarModulo(), ModuloAdministracion, ADR-0006, Window

### Community 174 - "estructura/repositorios.py"
Cohesion: 0.16
Nodes (10): Alcance, EstadoCaptura, EstadoDocumento, EstadoRegistro, EstadoSeccion, EstadoUsuario, Modulo, TipoDocumento (+2 more)

### Community 175 - "cuenta"
Cohesion: 0.13
Nodes (6): cuenta(), detalle(), UsuarioSerializer, UsuarioDetalleView, UsuariosView, crear_servicio_usuarios()

### Community 176 - "identidad/api/urls.py"
Cohesion: 0.16
Nodes (4): AccesoView, OpcionesUsuariosView, _servicio_sesion(), SesionView

### Community 177 - "usuarios-sigd.spec.mjs"
Cohesion: 0.14
Nodes (11): avisos(), ELENA, entrarAUsuarios(), HISTORIAL_LUIS, IXT, limpio(), LISTA, OPCIONES (+3 more)

### Community 179 - "Adscripcion"
Cohesion: 0.17
Nodes (3): Adscripcion, Meta, RepositorioDocentes

### Community 180 - "Carrera"
Cohesion: 0.10
Nodes (5): Carrera, Meta, Opciones, RepositorioEstructura, OpcionesUsuario

### Community 183 - "ficha.py"
Cohesion: 0.21
Nodes (6): Ficha, id_de(), revisar(), _vigente_o_actual(), pedido(), valor()

### Community 188 - "app.config.ts"
Cohesion: 0.25
Nodes (5): App, appConfig, routes, proveerRepositorio(), environment

### Community 191 - "crearControladorCatalogos"
Cohesion: 0.36
Nodes (7): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006

### Community 192 - "steps"
Cohesion: 0.33
Nodes (9): steps, steps, steps, name, run, uses, with, node-version (+1 more)

### Community 193 - "VistaAccesoPublica"
Cohesion: 0.25
Nodes (3): ActivarView, DemasiadasSolicitudes, VistaAccesoPublica

### Community 195 - "postgres"
Cohesion: 0.25
Nodes (8): POSTGRES_DB, POSTGRES_PASSWORD, POSTGRES_USER, env, image, options, ports, postgres

### Community 199 - "backend"
Cohesion: 0.33
Nodes (6): env, runs-on, services, DJANGO_SETTINGS_MODULE, POSTGRES_HOST, backend

### Community 201 - "capturas.spec.mjs"
Cohesion: 0.33
Nodes (3): entrar(), PANTALLAS, VISTAS

### Community 206 - "encabezado.spec.mjs"
Cohesion: 0.50
Nodes (3): ANCHOS, entrar(), VISTAS

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 989 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **133 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NX` connect `host.js` to `nxApp`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `Usuario` (e.g. with `BitacoraDjangoTest` and `BitacoraMemoriaTest`) actually correct?**
  _`Usuario` has 30 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `Identidad · serializers de la API` be split into smaller, more focused modules?**
  _Cohesion score 0.11956521739130435 - nodes in this community are weakly interconnected._
- **Why does `NxApi` connect `host.js` to `modulo-administracion.ts`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `crearMotorVicerrectoria()` (e.g. with `mount()` and `navGo()`) actually correct?**
  _`crearMotorVicerrectoria()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `host.js` be split into smaller, more focused modules?**
  _Cohesion score 0.05052790346907994 - nodes in this community are weakly interconnected._