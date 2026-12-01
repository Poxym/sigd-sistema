import { ChangeDetectionStrategy, Component, afterNextRender, computed, inject, signal, viewChild } from '@angular/core';
import { FormBuilder, ReactiveFormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { ErrorAcceso } from '../../core/sesion/perfil.model';
import { SesionService } from '../../core/sesion/sesion.service';
import { CampoCodigo } from './comun/campo-codigo';
import { leerError } from './comun/errores';
import { EstadoDesafio } from './comun/estado-desafio';
import { MarcoAcceso } from './comun/marco-acceso';
import { relojPorSegundo, segundosHasta } from './comun/tiempo';

/** Paso 2 del acceso: el código de 6 dígitos que llegó al correo. Al verificarlo se inicia la sesión. */
@Component({
  selector: 'sigd-verificar',
  imports: [ReactiveFormsModule, MarcoAcceso, CampoCodigo, EstadoDesafio],
  templateUrl: './verificar.page.html',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class VerificarPage {
  private sesion = inject(SesionService);
  private router = inject(Router);
  private ahora = relojPorSegundo();
  private campo = viewChild(CampoCodigo);

  protected desafio = this.sesion.desafio;
  protected form = inject(FormBuilder).nonNullable.group({ codigo: '' });
  private get codigo() { return this.form.controls.codigo; }
  protected enviando = signal(false);
  protected error = signal<string | null>(null);
  protected errorCodigo = signal<string | null>(null);
  protected aviso = signal<string | null>(null);
  private agotado = signal(false);

  protected vencido = computed(() => !!this.desafio() && segundosHasta(this.desafio()!.expira_en, this.ahora()) <= 0);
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
    this.sesion.verificarCodigo(this.codigo.value).subscribe({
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
    switch (e.codigo) {
      case 'codigo_incorrecto': {
        const quedan = e.detalle?.intentos_restantes ?? this.desafio()?.intentos_restantes;
        if (quedan === 0) { this.agotado.set(true); this.error.set('Agotaste los intentos para este código.'); return; }
        this.errorCodigo.set(`El código no es correcto.${quedan != null ? ` Te ${quedan === 1 ? 'queda 1 intento' : `quedan ${quedan} intentos`}.` : ''}`);
        this.codigo.reset();
        this.campo()?.enfocar();
        return;
      }
      case 'intentos_agotados':
      case 'desafio_invalido':
        this.agotado.set(true);
        this.error.set(e.mensaje);
        return;
      case 'codigo_expirado':
        this.error.set(`${e.mensaje} Pide uno nuevo con «Reenviar código» o vuelve a empezar.`);
        return;
      default:
        this.error.set(e.mensaje);
    }
  }

  protected volver(): void {
    this.sesion.olvidarDesafio();
    this.router.navigateByUrl('/acceso');
  }
}
