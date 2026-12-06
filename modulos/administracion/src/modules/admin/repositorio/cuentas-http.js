/* Repositorio · adaptador HTTP de CUENTAS (ADR-006): las cuentas de la pantalla de usuarios salen de Django.
   Solo se usa al compilar con `npm run build:sigd` (ver config/fuente-datos.js); con `npm run dev` y `npm test` el
   módulo sigue con localStorage (almacen-local.js). Contrato: docs/USUARIOS_CONTRATO.md del SIGD, sección «Pantalla
   de usuarios conectada a la API».
   - listar(): GET /api/identidad/usuarios/ → cuentas con la forma del módulo ({id, num, name, mail, role, ...}).
     Si falla, lanza un Error con el mensaje para el aviso.
   - darDeAlta(f): POST con la cuenta nueva → {ok:true, invitacionEnviada} o {ok:false, mensaje, campo}. Nunca lanza.
   Es la ÚNICA pieza que sabe de la API y la que lee la cookie csrftoken (del document GLOBAL: la cookie es de la
   página, no del Shadow DOM del módulo). fetch y la lectura de la cookie llegan por parámetro para poder probarlo
   sin backend. */

const URL_USUARIOS = '/api/identidad/usuarios/';

// Etiqueta del módulo ↔ código de rol en Django, en orden de prioridad: si una cuenta tiene varios roles, la tabla
// muestra el primero de esta lista que tenga. Las etiquetas sin código (Secretarías y Representante) no están.
const ROLES = [
  ['Administrador general', 'ADMINISTRADOR'],
  ['Rectoría', 'RECTORIA'],
  ['Vicerrectoría', 'VICERRECTORIA'],
  ['Jefe de carrera', 'JEFE_CARRERA'],
  ['Docente', 'DOCENTE'],
];
const CODIGO_DE = new Map(ROLES);
const ETIQUETA_DE = new Map(ROLES.map(([etiqueta, codigo]) => [codigo, etiqueta]));

// Roles que ofrece «Nuevo usuario» en modo SIGD, en el orden de siempre (el de labelRoles en config/dominio.js).
export const ROLES_DEL_ALTA = ['Docente', 'Jefe de carrera', 'Rectoría', 'Vicerrectoría', 'Administrador general'];

const MSJ_SESION = 'Tu sesión terminó o no tienes permiso. Vuelve a iniciar sesión.';
const MSJ_CONEXION = 'No se pudo conectar con el servidor. Intenta de nuevo.';
const MSJ_DATOS = 'Revisa los datos enviados.';
const MSJ_ROL = 'Selecciona un rol institucional válido.';

// Etiqueta que muestra la tabla: la de mayor prioridad; un código sin etiqueta, tal cual; sin roles, «Sin rol».
function etiquetaDeRoles(codigos) {
  const conocido = ROLES.find(([, codigo]) => codigos.includes(codigo));
  if (conocido) return conocido[0];
  return codigos[0] || 'Sin rol';
}

// Una cuenta de la API con la forma del módulo. El id es el UUID de Django: no cambia aunque la lista cambie de orden.
export function cuentaDesdeApi(u) {
  return {
    id: u.id,
    num: u.numero_empleado,
    name: u.nombre_completo,
    mail: u.correo,
    role: etiquetaDeRoles(u.roles || []),
    area: '—',
    status: u.activo ? 'Activo' : 'Inactivo',
    pendingActivation: Boolean(u.pendiente_activacion),
    history: [],
  };
}

// Valor de la cookie csrftoken ('' si no está).
export function leerCsrf(cookies) {
  const par = String(cookies || '').split(';').map((x) => x.trim()).find((x) => x.startsWith('csrftoken='));
  return par ? decodeURIComponent(par.slice('csrftoken='.length)) : '';
}

export function crearCuentasHttp({ fetch = (...a) => globalThis.fetch(...a), leerCookie = () => globalThis.document.cookie } = {}) {
  async function listar() {
    let r;
    try {
      r = await fetch(URL_USUARIOS, { credentials: 'same-origin', headers: { Accept: 'application/json' } });
    } catch { throw new Error(MSJ_CONEXION); }
    if (r.status === 401 || r.status === 403) throw new Error(MSJ_SESION);
    if (!r.ok) throw new Error(MSJ_CONEXION);
    const lista = await r.json();
    return lista.map((u) => cuentaDesdeApi(u));
  }

  // f: {num, nombres, primerApellido, segundoApellido, mail, role (etiqueta)}.
  async function darDeAlta(f) {
    const rol = CODIGO_DE.get(f.role);
    if (!rol) return { ok: false, mensaje: MSJ_ROL, campo: 'rol' };
    const cuerpo = {
      numero_empleado: String(f.num || '').trim(),
      nombres: String(f.nombres || '').trim(),
      primer_apellido: String(f.primerApellido || '').trim(),
      segundo_apellido: String(f.segundoApellido || '').trim(),
      correo: String(f.mail || '').trim(),
      rol,
    };
    let r;
    try {
      r = await fetch(URL_USUARIOS, {
        method: 'POST',
        credentials: 'same-origin',
        headers: { Accept: 'application/json', 'Content-Type': 'application/json', 'X-CSRFToken': leerCsrf(leerCookie()) },
        body: JSON.stringify(cuerpo),
      });
    } catch { return { ok: false, mensaje: MSJ_CONEXION, campo: null }; }
    if (r.status === 201) {
      // invitacion_enviada: si salió el correo que avisa a la persona (docs/USUARIOS_CONTRATO.md). Solo un false
      // explícito cuenta como fallo: la cuenta ya quedó creada y no hay que alarmar sin motivo.
      const cuenta = await r.json().catch(() => ({}));
      return { ok: true, invitacionEnviada: cuenta?.invitacion_enviada !== false };
    }
    if (r.status === 401 || r.status === 403) return { ok: false, mensaje: MSJ_SESION, campo: null };
    if (r.status === 400) return { ok: false, mensaje: MSJ_DATOS, campo: null };
    if (r.status === 422) {
      const error = await r.json().catch(() => ({}));
      return { ok: false, mensaje: error.mensaje || MSJ_DATOS, campo: error.detalle?.campo ?? null };
    }
    return { ok: false, mensaje: MSJ_CONEXION, campo: null };
  }

  return { listar, darDeAlta };
}
