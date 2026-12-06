# Graph Report - sigd-sistema  (2026-12-06)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1856 nodes · 3446 edges · 191 communities (55 shown, 136 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 344 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5b0dc8f5`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Admin · ayudantes de las pruebas
- Identidad · serializers de la API
- Admin · Bitácora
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
- Backend · modelo base y migraciones
- Identidad · modelo Usuario y su repositorio
- Login · pruebas de la API (acceso, código y activación)
- CI y arranque de Django
- Front · arranque e interceptor HTTP
- Herramientas · ADRs (build-adrs.py)
- Admin · Catálogos (modelo)
- Front · rutas, guards y módulo activo
- Admin · paquete y build
- Admin · app principal (nxApp)
- crearModeloPeriodos
- Backend · enums y exportación
- Login · pruebas del servicio y reglas de contraseña
- nxApp
- host.js
- Admin · Usuarios (modelo)
- cuentas-http.js
- Backend · manejador de errores y API de periodos
- Login · desafíos en memoria (pruebas)
- Identidad · pruebas de alta con rol
- Backend · repositorio genérico
- Front · servicio de sesión
- RepositorioDesafios
- Herramientas · PDF (pdf.cjs)
- 0006_correo_sin_mayusculas.py
- test_activacion.py
- Admin · Solicitudes (diálogos)
- CI del sistema Node
- Admin · repositorio y migraciones de datos
- Admin · dominio y datos semilla
- Login · pantalla restablecer y estado del desafío
- RepositorioDjango
- RestablecerPage
- Versión Node · archivos
- Admin · Inicio
- Login · cuenta demo que se reinicia
- Front · montaje del módulo Administración
- Backend · endpoint de salud
- Backend · ids (UUID v7) y migraciones iniciales
- .listar_con_roles
- Archivo · src/environments/environment.demo.ts
- Archivo · src/environments/environment.development.ts
- periodos/index.js
- Herramientas · diagrama E-R (generate-er.cjs)
- Identidad · pruebas del alta de usuarios (servicio)
- Identidad · pruebas de la API de alta de usuarios
- estructura/repositorios.py
- sigd.js
- ConVigencia
- Backend · configuración (settings)
- RepositorioUsuariosMemoria
- SesionTest
- crear_servicio_acceso
- crearVistaPeriodos
- permisos.py
- UsuarioSerializer
- SesionView
- PeriodosApiTest
- Identidad · pruebas de los roles iniciales
- ServicioPeriodosTest
- PeriodosPage
- NX
- Command
- errores.py
- Shell
- GestorUsuarios
- 0007_roles_iniciales.py
- RepositorioUsuariosDjango

## God Nodes (most connected - your core abstractions)
1. `Usuario` - 58 edges
2. `nxApp()` - 51 edges
3. `ServicioAcceso` - 38 edges
4. `@angular/core` - 38 edges
5. `ServicioAccesoTest` - 34 edges
6. `SesionService` - 34 edges
7. `RepositorioUsuariosDjango` - 30 edges
8. `enviarAcceso()` - 29 edges
9. `Periodo` - 28 edges
10. `AltaUsuarioTest` - 28 edges

## Surprising Connections (you probably didn't know these)
- `PeriodoSerializer` --uses--> `Periodo`  [INFERRED]
  backend/apps/estructura/api/serializers.py → backend/apps/estructura/models.py
- `Periodo` --uses--> `EstadoRegistro`  [INFERRED]
  backend/apps/estructura/models.py → backend/apps/core/enums.py
- `RepositorioPeriodosDjango` --uses--> `Periodo`  [INFERRED]
  backend/apps/estructura/repositorios.py → backend/apps/estructura/models.py
- `RepositorioPeriodosMemoria` --uses--> `Periodo`  [INFERRED]
  backend/apps/estructura/repositorios.py → backend/apps/estructura/models.py
- `Command` --uses--> `Periodo`  [INFERRED]
  backend/apps/identidad/management/commands/sembrar_demo.py → backend/apps/estructura/models.py

## Import Cycles
- None detected.

## Communities (191 total, 136 thin omitted)

### Community 0 - "Admin · ayudantes de las pruebas"
Cohesion: 0.06
Nodes (30): entrar(), VISTAS, CLAVE_BD, CUENTA_DEMO, enviarAcceso(), FECHA_FIJA, normalizar(), entrar() (+22 more)

