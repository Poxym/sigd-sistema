# Instrucciones de trabajo (SIGD)

Estas instrucciones son para cualquier persona o agente (Claude, Codex, Cursor…) que vaya a cambiar algo en este repositorio. La regla principal es esta:

> **Primero lee el grafo para saber dónde está cada cosa. Después trabaja. Al terminar, actualiza el grafo.**

El grafo está en `graphify-out/`. Es un mapa del código (clases, funciones, archivos y cómo se conectan) agrupado en comunidades con nombre en español, por ejemplo «Login · API de acceso».

---

## 1. Antes de tocar nada: leer el grafo

1. Abre `graphify-out/GRAPH_REPORT.md`. Ahí están:
   - las comunidades y sus archivos;
   - los nodos más conectados (los «hubs»: si cambias uno, afectas a mucho);
   - las conexiones que sorprenden.
2. Si quieres verlo, abre `graphify-out/graph.html` en el navegador. Necesita internet para cargar la librería de dibujo.
3. Busca lo que vas a tocar con la terminal (instalación en la sección 4):

   ```bash
   graphify query "recuperar contraseña"                       # qué nodos y archivos tienen que ver
   graphify explain "ServicioAcceso"                           # qué es y con qué se conecta
   graphify path "AccesoView" "RepositorioDesafiosDjango"      # cómo se conectan dos piezas
   graphify affected "RepositorioUsuariosDjango"               # qué se rompe si lo cambias
   graphify god-nodes                                          # los archivos/clases más centrales
   ```

   Si la respuesta sale cortada, sube `--budget 6000` o baja `--depth 1`. El front y el back se comunican por HTTP, así que el grafo no los une con una flecha. Para ir de una pantalla a su API, busca la ruta (por ejemplo `/api/identidad/acceso/`) con `graphify query`.
4. Con eso ya sabes **qué archivos abrir**. Ábrelos y léelos antes de editar. El grafo indica dónde buscar, pero no sustituye leer el código.

Si el grafo no encuentra algo que sí existe, es probable que esté desactualizado: corre `graphify update .` (sección 4) y vuelve a buscar.

## 2. Mientras trabajas: respetar la arquitectura

Antes de un cambio grande, lee lo que aplique:

| Documento | Para qué |
|---|---|
| `docs/CONTEXTO.md` | Qué es el SIGD, roles y módulos |
| `docs/ARQUITECTURA.md` | Capas, carpetas y patrón repositorio |
| `docs/MODULOS.md` | Qué pantalla del prototipo va en qué módulo |
| `docs/FLUJO_TRABAJO.md` | Ramas, commits y revisión |
| `docs/DECISIONES.md` | Por qué se eligió cada cosa |
| `docs/LOGIN_CONTRATO.md` | API de inicio de sesión, código y recuperación |
| `docs/PROBAR.md` | Cómo levantar y probar el sistema |

Reglas que no se rompen:

- **Backend (Django):** `api → servicios → repositorios → models`. Las vistas no consultan modelos directamente: llaman a un servicio, y el servicio usa un repositorio (con su versión Django y su versión en memoria para pruebas). Los errores de negocio se lanzan como `ErrorDominio` y salen como `{codigo, mensaje, detalle}`.
- **Frontend (Angular):** componentes standalone con signals. Cada repositorio tiene versión `Http` y versión `Memoria`, y se elige con `proveerRepositorio(...)` según `environment.fuenteDatos`.
- **Estilos:** `frontend/src/styles/marco.css` es copia fiel del prototipo y **no se edita**. Los ajustes van en `_sigd.scss`. Los íconos son de Tabler.
- **Administración** (`modulos/administracion`) es un proyecto aparte que se compila con `npm run build:sigd`. No edites a mano el `.js` compilado de `frontend/public/modulos/`.
- **No toques Vicerrectoría/Reportes** si tu tarea es de otro módulo.
- **No pongas nombres de empresas responsables** en documentos ni en código. Usa el marcador `[aquí empresa se encarga de ...]`.
- La versión Node (`src/`, `public/`, `test/` en la raíz y `README-node.md`) convive con el esqueleto. No la mezcles con `frontend/` ni con `backend/`.

## 3. Al terminar

1. **Pruebas.**
   ```bash
   cd backend && python manage.py test --settings=config.settings.test   # backend (base en memoria; sin Docker ni PostgreSQL)
   cd frontend && npm test                    # frontend
   cd frontend && npm run build               # que compile
   ```
2. **Reporte de cambios.** Agrega una entrada en `docs/REPORTE_CAMBIOS.md` con fecha, qué cambió, qué archivos tocaste y cómo se prueba. Escríbelo en lenguaje sencillo.
3. **Actualizar el grafo** (sección 4) y subir `graphify-out/` en el mismo commit que el código.
4. Commit en tu rama, nunca directo en `main`. Para llegar a `main` se abre un PR.

## 4. Instalar y actualizar el grafo

Una sola vez (Python 3.10 o más):

```bash
pip install graphifyy          # sí, con doble «y»
```

Después de cada cambio de código, desde la raíz del repo:

```bash
graphify update .
```

- Funciona sin internet y sin IA, porque lee el código directamente.
- Respeta `.graphifyignore`, que ya deja fuera el bundle compilado, los `package-lock.json`, `prototipo-referencia/` y la versión Node de la raíz. Si agregas una carpeta que no debe entrar al mapa, ponla ahí. Ancla con `/` las rutas de la raíz (`/src/`, no `src/`), porque si no excluirías también `frontend/src`.
- Si borraste mucho código y el grafo queda más chico, usa `graphify update . --force`.
- Los nombres en español de las comunidades están en `graphify-out/.graphify_labels.json`. Al reagrupar, algunas comunidades pueden salir como «Community N» o con un nombre que ya no les queda. Si es una que tocaste, ponle nombre a mano en ese archivo y corre `graphify cluster-only . --no-label` para regenerar el reporte. Las comunidades chicas sin nombre son normales.

Se suben al repo `graph.json`, `graph.html`, `GRAPH_REPORT.md` y `.graphify_labels.json`. La caché (`graphify-out/cache/`) y `manifest.json` (fechas de cada máquina) son locales y están en `.gitignore`.
