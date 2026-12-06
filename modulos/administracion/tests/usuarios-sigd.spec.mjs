// Pantalla «Usuarios y permisos» en MODO SIGD: las cuentas salen de la API de Django, no de localStorage
// (contrato: docs/USUARIOS_CONTRATO.md del SIGD, «Pantalla de usuarios conectada a la API»).
// Usa el segundo servidor de playwright.config.mjs (puerto 4202, `vite --mode sigd`), que es como compila
// `npm run build:sigd`. La API se simula con page.route: no hace falta el backend.
// Compara TEXTO (no imágenes).
import { test, expect } from '@playwright/test';
import { CLAVE_BD, FECHA_FIJA, enviarAcceso, normalizar } from './ayudantes.mjs';

test.use({ baseURL: 'http://localhost:4202' });

const URL_API = '**/api/identidad/usuarios/';
const cuentaApi = (numero, nombre, correo, roles, extra = {}) => ({
  id: `uuid-${numero}`, numero_empleado: numero, nombres: nombre, primer_apellido: '', segundo_apellido: '',
  nombre_completo: nombre, correo, activo: true, pendiente_activacion: false, roles, ...extra,
});
const LISTA = [
  cuentaApi('001', 'Carlos Mendoza', 'administracion@unistmo.example', ['ADMINISTRADOR']),
  cuentaApi('118', 'Luis López', 'luis.lopez@unistmo.example', ['DOCENTE', 'JEFE_CARRERA']),
  cuentaApi('301', 'Diana Cruz', 'diana.cruz@unistmo.example', ['DOCENTE'], { pendiente_activacion: true }),
  cuentaApi('500', 'Cuenta Baja', 'baja@unistmo.example', [], { activo: false }),
];
const ELENA = cuentaApi('302', 'Elena Martínez', 'elena.martinez@unistmo.example', ['DOCENTE'], { pendiente_activacion: true });

// API falsa: GET responde «lista» (o «falloGet»); POST responde «respuestaPost» y, si es 201, agrega la cuenta.
// PATCH (editar y dar de baja) responde «respuestaPatch»; si es 200, aplica el cambio a la cuenta de la lista.
function apiFalsa(page) {
  const api = { lista: [...LISTA], gets: 0, posts: [], patches: [], respuestaPost: { status: 201 }, respuestaPatch: { status: 200 }, falloGet: null, retenerGet: null };
  page.route('**/api/identidad/usuarios/*/', async (route) => {
    const req = route.request();
    const id = decodeURIComponent(req.url().split('/').at(-2));
    const cuerpo = req.postDataJSON();
    api.patches.push({ id, metodo: req.method(), cuerpo, csrf: req.headers()['x-csrftoken'] ?? null });
    const r = api.respuestaPatch;
    if (r.status !== 200) return route.fulfill({ status: r.status, json: r.json ?? {} });
    const i = api.lista.findIndex((u) => u.id === id);
    const cuenta = { ...api.lista[i], correo: cuerpo.correo, numero_empleado: cuerpo.numero_empleado, activo: cuerpo.activo };
    api.lista = api.lista.map((u, j) => (j === i ? cuenta : u));
    return route.fulfill({ status: 200, json: { ...cuenta, ...(r.json ?? {}) } });
  });
  page.route(URL_API, async (route) => {
    const req = route.request();
    if (req.method() === 'GET') {
      api.gets++;
      if (api.retenerGet) await api.retenerGet;
      if (api.falloGet) return route.fulfill({ status: api.falloGet, json: { detail: 'x' } });
      return route.fulfill({ status: 200, json: api.lista });
    }
    api.posts.push({ cuerpo: req.postDataJSON(), csrf: req.headers()['x-csrftoken'] ?? null });
    const r = api.respuestaPost;
    if (r.status === 201) api.lista = [...api.lista, ELENA];
    return route.fulfill({ status: r.status, json: r.json ?? ELENA });
  });
  return api;
}

