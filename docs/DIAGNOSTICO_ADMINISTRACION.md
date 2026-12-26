# Diagnóstico de diseño: módulo Administración

Fecha: 25 de diciembre de 2026. Describe el módulo antes de las correcciones.

**Avance:** A1, A2, A3, A4 y A7 ya se corrigieron en la rama `fix/admin-avisos-y-periodos` (ver `REPORTE_CAMBIOS.md`).

## Cómo se revisó

- Se abrieron las seis pantallas en 1440, 1024 y 390 px de ancho, con los datos demo, y cinco diálogos en 1440 y 390 px.
- Se midieron contraste, tamaños de letra, tamaño de los botones y desbordes. Se probaron errores, nombres largos y 161 cuentas.
- Usuarios también se abrió en modo SIGD, con respuestas simuladas.
- **No se revisó** dentro de Angular con Django real (Docker estaba apagado), ni en un teléfono físico, ni con lector de pantalla.

Prioridad: **Alta** = impide o confunde una tarea. **Media** = estorba. **Baja** = pulido.

## Lo que ya está bien

- No se encontró texto con contraste menor a 4.5:1 en lo medido, ni errores en la consola.
- La página no se desborda a lo ancho en ninguna de las tres medidas.
- Solicitudes y Catálogos son las pantallas mejor resueltas: lista y detalle claros. Conviene usarlas como modelo.
- Los títulos, el botón principal y las etiquetas de estado son casi iguales en todas las pantallas.

## Problemas de prioridad alta

| # | Pantalla | Qué pasa | Causa |
|---|---|---|---|
| A1 | Todas | Los avisos de error salen con una palomita, igual que los de éxito. Ejemplo: «El cierre de captura no puede preceder al inicio». [Captura](diagnostico-administracion/error-con-palomita.png) | `notify()` siempre usa el mismo ícono y color (`src/shared/notificacion.js`) |
| A2 | Diálogos, celular | El aviso de error queda **detrás del diálogo**. La persona pulsa «Guardar» y parece que no pasa nada. En computadora se ve oscurecido. [Captura](diagnostico-administracion/error-tapado-celular.png) | Los avisos están fuera de `<dialog>`, que siempre queda encima |
| A3 | Diálogos y Periodos | Los errores de reglas (número repetido, fechas al revés) no marcan el campo ni mueven el foco, y desaparecen a los 4.3 segundos | Solo existe el aviso flotante |
| A4 | Periodos, celular | El **historial no se ve**: queda fuera de la pantalla, a la izquierda (posición −242 px a 390 px de ancho) | La regla general `aside{...}` del menú antiguo en `admin.css` también afecta al `<aside>` de Periodos |
| A5 | Usuarios | «Permisos por rol» dice que determina las funciones de cada rol, pero en el SIGD **no tiene efecto**: los accesos los decide Django | Se guarda en `localStorage`; lo confirma `USUARIOS_CONTRATO.md` |
| A6 | Bitácora | En el SIGD no muestra las altas ni los cambios de usuarios, aunque promete decir «quién modificó qué» | Lee la bitácora local; la de Django aún no tiene API |
| A7 | Diálogos | Escape cierra el formulario y borra lo escrito sin preguntar. En Periodos se pierde al cambiar de pantalla | No se revisa si hay cambios sin guardar |

A5 y A6 no se arreglan solo con estilos. Mientras no exista la API, lo honesto es ocultarlos o poner un aviso.

## Pantalla por pantalla

### Inicio

- **Media.** Las cinco cifras pesan lo mismo. «Por autorizar» debería destacar frente a «Catálogos vigentes».
- **Media.** «Accesos hoy» se ve igual que las otras tarjetas, pero no se puede pulsar.
- **Baja.** «Por autorizar» y «Por aplicar» repiten lo que ya dice «Pendientes administrativos».
- **Baja.** En 1024 y 390 px la quinta tarjeta queda sola en su fila.
- **Baja.** «Registros institucionales» y «Accesos registrados» no agregan información.

### Solicitudes de cambio

- **Media.** El estado aparece tres veces a la vez: en la lista, en la etiqueta y en los pasos.
- **Media.** «Gestionar solicitud» abre un diálogo que repite casi todo el detalle solo para elegir una opción. Autorizar o rechazar podría hacerse desde el detalle.
- **Media.** El diálogo empieza en «Mantener pendiente», así que guardar sin elegir no avanza nada.
- **Media.** En celular el detalle queda debajo de toda la lista.
- **Baja.** En el diálogo, la etiqueta «Pendiente» se estira a todo el ancho de la columna.
- **Baja.** En 1024 px la lista ocupa unos dos tercios del ancho y deja un hueco a la derecha.

