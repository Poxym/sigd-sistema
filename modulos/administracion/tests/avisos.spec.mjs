// Avisos y cambios sin guardar:
// 1) un error no se ve como un éxito, marca su campo y le da el foco;  2) con el diálogo abierto, el error queda a la
// vista, también en celular;  3) cerrar un diálogo con cambios pregunta antes;  4) Periodos conserva lo escrito al
// cambiar de pantalla;  5) el historial de Periodos cabe en la pantalla del celular.
import { test, expect } from '@playwright/test';
import { readFileSync, readdirSync } from 'node:fs';
import { FECHA_FIJA, CUENTA_DEMO } from './ayudantes.mjs';
import { camposDeError } from '../src/shared/campos-de-error.js';

const CELULAR = { width: 390, height: 844 };

// No usa enviarAcceso: ese acepta solo la pregunta de descartar, y aquí cada prueba decide qué responder.
async function entrar(page) {
  await page.clock.setFixedTime(FECHA_FIJA);
  await page.goto('/');
  await page.fill('#u', CUENTA_DEMO.usuario); await page.fill('#pw', CUENTA_DEMO.clave);
  await page.click('#lf button[type="submit"]');
  await expect(page.locator('#app')).toBeVisible();
}
const irA = (page, t) => page.locator('#ni .ni', { hasText: t }).evaluate((b) => b.click());

async function numeroRepetido(page) {
  await irA(page, 'Usuarios y permisos');
  await page.locator('#newUser').click();
  await expect(page.locator('#m_num')).toBeFocused(); // al abrir, el cursor llega al primer campo un instante después
  await page.locator('#m_num').fill('900001');
  await page.locator('#m_name').fill('Prueba');
  await page.locator('#m_mail').fill('prueba@unistmo.example');
  for (const s of ['#m_area', '#v41Category', '#v41Career']) await page.locator(s).selectOption({ index: 1 });
  await page.locator('#submitModal').click();
}

for (const [nombre, medida] of [['computadora', { width: 1440, height: 900 }], ['celular', CELULAR]]) {
  test(`avisos: el error del diálogo se ve y marca su campo (${nombre})`, async ({ page }) => {
    await page.setViewportSize(medida);
    await entrar(page);
    await numeroRepetido(page);
    const error = page.locator('#editor .toast-error');
    await expect(error).toHaveText('El número de empleado ya está asignado');
    await expect(error).toHaveAttribute('role', 'alert');
    // Nada lo tapa: lo que hay en su centro es el propio aviso.
    expect(await error.evaluate((e) => { const b = e.getBoundingClientRect(); return e.contains(e.getRootNode().elementFromPoint(b.x + b.width / 2, b.y + b.height / 2)); })).toBe(true);
    await expect(page.locator('#m_num')).toBeFocused();
    await expect(page.locator('#m_num')).toHaveAttribute('aria-invalid', 'true');
    await expect(page.locator('#m_num')).toHaveCSS('border-top-color', 'rgb(163, 40, 69)');
    // Al corregir, el aviso y la marca se quitan; al guardar, el éxito sale fuera del diálogo.
    await page.locator('#m_num').fill('900777');
    await expect(error).toHaveCount(0);
    await expect(page.locator('#m_num')).not.toHaveAttribute('aria-invalid', 'true');
    await page.locator('#submitModal').click();
    await expect(page.locator('#editor[open]')).toHaveCount(0);
    await expect(page.locator('.toast-exito')).toHaveText('Usuario guardado correctamente');
    await expect(page.locator('#editor .toast')).toHaveCount(0);
  });
}

test('avisos: Periodos señala cuál cierre está mal', async ({ page }) => {
  await entrar(page);
  await irA(page, 'Periodos de captura');
  await page.locator('#reportEnd').fill('2026-01-01');
  await page.locator('#savePeriods').click();
  await expect(page.locator('.toast-error')).toHaveText('El cierre de captura no puede preceder al inicio');
  await expect(page.locator('#reportEnd')).toBeFocused();
  await expect(page.locator('#planEnd')).not.toHaveAttribute('aria-invalid', 'true');
});

test('diálogo: con cambios pregunta antes de cerrar; sin cambios cierra directo', async ({ page }) => {
  const preguntas = []; let aceptar = false;
  page.on('dialog', (d) => { preguntas.push(d.message()); return aceptar ? d.accept() : d.dismiss(); });
  await entrar(page);
  await irA(page, 'Usuarios y permisos');
  const abierto = page.locator('#editor[open]');

  await page.locator('#newUser').click();
  await page.keyboard.press('Escape');
  await expect(abierto).toHaveCount(0);
  expect(preguntas).toHaveLength(0);

  await page.locator('#newUser').click();
  await expect(page.locator('#m_num')).toBeFocused();
  await page.locator('#m_name').fill('No me borres');
  await page.keyboard.press('Escape');
  await page.keyboard.press('Escape');
  await page.locator('#closeModal').click();
  await page.locator('#cancelModal').click();
  expect(preguntas).toHaveLength(4);
  await expect(page.locator('#m_name')).toHaveValue('No me borres');
  aceptar = true;
  await page.locator('#cancelModal').click();
  await expect(abierto).toHaveCount(0);
});

test('periodos: lo escrito se conserva al cambiar de pantalla y se puede descartar', async ({ page }) => {
  await entrar(page);
  await irA(page, 'Periodos de captura');
  const ciclo = page.locator('#cycleName'), aviso = page.locator('#periodDraft');
  await expect(aviso).toBeHidden();
  const original = await ciclo.inputValue();
  await ciclo.fill('2030-2031');
  await irA(page, 'Inicio'); await irA(page, 'Periodos de captura');
  await expect(ciclo).toHaveValue('2030-2031');
  await expect(aviso).toBeVisible();
  await page.locator('#discardPeriods').click();
  await expect(ciclo).toHaveValue(original);
  await expect(aviso).toBeHidden();
  // Guardar (ciclo y semestre a la vez) guarda los dos y quita el aviso.
  await ciclo.fill('2030-2031'); await page.locator('#v41Semester').selectOption('B');
  await page.locator('#savePeriods').click();
  await expect(aviso).toBeHidden();
  await expect(ciclo).toHaveValue('2030-2031');
  await expect(page.locator('#v41Semester')).toHaveValue('B');
});

test('periodos: en celular el historial queda dentro de la pantalla', async ({ page }) => {
  await page.setViewportSize(CELULAR);
  await entrar(page);
  await irA(page, 'Periodos de captura');
  const b = await page.locator('#periodHistoryPanel').boundingBox();
  expect(b.x).toBeGreaterThanOrEqual(0);
  expect(b.x + b.width).toBeLessThanOrEqual(CELULAR.width);
});

test('avisos: la tabla de campos usa los mismos textos que los modelos', async () => {
  const base = new URL('../src/modules/admin/', import.meta.url);
  const modelos = readdirSync(base).flatMap((d) => { try { return [readFileSync(new URL(`${d}/modelo.js`, base), 'utf8')]; } catch { return []; } }).join('\n');
  const tabla = readFileSync(new URL('../src/shared/campos-de-error.js', import.meta.url), 'utf8');
  const textos = [...tabla.matchAll(/^ {2}'(.+?)': \[/gm)].map((m) => m[1]);
  expect(textos.length).toBeGreaterThan(40);
  expect(textos.filter((t) => !modelos.includes(`'${t}'`))).toEqual([]);
  expect(camposDeError('Un aviso que no está en la tabla')).toEqual([]);
});
