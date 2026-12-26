import { esc } from '../core/utilidades.js';
import { camposDeError } from './campos-de-error.js';

/* Avisos del módulo, ligados a su DOM (Shadow DOM):
   - notify(msg): salió bien (palomita).   - notify.info(msg): para saber, no es un error.
   - notify.error(msg, campoApi): no se pudo. Marca el campo que hay que corregir y le da el foco. Con el diálogo
     abierto, el aviso va DENTRO de él, junto a los botones: afuera quedaría tapado, porque un <dialog> modal siempre
     está encima. Ahí se queda hasta que la persona corrige el campo, vuelve a guardar o cierra. */
const ICONO = { exito: 'ti-circle-check', info: 'ti-info-circle', error: 'ti-alert-triangle' };
const DURACION = { exito: 4300, info: 6000, error: 9000 };

export const crearNotify = ($, document) => {
  const pila = $('toasts');
  const lugarNormal = pila.parentNode;

  function limpiarErrores() {
    document.querySelectorAll('.toast-error').forEach((n) => n.remove());
    document.querySelectorAll('[data-con-error]').forEach((c) => {
      c.removeAttribute('aria-invalid'); c.removeAttribute('aria-describedby'); delete c.dataset.conError;
    });
  }

  function mostrar(msg, tipo) {
    limpiarErrores();
    const dialogo = $('editor');
    const adentro = tipo !== 'exito' && dialogo.open;
    if (adentro) dialogo.querySelector('.dialog-actions').prepend(pila); else lugarNormal.append(pila);
    const n = document.createElement('div');
    n.className = 'toast toast-' + tipo;
    if (tipo === 'error') { n.id = 'avisoError'; n.setAttribute('role', 'alert'); }
    n.innerHTML = '<i class="ti ' + ICONO[tipo] + '" aria-hidden="true"></i><span>' + esc(msg) + '</span>';
    pila.append(n);
    if (!adentro) setTimeout(() => (tipo === 'error' && n.isConnected ? limpiarErrores() : n.remove()), DURACION[tipo]);
    return n;
  }

  function marcarCampo(nombres) {
    const form = $('editor').open ? $('editorForm') : null;
    const campos = nombres.map((x) => (form ? form.querySelector('[name="' + x + '"]') : $(x))).filter((c) => c && c.getClientRects().length && !c.disabled);
    const campo = campos.find((c) => !c.value) || campos[0];
    if (!campo) return;
    campo.dataset.conError = ''; campo.setAttribute('aria-invalid', 'true'); campo.setAttribute('aria-describedby', 'avisoError');
    campo.focus();
    // «change» además de «input»: algunos navegadores solo avisan así en listas y fechas.
    const corregido = () => { campo.removeEventListener('input', corregido); campo.removeEventListener('change', corregido); if ('conError' in campo.dataset) limpiarErrores(); };
    campo.addEventListener('input', corregido); campo.addEventListener('change', corregido);
  }

  const notify = (msg) => { mostrar(msg, 'exito'); };
  notify.info = (msg) => { mostrar(msg, 'info'); };
  notify.error = (msg, campoApi) => { mostrar(msg, 'error'); marcarCampo(camposDeError(msg, campoApi)); };

  // Al cerrar el diálogo sus avisos ya no aplican, y la pila vuelve a su lugar.
  $('editor').addEventListener('close', () => {
    if (!$('editor').contains(pila)) return;
    limpiarErrores(); pila.replaceChildren(); lugarNormal.append(pila);
  });
  return notify;
};