async function preparar(page) {
  const errores = [];
  page.on('pageerror', (e) => errores.push(`pageerror: ${e.message}`));
  page.on('console', (m) => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errores.push(`console.error: ${m.text()}`); });
  await page.clock.setFixedTime(FECHA_FIJA);
  await page.context().addCookies([{ name: 'csrftoken', value: 'tok-prueba', url: 'http://localhost:4202' }]);
  return errores;
}
const limpio = (t) => normalizar(String(t).replace(/\s+/g, ' ').trim());
const textos = async (page, sel) => (await page.locator(sel).allInnerTexts()).map(limpio);
const avisos = async (page) => (await page.locator('#toasts .toast').allInnerTexts()).map(limpio);
const sinAvisos = (page) => page.locator('#toasts .toast').evaluateAll((els) => els.forEach((e) => e.remove()));
async function entrarAUsuarios(page) {
  await page.goto('/');
  await page.evaluate(() => localStorage.clear());
  await page.goto('/');
  await enviarAcceso(page);
  await expect(page.locator('#app')).toBeVisible();
  await page.locator('#ni .ni', { hasText: 'Usuarios' }).click();
}

test('usuarios en modo SIGD: lista desde la API, «sin activar» e importación sin API', async ({ page }) => {
  const errores = await preparar(page);
  const api = apiFalsa(page);
  let soltar; api.retenerGet = new Promise((r) => { soltar = r; });
  await entrarAUsuarios(page);

  // Mientras llega la respuesta, la tabla avisa que está cargando (nunca muestra las cuentas de ejemplo).
  await expect(page.locator('#userRows')).toContainText('Cargando cuentas…');
  soltar();
  await expect(page.locator('#userRows tr')).toHaveCount(4);
  expect(await textos(page, '#userRows tr')).toEqual([
    'Carlos Mendoza administracion@unistmo.example 001 Administrador general — Activo',
    'Luis López luis.lopez@unistmo.example 118 Jefe de carrera — Activo',
    'Diana Cruz diana.cruz@unistmo.example 301 Docente — Activo sin activar',
    'Cuenta Baja baja@unistmo.example 500 Sin rol — Inactivo',
  ]);
  expect(api.gets).toBe(1);
  // Las tarjetas cuentan las cuentas de la API (activas): 2 docentes/jefaturas, 1 administración.
  expect(await textos(page, '#userRoleStats .user-stat-value')).toEqual(['1', '1', '0', '1']);
  // Las cuentas de ejemplo de localStorage no se guardan en modo SIGD.
  expect(JSON.parse(await page.evaluate((k) => localStorage.getItem(k), CLAVE_BD)).users).toEqual([]);

  // Cada lápiz lleva el UUID de su cuenta (no su posición en la lista).
  expect(await page.locator('#userRows [data-user]').evaluateAll((bs) => bs.map((b) => b.dataset.user)))
    .toEqual(['uuid-001', 'uuid-118', 'uuid-301', 'uuid-500']);
  // Importar todavía no tiene API: avisa sin abrir el selector de archivo.
  let abrioSelector = false;
  page.once('filechooser', () => { abrioSelector = true; });
  await page.locator('#importUsers').click();
  expect(await avisos(page)).toEqual(['La importación todavía no está conectada al servidor.']);
  expect(abrioSelector).toBe(false);

  expect(errores, 'errores de consola').toEqual([]);
});