### Community 1 - "Identidad · serializers de la API"
Cohesion: 0.15
Nodes (7): AccesoSerializer, ActivacionSerializer, ActivarSerializer, AltaUsuarioSerializer, DesafioIdSerializer, RecuperacionSerializer, RestablecerSerializer

### Community 2 - "Admin · Bitácora"
Cohesion: 0.14
Nodes (10): crearControladorBitacora(), exportar(), init(), render(), ADR-0006, nxBitacora(), crearModeloBitacora(), ADR-0006 (+2 more)

### Community 3 - "Config Angular (angular.json)"
Cohesion: 0.04
Nodes (47): build, serve, test, builder, configurations, defaultConfiguration, options, cli (+39 more)

### Community 4 - "Docker Compose (con Mailpit)"
Cohesion: 0.04
Nodes (46): build, command, depends_on, env_file, environment, ports, volumes, context (+38 more)

### Community 5 - "Login · pantallas y componentes comunes"
Cohesion: 0.07
Nodes (17): ErrorAcceso, COMUNES, ReglaContrasena, REGLAS_CONTRASENA, reglasQueFaltan(), AccesoPage, ActivarPage, CampoCodigo (+9 more)

### Community 6 - "Dependencias del frontend"
Cohesion: 0.06
Nodes (40): dependencies, @angular/common@^22.3.0, @angular/compiler@^22.3.0, @angular/core@^22.3.0, @angular/forms@^22.3.0, @angular/platform-browser@^22.3.0, @angular/router@^22.3.0, rxjs@~7.8.0 (+32 more)

### Community 7 - "Login · repositorio de sesión (http y demo)"
Cohesion: 0.09
Nodes (7): CredencialesAcceso, Desafio, Perfil, fallo(), SesionHttpRepository, SesionMemoriaRepository, SesionRepository

### Community 8 - "Login · dominio y correo"
Cohesion: 0.07
Nodes (24): ErrorDominio, SinPermiso, redactar_codigo(), redactar_invitacion(), CodigoExpirado, CodigoIncorrecto, ContrasenaInvalida, CorreoNoEnviado (+16 more)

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
Nodes (24): crearControladorUsuarios(), abrir(), dibujarPermisos(), guardar(), guardarEnSigd(), importar(), init(), recargar() (+16 more)

### Community 13 - "Periodo"
Cohesion: 0.19
Nodes (4): Periodo, Meta, RepositorioPeriodos, ServicioPeriodos

### Community 14 - "Admin · Catálogos"
Cohesion: 0.09
Nodes (21): crearControladorCatalogos(), cambia(), enlaza(), limpia(), pintarCuerpo(), render(), ADR-0006, ADR-0006 (+13 more)

### Community 15 - "Backend · modelo base y migraciones"
Cohesion: 0.08
Nodes (9): ConflictoVersion, ReglaNegocio, ModeloBase, Meta, Migration, Migration, Migration, Migration (+1 more)

### Community 16 - "Identidad · modelo Usuario y su repositorio"
Cohesion: 0.14
Nodes (4): Usuario, Meta, _error_de_duplicado(), RepositorioUsuarios

### Community 17 - "Login · pruebas de la API (acceso, código y activación)"
Cohesion: 0.08
Nodes (9): ActivacionApiTest, AccesoTest, BaseAcceso, codigo_del_ultimo_correo(), CodigoPorCorreoTest, CsrfTest, LimitePorIPTest, otro_codigo() (+1 more)

### Community 18 - "CI y arranque de Django"
Cohesion: 0.07
Nodes (35): defaults, env, runs-on, services, steps, run, DJANGO_SETTINGS_MODULE, POSTGRES_DB (+27 more)

### Community 19 - "Front · arranque e interceptor HTTP"
Cohesion: 0.14
Nodes (15): App, appConfig, API, ErrorApi, erroresInterceptor(), esRutaDelAcceso(), RUTAS_DEL_ACCESO, CODIGO_DEMO (+7 more)

### Community 20 - "Herramientas · ADRs (build-adrs.py)"
Cohesion: 0.12
Nodes (3): cover(), center(), P()

