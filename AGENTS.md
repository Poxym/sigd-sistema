# Instrucciones para agentes

Las instrucciones completas están en [`CLAUDE.md`](CLAUDE.md). Valen para cualquier agente o persona.

En corto:

1. **Antes de trabajar:** lee `graphify-out/GRAPH_REPORT.md` y usa `graphify query "..."` y `graphify explain "..."` para saber dónde está cada cosa. Luego abre y lee esos archivos.
2. **Mientras trabajas:** respeta `docs/ARQUITECTURA.md` (api → servicios → repositorios → models; repositorios Http/Memoria en el front). No edites `marco.css`. No pongas nombres de empresas.
3. **Al terminar:** corre las pruebas, anota el cambio en `docs/REPORTE_CAMBIOS.md`, corre `graphify update .` y sube `graphify-out/` junto con el código, en tu rama.
