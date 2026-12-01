import { ChangeDetectionStrategy, Component, afterNextRender, computed, inject, signal, viewChild } from '@angular/core';
import { FormBuilder, ReactiveFormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { ErrorAcceso } from '../../core/sesion/perfil.model';
import { SesionService } from '../../core/sesion/sesion.service';
import { CampoCodigo } from './comun/campo-codigo';
import { falloDeCodigo, leerError } from './comun/errores';
import { EstadoDesafio } from './comun/estado-desafio';
import { MarcoAcceso } from './comun/marco-acceso';

/**
 * Pantalla del código de 6 dígitos que llegó al correo. Sirve para el acceso (/acceso/verificar) y para
 * activar la cuenta (/acceso/activar/verificar): en los dos casos, al verificarlo se inicia la sesión.
 */
@Component({
  selector: 'sigd-verificar',
  imports: [ReactiveFormsModule, MarcoAcceso, CampoCodigo, EstadoDesafio],
  templateUrl: './verificar.page.html',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class VerificarPage {
  private sesion = inject(SesionService);
  private router = inject(Router);
  private campo = viewChild(CampoCodigo);
  private estado = viewChild(EstadoDesafio);

  protected desafio = this.sesion.desafio;
  /** El desafío se lee una vez: al terminar, el servicio lo limpia y el texto no debe cambiar. */
  protected activacion = this.desafio()?.proposito === 'ACTIVACION';
  protected form = inject(FormBuilder).nonNullable.group({ codigo: '' });
  private get codigo() { return this.form.controls.codigo; }
  protected enviando = signal(false);
  protected error = signal<string | null>(null);
  protected errorCodigo = signal<string | null>(null);
  protected aviso = signal<string | null>(null);
  private agotado = signal(false);

  protected vencido = computed(() => this.estado()?.vencido() ?? false);
  protected bloqueado = computed(() => this.agotado() || this.desafio()?.intentos_restantes === 0);

  constructor() {
    afterNextRender(() => this.campo()?.enfocar());
  }

  verificar(): void {
    this.error.set(null);
    this.errorCodigo.set(null);
    this.aviso.set(null);
    if (this.codigo.value.length !== 6) {
      this.errorCodigo.set('Escribe los 6 dígitos del código.');
      this.campo()?.enfocar();
      return;
    }
    this.enviando.set(true);
    const verificar = this.activacion ? this.sesion.activarCuenta(this.codigo.value) : this.sesion.verificarCodigo(this.codigo.value);
    verificar.subscribe({
      next: () => this.router.navigateByUrl(this.sesion.rutaInicial()),
      error: (e) => {
        this.enviando.set(false);
        this.alFallar(leerError(e));
      },
    });
  }

  protected alReenviar(): void {
    this.error.set(null);
    this.errorCodigo.set(null);
    this.agotado.set(false);
    this.codigo.reset();
    this.aviso.set(`Te enviamos un código nuevo a ${this.desafio()?.correo_enmascarado ?? 'tu correo'}. El anterior ya no sirve.`);
    this.campo()?.enfocar();
  }

  protected alFallar(e: ErrorAcceso): void {
    this.aviso.set(null);
    const f = falloDeCodigo(e, this.desafio()?.intentos_restantes);
    if (f.agotado) this.agotado.set(true);
    this.error.set(f.error ?? null);
    if (f.errorCodigo) {
      this.errorCodigo.set(f.errorCodigo);
      this.codigo.reset();
      this.campo()?.enfocar();
    }
  }

  protected volver(): void {
    this.sesion.olvidarDesafio();
    this.router.navigateByUrl(this.activacion ? '/acceso/activar' : '/acceso');
  }
}