### Community 21 - "Admin · Catálogos (modelo)"
Cohesion: 0.17
Nodes (10): includes(), crearModeloCatalogos(), coincide(), guardarRegistro(), historialRelacion(), revisar(), revisarRelacion(), v40RecordDirectHistory() (+2 more)

### Community 22 - "Front · rutas, guards y módulo activo"
Cohesion: 0.10
Nodes (18): routes, ModuloActivoService, ElementoNav, ModuloId, ModuloSigd, MODULOS, RESPONSABLE_PENDIENTE, invitadoGuard() (+10 more)

### Community 23 - "Admin · paquete y build"
Cohesion: 0.08
Nodes (24): author, bugs, url, description, devDependencies, @playwright/test@^1.65.1, vite@^8.3.8, homepage (+16 more)

### Community 24 - "Admin · app principal (nxApp)"
Cohesion: 0.15
Nodes (14): FUENTE_CUENTAS, esc(), fechaDMA(), fmt(), stateTag(), input(), select(), nxFormulario() (+6 more)

### Community 25 - "crearModeloPeriodos"
Cohesion: 0.20
Nodes (3): CAMPOS_VENTANA, crearModeloPeriodos(), ADR-0006

### Community 26 - "Backend · enums y exportación"
Cohesion: 0.12
Nodes (14): Alcance, EstadoCaptura, EstadoDocumento, EstadoRegistro, EstadoSeccion, EstadoUsuario, FormatoExportacion, Modulo (+6 more)

### Community 27 - "Login · pruebas del servicio y reglas de contraseña"
Cohesion: 0.07
Nodes (4): ServicioAccesoTest, ComposicionTest, ServicioActivacionTest, ComposicionValidator

### Community 28 - "nxApp"
Cohesion: 0.13
Nodes (15): nxApp(), fillPeriods(), irConFiltro(), navigate(), render(), renderAudit(), renderCatalogs(), renderHome() (+7 more)

### Community 30 - "Admin · Usuarios (modelo)"
Cohesion: 0.12
Nodes (15): esFechaValida(), fechaLegible(), hoyLocal(), revisarGestion(), revisarNueva(), crearModeloUsuarios(), guardarCuenta(), historialAdscripcion() (+7 more)

### Community 31 - "cuentas-http.js"
Cohesion: 0.19
Nodes (12): CODIGO_DE, crearCuentasHttp(), darDeAlta(), listar(), cuentaDesdeApi(), ETIQUETA_DE, etiquetaDeRoles(), ADR-0006 (+4 more)

### Community 32 - "Backend · manejador de errores y API de periodos"
Cohesion: 0.27
Nodes (5): PeriodoSerializer, Meta, PeriodosView, PeriodoVigenteView, servicio()

### Community 33 - "Login · desafíos en memoria (pruebas)"
Cohesion: 0.15
Nodes (3): RepositorioDesafiosMemoria, Codigos, Reloj

### Community 34 - "Identidad · pruebas de alta con rol"
Cohesion: 0.15
Nodes (3): CrearConRolTest, CuentaActivaConRolTest, _usuario()

### Community 35 - "Backend · repositorio genérico"
Cohesion: 0.17
Nodes (3): NoEncontrado, Repositorio, RepositorioMemoria

### Community 38 - "Herramientas · PDF (pdf.cjs)"
Cohesion: 0.13
Nodes (9): { execFileSync }, fs, htmlPath, nFk, pages, path, pdf, schema (+1 more)

### Community 41 - "Admin · Solicitudes (diálogos)"
Cohesion: 0.11
Nodes (22): crearControladorSolicitudes(), elegir(), render(), ADR-0006, ADR-0006, nxSolicitudes(), crearVistaSolicitudes(), pintarDetalle() (+14 more)

### Community 42 - "CI del sistema Node"
Cohesion: 0.18
Nodes (10): runs-on, steps, jobs, domain, name, on, run, uses (+2 more)

### Community 43 - "Admin · repositorio y migraciones de datos"
Cohesion: 0.20
Nodes (14): idOf(), crearRepositorio(), ADR-0006, aplicarMigraciones(), ADR-0006, normalizeLegacyRelations(), v41Initialize(), crearModeloSolicitudes() (+6 more)