test('usuarios en modo SIGD: «Nuevo usuario» envía el alta a la API', async ({ page }) => {
  const errores = await preparar(page);
  const api = apiFalsa(page);
  await entrarAUsuarios(page);
  await expect(page.locator('#userRows tr')).toHaveCount(4);

  // Diálogo de alta: nombres y apellidos por separado, solo roles con código, sin adscripción ni estado.
  await page.locator('#newUser').click();
  await expect(page.locator('#editor')).toHaveAttribute('open', '');
  // El texto de ayuda dice lo que de verdad pasa en el SIGD (el alta aún no deja historial en la cuenta).
  expect(await textos(page, '#modalContent .modal-intro')).toEqual([
    'La cuenta se crea sin contraseña. A la persona le llega un correo para activarla con «Activar mi cuenta».',
  ]);
  expect(await textos(page, '#modalContent label')).toEqual([
    'Número de empleado', 'Nombres', 'Primer apellido', 'Segundo apellido', 'Correo institucional', 'Rol institucional',
  ]);
  expect(await textos(page, '#modalContent [name="role"] option')).toEqual(['Docente', 'Jefe de carrera', 'Rectoría', 'Vicerrectoría', 'Administrador general']);
  expect(await page.locator('#modalContent [name="area"], #modalContent [name="status"], #modalContent [name="name"]').count()).toBe(0);

  const llenar = async (datos) => { for (const [campo, valor] of Object.entries(datos)) await page.locator(`#modalContent [name="${campo}"]`).fill(valor); };
  const enviar = async () => { await page.locator('#submitModal').click(); await page.waitForTimeout(150); };
  await llenar({ num: '30a', nombres: 'Elena', primerApellido: 'Martínez', mail: 'elena.martinez@unistmo.example' });

  // Revisión local antes de enviar: no llega al servidor.
  await enviar();
  expect(await avisos(page)).toEqual(['El número de empleado debe contener solo dígitos']);
  expect(api.posts).toEqual([]);
  await sinAvisos(page);

  // El servidor rechaza (422): se muestra su mensaje y el diálogo sigue abierto.
  await llenar({ num: '302' });
  api.respuestaPost = { status: 422, json: { codigo: 'regla_negocio', mensaje: 'El correo institucional ya está registrado.', detalle: { campo: 'correo' } } };
  await enviar();
  expect(await avisos(page)).toEqual(['El correo institucional ya está registrado.']);
  await expect(page.locator('#editor')).toHaveAttribute('open', '');
  await sinAvisos(page);

  // Alta correcta: cierra, avisa y vuelve a pedir la lista.
  api.respuestaPost = { status: 201 };
  await enviar();
  await expect(page.locator('#userRows tr')).toHaveCount(5);
  expect(await avisos(page)).toEqual(['Usuario guardado. Le enviamos un correo para activar su cuenta.']);
  await expect(page.locator('#editor')).not.toHaveAttribute('open', '');
  expect(api.posts.at(-1)).toEqual({
    cuerpo: { numero_empleado: '302', nombres: 'Elena', primer_apellido: 'Martínez', segundo_apellido: '', correo: 'elena.martinez@unistmo.example', rol: 'DOCENTE' },
    csrf: 'tok-prueba',
  });
  expect(api.gets).toBe(2);
  expect(await textos(page, '#userRows tr:last-child')).toEqual(['Elena Martínez elena.martinez@unistmo.example 302 Docente — Activo sin activar']);
  await sinAvisos(page);

  // Si el correo de aviso no salió, la cuenta igual se creó: se le dice a Administración qué hacer.
  await page.locator('#newUser').click();
  await llenar({ num: '303', nombres: 'Raúl', primerApellido: 'Vera', mail: 'raul.vera@unistmo.example' });
  api.respuestaPost = { status: 201, json: { ...ELENA, invitacion_enviada: false } };
  await enviar();
  expect(await avisos(page)).toEqual(['Usuario guardado, pero no se pudo enviar el correo de aviso. Pide a la persona que entre a «Activar mi cuenta».']);
  await expect(page.locator('#editor')).not.toHaveAttribute('open', '');

  expect(errores, 'errores de consola').toEqual([]);
});

test('usuarios en modo SIGD: si la lista no carga, avisa y no muestra cuentas', async ({ page }) => {
  const errores = await preparar(page);
  const api = apiFalsa(page);
  api.falloGet = 403;
  await entrarAUsuarios(page);
  await expect(page.locator('#userRows')).toContainText('No se pudieron cargar las cuentas.');
  expect(await page.locator('#userRows [data-user]').count()).toBe(0);
  expect(await avisos(page)).toEqual(['Tu sesión terminó o no tienes permiso. Vuelve a iniciar sesión.']);
  expect(errores, 'errores de consola').toEqual([]);
});

