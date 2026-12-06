# Graph Report - sigd-sistema  (2026-12-05)

## Corpus Check
- 354 files · ~372,277 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 62 file(s) not represented in the graph (top: .dot 25, (none) 24, .scss 3)

## Summary
- 1770 nodes · 3304 edges · 193 communities (54 shown, 139 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 335 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `485f32bc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ayudantes.mjs
- identidad/api/views.py
- host.js
- Config Angular (angular.json)
- Docker Compose (con Mailpit)
- Login · pantallas y componentes comunes
- Dependencias del frontend
- Login · repositorio de sesión (http y demo)
- Login · dominio y correo
- Front · repositorios y Administración
- Apps Django por contexto
- Generador de diagramas del modelo
- Admin · Usuarios
- Periodo
- Admin · Catálogos
- Identidad · modelos y datos demo
- Usuario
- Login · pruebas de la API (acceso, código y activación)
- CI y arranque de Django
- main.ts
- Herramientas · ADRs (build-adrs.py)
- Login · pruebas del servicio
- sesion.service.ts
- Admin · paquete y build
- Admin · app principal (nxApp)
- Admin · Periodos (modelo)
- Backend · enums y exportación
- Login · activación de cuenta (servicio y pruebas)
- Backend · patrón repositorio (base)
- Backend · repositorio genérico
- Admin · Usuarios (modelo)
- identidad/repositorios.py
- Backend · manejador de errores y API de periodos
- identidad/repositorios.py
- Identidad · repositorio Django de usuarios y permisos
- hoyLocal
- Front · servicio de sesión
- Admin · utilidades compartidas
- Herramientas · PDF (pdf.cjs)
- django_db
- PeriodosApiTest
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- crearModeloSolicitudes
- Admin · dominio y datos semilla
- Login · pantalla restablecer y estado del desafío
- ServicioAccesoDjangoTest
- RestablecerPage
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- CuentaActivaConRolTest
- Backend · endpoint de salud
- Backend · ids (UUID v7) y migraciones iniciales
- Backend · gestor de usuarios
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- Login · reglas de composición de contraseña
- Herramientas · diagrama E-R (generate-er.cjs)
- Identidad · pruebas del alta de usuarios (servicio)
- Identidad · pruebas de la API de alta de usuarios
- crear_servicio_acceso
- idOf
- Backend · configuración (settings)
- Shell
- scripts
- Backend · vigencia (ConVigencia)
- accesibilidad.spec.mjs
- VistaAccesoPublica
- permisos.py
- RepositorioDesafiosMemoria
- DesafioVerificacion
- marca.ts
- capturas.spec.mjs
- SesionTest
- CampoCodigo
- BarraSuperior
- SelectorModulo
- repositorio.spec.mjs
- tipografia.spec.mjs
- flujos.spec.mjs
- Command
- encabezado.spec.mjs
- enmascarar_correo
- datos-guardados.spec.mjs

## God Nodes (most connected - your core abstractions)
1. `Usuario` - 62 edges
2. `nxApp()` - 49 edges
3. `@angular/core` - 39 edges
4. `SesionService` - 35 edges
5. `ServicioAccesoTest` - 34 edges
6. `AltaUsuarioTest` - 32 edges
7. `Rol` - 30 edges
8. `ServicioAcceso` - 30 edges
9. `Periodo` - 29 edges
10. `RepositorioUsuariosDjango` - 28 edges

## Surprising Connections (you probably didn't know these)
- `render()` --indirect_call--> `irConFiltro()`  [INFERRED]
  modulos/administracion/src/modules/admin/inicio/controlador.js → modulos/administracion/src/modules/admin/app.js
- `init()` --indirect_call--> `navigate()`  [INFERRED]
  modulos/administracion/src/modules/admin/inicio/controlador.js → modulos/administracion/src/modules/admin/app.js
- `guardarCuenta()` --calls--> `idOf()`  [EXTRACTED]
  modulos/administracion/src/modules/admin/usuarios/modelo.js → modulos/administracion/src/core/utilidades.js
- `RepositorioDjango` --uses--> `NoEncontrado`  [INFERRED]
  backend/apps/core/repositorios.py → backend/apps/core/excepciones.py
- `RepositorioMemoria` --uses--> `NoEncontrado`  [INFERRED]
  backend/apps/core/repositorios.py → backend/apps/core/excepciones.py

## Import Cycles
- None detected.

## Communities (193 total, 139 thin omitted)

### Community 0 - "ayudantes.mjs"
Cohesion: 0.24
Nodes (10): CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), NOCHE, diferencias(), CAMPOS (+2 more)

### Community 1 - "identidad/api/views.py"
Cohesion: 0.11
Nodes (8): AccesoSerializer, ActivacionSerializer, ActivarSerializer, AltaUsuarioSerializer, DesafioIdSerializer, RecuperacionSerializer, RestablecerSerializer, UsuarioSerializer

### Community 2 - "host.js"
Cohesion: 0.05
Nodes (23): NxApi, crearControladorBitacora(), exportar(), init(), render(), ADR-0006, nxBitacora(), crearModeloBitacora() (+15 more)

### Community 3 - "Config Angular (angular.json)"
Cohesion: 0.04
Nodes (47): build, serve, test, builder, configurations, defaultConfiguration, options, cli (+39 more)

### Community 4 - "Docker Compose (con Mailpit)"
Cohesion: 0.04
Nodes (46): build, command, depends_on, env_file, environment, ports, volumes, context (+38 more)

### Community 5 - "Login · pantallas y componentes comunes"
Cohesion: 0.08
Nodes (15): ErrorAcceso, COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), AccesoPage, ActivarPage, errorDeCorreo() (+7 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Login · repositorio de sesión (http y demo)"
Cohesion: 0.08
Nodes (13): CredencialesAcceso, Desafio, Perfil, CODIGO_DEMO, DEMO, DesafioDemo, enmascararCorreo(), fallo() (+5 more)

### Community 8 - "Login · dominio y correo"
Cohesion: 0.11
Nodes (12): ErrorDominio, redactar_codigo(), CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, CredencialesInvalidas, DesafioInvalido, IntentosAgotados (+4 more)

### Community 9 - "Front · repositorios y Administración"
Cohesion: 0.10
Nodes (11): proveerRepositorio(), PeriodosHttpRepository, PeriodosMemoriaRepository, PeriodosRepository, cargarModulo(), ModuloAdministracion, NuevoPeriodo, Periodo (+3 more)

### Community 10 - "Apps Django por contexto"
Cohesion: 0.05
Nodes (12): AdministracionConfig, BitacoraConfig, CatalogoConfig, CoreConfig, DocentesConfig, DocumentosConfig, EstructuraConfig, IdentidadConfig (+4 more)

### Community 11 - "Generador de diagramas del modelo"
Cohesion: 0.16
Nodes (17): badge(), byName, dot(), edge(), esc(), fs, G, GROUPS (+9 more)

### Community 12 - "Admin · Usuarios"
Cohesion: 0.08
Nodes (21): crearControladorUsuarios(), abrir(), dibujarPermisos(), importar(), init(), render(), renderPermisos(), ADR-0006 (+13 more)

### Community 13 - "Periodo"
Cohesion: 0.08
Nodes (7): NoEncontrado, Periodo, Meta, RepositorioPeriodos, RepositorioPeriodosMemoria, ServicioPeriodos, ServicioPeriodosTest

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Identidad · modelos y datos demo"
Cohesion: 0.11
Nodes (6): ModeloBase, Meta, AsignacionRol, Meta, Rol, Meta

### Community 16 - "Usuario"
Cohesion: 0.08
Nodes (5): Usuario, Meta, PerfilSesion, ServicioUsuarios, _cuenta()

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "CI y arranque de Django"
Cohesion: 0.10
Nodes (25): defaults, runs-on, steps, run, DJANGO_SETTINGS_MODULE, defaults, runs-on, steps (+17 more)

### Community 20 - "Herramientas · ADRs (build-adrs.py)"
Cohesion: 0.12
Nodes (3): cover(), center(), P()

### Community 22 - "sesion.service.ts"
Cohesion: 0.10
Nodes (25): routes, API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, ModuloActivoService, ElementoNav (+17 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.11
Nodes (17): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+9 more)

### Community 24 - "Admin · app principal (nxApp)"
Cohesion: 0.12
Nodes (16): nxApp(), fillPeriods(), irConFiltro(), navigate(), render(), renderAudit(), renderCatalogs(), renderHome() (+8 more)

### Community 25 - "Admin · Periodos (modelo)"
Cohesion: 0.11
Nodes (12): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos(), CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006 (+4 more)

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.12
Nodes (14): Alcance, EstadoCaptura, EstadoDocumento, EstadoRegistro, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo (+6 more)

### Community 27 - "Login · activación de cuenta (servicio y pruebas)"
Cohesion: 0.17
Nodes (3): DesafioEmitido, ServicioAcceso, ServicioActivacionTest

### Community 28 - "Backend · patrón repositorio (base)"
Cohesion: 0.20
Nodes (3): RepositorioDjango, RepositorioPeriodosDjango, RepositorioDesafiosDjango

### Community 30 - "Admin · Usuarios (modelo)"
Cohesion: 0.15
Nodes (10): includes(), coincide(), filtrar(), crearModeloUsuarios(), guardarCuenta(), importarCSV(), parseUserCSV(), revisarDocente() (+2 more)

### Community 31 - "identidad/repositorios.py"
Cohesion: 0.22
Nodes (4): ConflictoVersion, ReglaNegocio, SinPermiso, _error_de_duplicado()

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.17
Nodes (6): manejador_errores(), PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "identidad/repositorios.py"
Cohesion: 0.11
Nodes (3): RepositorioUsuariosMemoria, Codigos, Reloj

### Community 34 - "Identidad · repositorio Django de usuarios y permisos"
Cohesion: 0.11
Nodes (4): RepositorioUsuariosDjango, BusquedasTest, CrearConRolTest, _usuario()

### Community 35 - "hoyLocal"
Cohesion: 0.17
Nodes (12): hoyLocal(), crearModeloCatalogos(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion(), v40RecordDirectHistory(), ADR-0006 (+4 more)

### Community 37 - "Admin · utilidades compartidas"
Cohesion: 0.23
Nodes (10): esc(), fechaDMA(), fmt(), stateTag(), input(), select(), nxFormulario(), crearPreferencias() (+2 more)

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 39 - "django_db"
Cohesion: 0.14
Nodes (6): Migration, Migration, Migration, Migration, Migration, Migration

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.11
Nodes (22): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearVistaSolicitudes(), pintarDetalle() (+14 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "crearModeloSolicitudes"
Cohesion: 0.23
Nodes (11): esFechaValida(), fechaLegible(), crearModeloSolicitudes(), ejecutarGestion(), registrarNueva(), revisarGestion(), revisarNueva(), v39ApplyRequest() (+3 more)

### Community 44 - "Admin · dominio y datos semilla"
Cohesion: 0.31
Nodes (6): NXD, enrichDemoSeed(), makeSeed(), CLAVE_BD, crearAlmacenLocal(), cargar()

### Community 45 - "Login · pantalla restablecer y estado del desafío"
Cohesion: 0.22
Nodes (6): desafioGuard(), EstadoDesafio, minutosEnPalabras(), mmss(), relojPorSegundo(), segundosHasta()

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.15
Nodes (11): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+3 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.20
Nodes (3): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest

### Community 53 - "Backend · ids (UUID v7) y migraciones iniciales"
Cohesion: 0.21
Nodes (3): nuevo_id(), uuid7(), Migration

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 166 - "crear_servicio_acceso"
Cohesion: 0.15
Nodes (7): ActivacionView, DatosInvalidos, _desafio(), RecuperacionView, _validar(), crear_servicio_acceso(), crear_servicio_usuarios()

### Community 167 - "idOf"
Cohesion: 0.42
Nodes (7): idOf(), crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006, normalizeLegacyRelations(), v41Initialize()

### Community 171 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, build:sigd, dev, preview, test, test:actualizar

### Community 174 - "VistaAccesoPublica"
Cohesion: 0.10
Nodes (9): AccesoView, ActivarView, DemasiadasSolicitudes, ReenviarCodigoView, RestablecerView, _servicio_sesion(), SesionView, UsuariosView (+1 more)

### Community 175 - "permisos.py"
Cohesion: 0.28
Nodes (3): acceso_a_modulo(), has_permission(), ServicioSesion

### Community 177 - "DesafioVerificacion"
Cohesion: 0.10
Nodes (4): DesafioVerificacion, Meta, RepositorioDesafios, RepositorioUsuarios

### Community 179 - "capturas.spec.mjs"
Cohesion: 0.33
Nodes (3): entrar(), PANTALLAS, VISTAS

### Community 189 - "encabezado.spec.mjs"
Cohesion: 0.50
Nodes (3): ANCHOS, entrar(), VISTAS

## Knowledge Gaps
- **30 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+25 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 767 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **139 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NX` connect `host.js` to `Admin · app principal (nxApp)`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 15 inferred relationships involving `Usuario` (e.g. with `PeriodosApiTest` and `reiniciar_cuenta_demo_si_toca()`) actually correct?**
  _`Usuario` has 15 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _30 weakly-connected nodes found - possible missing edges._
- **Should `identidad/api/views.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11 - nodes in this community are weakly interconnected._
- **Why does `NxApi` connect `host.js` to `sesion.service.ts`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `nxApp()` (e.g. with `esFechaValida()` and `fechaDMA()`) actually correct?**
  _`nxApp()` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `host.js` be split into smaller, more focused modules?**
  _Cohesion score 0.05052790346907994 - nodes in this community are weakly interconnected._