### Catálogos académicos

- **Media.** «Opciones de captura» pinta sus 85 registros seguidos: casi 9,000 px de alto. Los grupos no se pueden plegar.
- **Media.** En 1024 y 390 px los 11 tipos pasan a una fila que se desliza, sin señal clara de que hay más.
- **Baja.** «Nuevo registro» no dice de qué catálogo; el diálogo tampoco.
- **Baja.** El total aparece tres veces: menú, etiqueta y filtro «Todos».

### Usuarios y permisos

- **Media.** En 1024 px la tabla se corta y la columna del lápiz queda fuera: hay que deslizar para editar. [Captura](diagnostico-administracion/usuarios-1024.png)
- **Media.** Un nombre o correo largo ensancha la tabla y causa lo mismo aun en 1440 px.
- **Media.** La tabla tiene su propio desplazamiento (540 px de alto) dentro de la página, y corta la última fila.
- **Media.** No hay paginación ni total de resultados: con 161 cuentas se pintan 161 filas.
- **Media.** «Importar» se ve disponible, pero en el SIGD solo avisa que aún no está conectado.
- **Media.** Una cuenta con dos roles (docente y jefe de carrera) muestra solo uno y no se cuenta en «Docentes».
- **Media.** Cada casilla de permisos se guarda al instante, sin confirmar ni deshacer.
- **Baja.** El menú dice «Usuarios y permisos» y el título «Usuarios y roles».
- **Baja.** Las cuatro tarjetas parecen botones, pero no filtran.

### Periodos de captura

Es la pantalla que más trabajo necesita.

- **Media.** Se ve «Estado de captura: Abierto» junto a la etiqueta «Cerrado». Es correcto, porque la fecha ya venció, pero no se explica.
- **Media.** Debajo del historial queda un hueco de unos 600 px en 1440. Tiene la misma causa que A4. [Captura](diagnostico-administracion/periodos-hueco.png)
- **Media.** Los campos usan tres tamaños de letra: 12.6, 14 y 15 px.
- **Media.** En celular, «Guardar configuración» está arriba y los campos muy abajo.
- **Baja.** El ciclo «2026-2027» se repite en la etiqueta, el campo y cada cambio del historial.
- **Baja.** «Ciclo escolar» ocupa todo el ancho para nueve caracteres.
- **Baja.** Hay cajas dentro de cajas dentro de la tarjeta.
- **Baja.** Se sigue generando un «Resumen operativo» que los estilos esconden.

### Bitácora

- **Media.** En 1024 px se corta «Detalle del cambio», que es la columna más importante.
- **Media.** No se puede filtrar por fecha ni por responsable.
- **Media.** «Exportar CSV» descarga todo, aunque haya un filtro puesto, y no lo avisa.
- **Baja.** La columna «Acción» en realidad muestra el tipo de registro (Catálogo, Usuario…).

### Diálogos

- **Media.** La letra de los campos mide 13 px y la de sus etiquetas 15 px. En iPhone, los campos de menos de 16 px suelen provocar que la página se acerque sola.
- **Media.** «Editar usuario» junta datos, movimiento e historiales en una sola columna larga.
- **Baja.** Las casillas de permisos miden 15 px, aunque todo el renglón se puede pulsar.

## La causa de fondo: los estilos

- Las cuatro hojas comunes tienen **665 `!important`**; `admin.css` tiene 579.
- `admin.css` usa **283 colores** distintos escritos a mano y define la paleta varias veces.
- En todo el módulo hay **45 tamaños de letra** declarados, varios casi iguales (10.4, 10.5, 10.6, 10.7 px).
- Hay unos **20 redondeos de esquina** y unas **25 medidas de corte** para pantallas chicas.
- Quedan estilos del menú antiguo, y uno de ellos causa A4.

En pantalla se nota poco porque las últimas hojas tapan a las primeras. El costo es que cualquier cambio visual puede romper otra cosa.

## Orden recomendado

1. **Corregir lo que confunde:** A1, A2, A3, A4 y A7. Son cambios acotados.
2. **Ser honestos con lo que falta:** A5, A6 e «Importar».
3. **Limpiar los estilos:** una sola paleta, 6 tamaños de letra, 3 redondeos y 3 medidas de corte.
4. **Rediseñar Periodos y Usuarios**, y después Bitácora, Inicio, Solicitudes y Catálogos.

Los pasos 1 a 4 cambian las capturas de referencia de las pruebas, y habrá que regenerarlas. Nada de esto exige tocar el marco común (`css/sigd.css`).