test('usuarios en modo SIGD: el lápiz edita y da de baja con la API', async ({ page }) => {
  const errores = await preparar(page);
  const api = apiFalsa(page);
  await entrarAUsuarios(page);
  await expect(page.locator('#userRows tr')).toHaveCount(4);
  const lapiz = (id) => page.locator(`#userRows [data-user="${id}"]`).click();
  const valor = (campo) => page.locator(`#modalContent [name="${campo}"]`).inputValue();
  const llenar = async (datos) => { for (const [campo, v] of Object.entries(datos)) await page.locator(`#modalContent [name="${campo}"]`).fill(v); };
  const elegir = (campo, v) => page.locator(`#modalContent [name="${campo}"]`).selectOption(v);
  const enviar = async () => { await page.locator('#submitModal').click(); await page.waitForTimeout(150); };

  // Diálogo «Editar usuario»: los mismos campos del alta, ya llenos, más el estado (así se da de baja).
  await lapiz('uuid-301');
  await expect(page.locator('#editor')).toHaveAttribute('open', '');
  expect(await textos(page, '#modalTitle')).toEqual(['Editar usuario']);
  expect(await textos(page, '#modalContent .modal-intro')).toEqual([
    'Los cambios se guardan en el SIGD. Si cambias el estado a «Inactivo», la persona ya no podrá entrar.',
  ]);
  expect(await textos(page, '#modalContent label')).toEqual([
    'Número de empleado', 'Nombres', 'Primer apellido', 'Segundo apellido', 'Correo institucional', 'Rol institucional', 'Estado',
  ]);
  expect([await valor('num'), await valor('nombres'), await valor('mail'), await valor('role'), await valor('status')])
    .toEqual(['301', 'Diana Cruz', 'diana.cruz@unistmo.example', 'Docente', 'Activo']);

  // Revisión local antes de enviar: no llega al servidor.
  await llenar({ num: '001' });
  await enviar();
  expect(await avisos(page)).toEqual(['El número de empleado ya está asignado']);
  expect(api.patches).toEqual([]);
  await sinAvisos(page);

  // Corregir el correo de una cuenta sin activar: Django vuelve a mandar el aviso.
  await llenar({ num: '301', mail: 'diana.c@unistmo.example' });
  api.respuestaPatch = { status: 200, json: { invitacion_enviada: true } };
  await enviar();
  expect(await avisos(page)).toEqual(['Usuario guardado. Le enviamos otra vez el correo para activar su cuenta.']);
  await expect(page.locator('#editor')).not.toHaveAttribute('open', '');
  expect(api.patches.at(-1)).toEqual({
    id: 'uuid-301', metodo: 'PATCH', csrf: 'tok-prueba',
    cuerpo: { numero_empleado: '301', nombres: 'Diana Cruz', primer_apellido: '', segundo_apellido: '', correo: 'diana.c@unistmo.example', rol: 'DOCENTE', activo: true },
  });
  await expect(page.locator('#userRows')).toContainText('diana.c@unistmo.example');
  expect(api.gets).toBe(2);
  await sinAvisos(page);

  // La única administración activa no se da de baja (revisión local, sin llamar al servidor).
  const antes = api.patches.length;
  await lapiz('uuid-001');
  await elegir('status', 'Inactivo');
  await enviar();
  expect(await avisos(page)).toEqual(['Debe mantenerse una cuenta de administración general activa']);
  expect(api.patches.length).toBe(antes);
  await page.locator('#cancelModal').click();
  await sinAvisos(page);

  // Dar de baja: el servidor lo guarda y la tabla lo muestra «Inactivo».
  api.respuestaPatch = { status: 200 };
  await lapiz('uuid-118');
  expect(await valor('role')).toBe('Jefe de carrera');
  await elegir('status', 'Inactivo');
  await enviar();
  expect(await avisos(page)).toEqual(['Usuario guardado correctamente']);
  expect(api.patches.at(-1).cuerpo).toMatchObject({ rol: 'JEFE_CARRERA', activo: false });
  expect(await textos(page, '#userRows tr:nth-child(2)')).toEqual(['Luis López luis.lopez@unistmo.example 118 Jefe de carrera — Inactivo']);
  await sinAvisos(page);

  // Si el servidor la rechaza (422), se muestra su mensaje y el diálogo sigue abierto.
  await lapiz('uuid-118');
  api.respuestaPatch = { status: 422, json: { codigo: 'regla_negocio', mensaje: 'El correo institucional ya está registrado.', detalle: { campo: 'correo' } } };
  await enviar();
  expect(await avisos(page)).toEqual(['El correo institucional ya está registrado.']);
  await expect(page.locator('#editor')).toHaveAttribute('open', '');
  await page.locator('#cancelModal').click();
  await sinAvisos(page);

  // Una cuenta sin rol conserva «Sin rol (anterior)»: guardarla así no cambia sus roles (no se envía «rol»).
  api.respuestaPatch = { status: 200 };
  await lapiz('uuid-500');
  expect(await valor('role')).toBe('Sin rol');
  await elegir('status', 'Activo');
  await enviar();
  expect(api.patches.at(-1).cuerpo).toEqual({
    numero_empleado: '500', nombres: 'Cuenta Baja', primer_apellido: '', segundo_apellido: '', correo: 'baja@unistmo.example', activo: true,
  });

  expect(errores, 'errores de consola').toEqual([]);
});