### Community 44 - "Admin · dominio y datos semilla"
Cohesion: 0.31
Nodes (6): NXD, enrichDemoSeed(), makeSeed(), CLAVE_BD, crearAlmacenLocal(), cargar()

### Community 45 - "Login · pantalla restablecer y estado del desafío"
Cohesion: 0.36
Nodes (5): EstadoDesafio, minutosEnPalabras(), mmss(), relojPorSegundo(), segundosHasta()

### Community 48 - "Versión Node · archivos"
Cohesion: 0.18
Nodes (6): assert, {chromium}, fs, {chromium}, fs, path

### Community 49 - "Admin · Inicio"
Cohesion: 0.15
Nodes (11): crearControladorInicio(), init(), render(), ADR-0006, nxInicio(), crearModeloInicio(), accesosHoy(), resumen() (+3 more)

### Community 50 - "Login · cuenta demo que se reinicia"
Cohesion: 0.20
Nodes (3): reiniciar_cuenta_demo_si_toca(), ReiniciarCuentaDemoMiddleware, ReinicioCuentaDemoTest

### Community 51 - "Front · montaje del módulo Administración"
Cohesion: 0.22
Nodes (5): cargarModulo(), ModuloAdministracion, ADR-0006, Window, Marca

### Community 53 - "Backend · ids (UUID v7) y migraciones iniciales"
Cohesion: 0.21
Nodes (3): nuevo_id(), uuid7(), Migration

### Community 162 - "periodos/index.js"
Cohesion: 0.43
Nodes (5): crearControladorPeriodos(), guardar(), init(), ADR-0006, nxPeriodos()

### Community 163 - "Herramientas · diagrama E-R (generate-er.cjs)"
Cohesion: 0.20
Nodes (8): by, fs, groups, {instance}, out, path, root, schema

### Community 167 - "sigd.js"
Cohesion: 0.23
Nodes (10): isActive(), MOD, nav(), navItems(), NAVS, open(), out(), render() (+2 more)

### Community 170 - "RepositorioUsuariosMemoria"
Cohesion: 0.10
Nodes (6): Rol, Meta, RepositorioUsuariosMemoria, ServicioUsuarios, _cuenta(), ListaUsuariosTest

### Community 172 - "crear_servicio_acceso"
Cohesion: 0.11
Nodes (11): AccesoView, ActivacionView, ActivarView, DatosInvalidos, DemasiadasSolicitudes, _desafio(), RecuperacionView, ReenviarCodigoView (+3 more)

### Community 173 - "crearVistaPeriodos"
Cohesion: 0.29
Nodes (4): crearVistaPeriodos(), llenar(), renderResumen(), ADR-0006

### Community 174 - "permisos.py"
Cohesion: 0.24
Nodes (3): acceso_a_modulo(), has_permission(), ServicioSesion

### Community 175 - "UsuarioSerializer"
Cohesion: 0.13
Nodes (3): UsuarioSerializer, UsuariosView, PerfilSesion

### Community 188 - "RepositorioUsuariosDjango"
Cohesion: 0.17
Nodes (3): RepositorioUsuariosDjango, crear_servicio_usuarios(), BusquedasTest

## Knowledge Gaps
- **32 isolated node(s):** `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006`, `ADR-0006` (+27 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 797 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **136 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NX` connect `NX` to `nxApp`, `host.js`, `sigd.js`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 9 inferred relationships involving `Usuario` (e.g. with `reiniciar_cuenta_demo_si_toca()` and `Command`) actually correct?**
  _`Usuario` has 9 INFERRED edges - model-reasoned connections that need verification._
- **What connects `ADR-0006`, `ADR-0006`, `ADR-0006` to the rest of the system?**
  _32 weakly-connected nodes found - possible missing edges._
- **Should `Admin · ayudantes de las pruebas` be split into smaller, more focused modules?**
  _Cohesion score 0.06037000973709834 - nodes in this community are weakly interconnected._
- **Why does `NxApi` connect `NX` to `Front · montaje del módulo Administración`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `nxApp()` (e.g. with `esFechaValida()` and `fechaDMA()`) actually correct?**
  _`nxApp()` has 13 INFERRED edges - model-reasoned connections that need verification._
- **Should `Identidad · serializers de la API` be split into smaller, more focused modules?**
  _Cohesion score 0.14619883040935672 - nodes in this community are weakly interconnected._