import { HttpClient, HttpErrorResponse } from '@angular/common/http';
import { Component, ElementRef, OnDestroy, effect, inject, input, signal, viewChild } from '@angular/core';
import { Router } from '@angular/router';
import { firstValueFrom } from 'rxjs';
import { SesionService } from '../../../core/sesion/sesion.service';
import { API } from '../../../core/http/api';

/**
 * Integración del módulo Administración (proyecto propio en modulos/administracion).
 *
 * El módulo se compila con `npm run build:sigd` a public/modulos/administracion/administracion.js
 * y expone window.SigdAdministracion.NX. Aquí solo se monta dentro del marco de Angular:
 *   - cada ruta del menú lateral llama a NX.go(<vista>);
 *   - si el módulo cambia de vista por dentro (p. ej. una cifra de Inicio abre Solicitudes),
 *     se actualiza la URL para que el menú lateral marque la opción correcta.
 * El alta de usuarios usa la API Django para crear la cuenta y emitir su correo de activación;
 * las demás pantallas del módulo conservan por ahora su repositorio local (ADR-006).
 */
interface NxApi {
  mount(el: HTMLElement, integraciones?: { crearUsuarioBackend?: (formulario: Record<string, string>) => Promise<UsuarioCreado> }): void;
  go(vista: string): void;
  active(): string;
  views: string[];
}
interface UsuarioCreado { id: string; activacion_enviada: boolean }
declare global {
  interface Window { SigdAdministracion?: { NX: NxApi } }
}

const URL_MODULO = '/modulos/administracion/administracion.js';
let carga: Promise<NxApi> | null = null;

/** Carga el script una sola vez por sesión del navegador. */
function cargarModulo(): Promise<NxApi> {
  if (window.SigdAdministracion) return Promise.resolve(window.SigdAdministracion.NX);
  return (carga ??= new Promise<NxApi>((resolve, reject) => {
    const s = document.createElement('script');
    s.src = URL_MODULO;
    s.onload = () => (window.SigdAdministracion ? resolve(window.SigdAdministracion.NX) : reject(new Error('El módulo no expuso NX')));
    s.onerror = () => { carga = null; reject(new Error('No se encontró ' + URL_MODULO + '. Ejecuta npm run build:sigd en modulos/administracion.')); };
    document.head.appendChild(s);
  }));
}

@Component({
  selector: 'sigd-modulo-administracion',
  template: `
    @if (error()) {
      <div class="aviso error" role="alert"><i class="ti ti-alert-triangle"></i><span>{{ error() }}</span></div>
    }
    <div #anfitrion class="nx-anfitrion"></div>
  `,
  styles: `:host { display: block; } .nx-anfitrion { min-height: 60vh; }`,
})
export class ModuloAdministracion implements OnDestroy {
  /** Vista del módulo; llega desde `data: { vista }` de la ruta. */
  vista = input.required<string>();
  private anfitrion = viewChild.required<ElementRef<HTMLElement>>('anfitrion');
  private router = inject(Router);
  private http = inject(HttpClient);
  private sesion = inject(SesionService);
  protected error = signal<string | null>(null);
  private nx: NxApi | null = null;
  private observador?: MutationObserver;

  constructor() {
    effect(() => {
      const vista = this.vista();
      const el = this.anfitrion().nativeElement;
      cargarModulo()
        .then((nx) => {
          this.nx = nx;
          if (!el.firstChild) {
            nx.mount(el, { crearUsuarioBackend: (f) => this.crearUsuarioBackend(f) });
            this.vigilarNavegacionInterna(el);
          }
          if (nx.active() !== vista) nx.go(vista);
          // Inicio cuenta los accesos: se le avisa ya que está montado y escuchando.
          this.sesion.avisarInicioDeSesion();
        })
        .catch((e: Error) => this.error.set(e.message));
    });
  }

  /** Persiste el alta en Django. Angular añade la cabecera CSRF y conserva la cookie de sesión. */
  private async crearUsuarioBackend(f: Record<string, string>): Promise<UsuarioCreado> {
    const roles: Record<string, string> = {
      'Docente': 'DOCENTE',
      'Jefe de carrera': 'JEFE_CARRERA',
      'Rectoría': 'RECTORIA',
      'Vicerrectoría': 'VICERRECTORIA',
      'Administrador general': 'ADMINISTRADOR',
    };
    const rol = roles[f['role']];
    if (!rol) throw new Error(`El rol «${f['role']}» aún no tiene equivalencia configurada en el backend.`);
    try {
      const respuesta = await firstValueFrom(this.http.post<{ id: string }>(`${API}/identidad/usuarios/`, {
        numero_empleado: f['num']?.trim(),
        nombres: f['name']?.trim(),
        primer_apellido: '',
        segundo_apellido: '',
        correo: f['mail']?.trim(),
        rol,
      }, { observe: 'response' }));
      if (!respuesta.body) throw new Error('El backend creó la cuenta, pero no devolvió sus datos.');
      return { id: respuesta.body.id, activacion_enviada: respuesta.headers.get('X-Activation-Email-Sent') === 'true' };
    } catch (error) {
      const respuesta = error as HttpErrorResponse;
      const mensaje = respuesta.error?.mensaje || respuesta.error?.detail;
      throw new Error(mensaje || 'No se pudo crear la cuenta. Revisa tu sesión y vuelve a intentarlo.');
    }
  }

  /** Si el módulo cambia de vista por su cuenta, la URL lo sigue (sin recargar nada). */
  private vigilarNavegacionInterna(el: HTMLElement) {
    const raiz = el.querySelector('#nxhost')?.shadowRoot;
    if (!raiz) return;
    this.observador = new MutationObserver(() => {
      const activa = raiz.querySelector('.view.active')?.id?.replace('view-', '');
      if (activa && activa !== this.vista() && this.nx?.views.includes(activa)) {
        this.router.navigate(['/admin', activa], { replaceUrl: true });
      }
    });
    raiz.querySelectorAll('.view').forEach((v) => this.observador!.observe(v, { attributes: true, attributeFilter: ['class'] }));
  }

  ngOnDestroy() {
    this.observador?.disconnect();
  }
}
