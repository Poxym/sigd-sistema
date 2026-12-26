/* Qué campo hay que corregir según el aviso de una revisión.
   Los modelos siguen devolviendo solo el texto del aviso (ADR-006); aquí, del lado de la pantalla, se busca el
   campo que le toca para marcarlo y llevar ahí el foco. Un aviso que no está en la lista se muestra igual, sin
   marcar ningún campo. Con varios campos se marca el primero que esté vacío o, si no hay vacíos, el primero.
   Los nombres son los `name` de los diálogos o los `id` del formulario de Periodos. */
const CAMPOS = {
  // Usuarios
  'Selecciona una categoría docente vigente': ['categoryCode', 'categoryId'],
  'Selecciona una carrera vigente del campus indicado': ['careerCode', 'careerId'],
  'Indica fecha y motivo del cambio de carrera': ['movementReason', 'movementDate'],
  'Indica la fecha efectiva y el motivo del movimiento': ['movementReason', 'movementDate'],
  'Registra los movimientos futuros mediante solicitudes de cambio': ['movementDate'],
  'Los movimientos futuros deben registrarse mediante una solicitud programada': ['movementDate'],
  'Indica una fecha de vigencia válida': ['movementDate'],
  'Indica el motivo del movimiento institucional': ['movementReason'],
  'Indica el motivo de la baja o la reactivación': ['movementReason'],
  'Selecciona un rol institucional válido': ['role'],
  'La administración general solo puede asignarse a una cuenta activa': ['role'],
  'Debe mantenerse una cuenta de administración general activa': ['role'],
  'El número de empleado debe contener solo dígitos': ['num'],
  'El número de empleado ya está asignado': ['num'],
  'El correo institucional es obligatorio': ['mail'],
  'El correo institucional ya está registrado': ['mail'],
  'Selecciona una adscripción institucional vigente': ['area', 'campusId'],
  'Escribe el nombre o los nombres': ['nombres'],
  'Escribe el primer apellido': ['primerApellido'],
  'Selecciona un estado válido': ['status'],
  // Catálogos
  'Selecciona un grupo y el documento al que aplica': ['group', 'appliesTo'],
  'Esta opción ya existe en el grupo seleccionado': ['name'],
  'Indica la fecha efectiva y el motivo del cambio de relación': ['movementReason', 'movementDate'],
  'Para cambios futuros registra una solicitud programada': ['movementDate'],
  'Toda modificación del catálogo requiere respaldo de Rectoría o Vicerrectoría': ['directAuthority', 'directEvidence'],
  'La clave oficial es obligatoria': ['code'],
  'La clave oficial ya existe': ['code'],
  'Esta clave tiene relaciones vinculadas. Conserva la clave y modifica la denominación': ['code'],
  'Debes seleccionar una relación institucional vigente': ['parentCode'],
  'Selecciona un registro relacionado vigente': ['parentCode'],
  'Indica el motivo del cambio de relación académica': ['movementReason'],
  'El valor del parámetro debe ser numérico': ['paramValue'],
  'Indica un nombre para el nuevo grupo': ['groupCustom'],
  // Solicitudes
  'Selecciona un catálogo válido': ['targetCatalog'],
  'Selecciona un registro del catálogo': ['targetId'],
  'Indica una fecha futura de entrada en vigor': ['effectiveDate'],
  'La vigencia debe ser igual o posterior a la fecha de autorización': ['effectiveDate'],
  'La vigencia debe ser igual o posterior a la fecha autorizada': ['effectiveDate'],
  'Define primero la vigencia de esta solicitud': ['effectiveDate'],
  'Selecciona una acción válida': ['transition'],
  'La ejecución no puede preceder a la fecha de vigencia': ['appliedAt'],
  'La ejecución no puede preceder a la autorización': ['appliedAt'],
  'Para ejecuciones futuras, conserva la solicitud autorizada': ['appliedAt'],
  'Indica fecha y resultado de ejecución': ['executionNote', 'appliedAt'],
  'Registra la instrucción de la autoridad correspondiente con fecha y evidencia': ['authEvidence', 'authorizationDate', 'authorizationBy'],
  'La fecha de autorización no puede estar en el futuro': ['authorizationDate'],
  'Indica el oficio o referencia de la instrucción': ['authEvidence'],
  'Ese campo no se puede modificar desde esta solicitud': ['targetField'],
  'Escribe el valor autorizado': ['targetValue'],
  'Ya existe un registro con ese nombre': ['targetValue'],
  'El estado solo puede ser Vigente o Histórico': ['targetValue'],
  'El valor debe ser numérico y no negativo': ['targetValue'],
  'Selecciona una unidad admitida': ['targetValue'],
  // Periodos
  'Indica ambas fechas del periodo académico o deja ambas vacías': ['v41AcademicStart', 'v41AcademicEnd'],
  'El cierre del periodo académico debe ser posterior al inicio': ['v41AcademicEnd'],
  'Selecciona el semestre A o B del ciclo escolar': ['v41Semester'],
  'Introduce un identificador válido del ciclo escolar': ['cycleName'],
};

// Campos como los llama la API de Django (docs/USUARIOS_CONTRATO.md) → `name` del diálogo.
const CAMPOS_API = {
  numero_empleado: 'num', correo: 'mail', rol: 'role', nombres: 'nombres', primer_apellido: 'primerApellido',
  segundo_apellido: 'segundoApellido', campus: 'campusId', carrera: 'careerId', categoria: 'categoryId',
  fecha_efectiva: 'movementDate', motivo: 'movementReason', activo: 'status',
};

/* Nombres de los campos posibles del aviso «msg»; «campoApi» es el que señaló el servidor, si lo hizo. */
export function camposDeError(msg, campoApi) {
  if (campoApi) return [CAMPOS_API[campoApi] || campoApi];
  if (msg.startsWith('No se puede cerrar la vigencia')) return ['status'];
  return CAMPOS[msg] || [];
}
