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

/** Recuperar contraseña, paso 2: código del correo + contraseña nueva (validada por el backend). */
@Component({
  selector: 'sigd-restablecer',
  imports: [ReactiveFormsModule, MarcoAcceso, CampoCodigo, EstadoDesafio],
  templateUrl: './restablecer.page.html',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class RestablecerPage {
  private sesion = inject(SesionService);
  private router = inject(Router);
  private ahora = relojPorSegundo();
  private campo = viewChild(CampoCodigo);

  protected desafio = this.sesion.desafio;
  protected form = inject(FormBuilder).nonNullable.group({ codigo: '', nueva: '', confirmacion: '' });
  protected verNueva = signal(false);
  protected verConfirmacion = signal(false);
  protected enviando = signal(false);
  protected error = signal<string | null>(null);
  protected errorCodigo = signal<string | null>(null);
  protected erroresNueva = signal<string[]>([]);
  protected errorConfirmacion = signal<string | null>(null);
  protected aviso = signal<string | null>(null);
  private agotado = signal(false);

  protected vencido = computed(() => !!this.desafio() && segundosHasta(this.desafio()!.expira_en, this.ahora()) <= 0);
  protected bloqueado = computed(() => this.agotado() || this.desafio()?.intentos_restantes === 0);

  constructor() {
    afterNextRender(() => this.campo()?.enfocar());
  }

  private limpiarErrores(): void {
    this.error.set(null);
    this.errorCodigo.set(null);
    this.erroresNueva.set([]);
    this.errorConfirmacion.set(null);
    this.aviso.set(null);
  }

  restablecer(): void {
    this.limpiarErrores();
    const { codigo, nueva, confirmacion } = this.form.getRawValue();
    if (codigo.length !== 6) this.errorCodigo.set('Escribe los 6 dígitos del código.');
    if (!nueva) this.erroresNueva.set(['Escribe tu contraseña nueva.']);
    if (!confirmacion) this.errorConfirmacion.set('Vuelve a escribir la contraseña nueva.');
    else if (nueva && confirmacion !== nueva) this.errorConfirmacion.set('Las contraseñas no coinciden.');
    if (this.errorCodigo()) return this.campo()?.enfocar();
    if (this.erroresNueva().length) return document.getElementById('nueva')?.focus();
    if (this.errorConfirmacion()) return document.getElementById('confirmacion')?.focus();

    this.enviando.set(true);
    this.sesion.restablecerContrasena(codigo, nueva).subscribe({
      next: () => this.router.navigateByUrl('/acceso?aviso=contrasena-actualizada'),
      error: (e) => {
        this.enviando.set(false);
        this.alFallar(leerError(e));
      },
    });
  }

  protected alReenviar(): void {
    this.limpiarErrores();
    this.agotado.set(false);
    this.form.controls.codigo.reset();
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
        this.form.controls.codigo.reset();
        this.campo()?.enfocar();
        return;
      }
      case 'contrasena_invalida':
        this.erroresNueva.set(e.detalle?.mensajes?.length ? e.detalle.mensajes : [e.mensaje]);
        this.form.patchValue({ nueva: '', confirmacion: '' });
        setTimeout(() => document.getElementById('nueva')?.focus());
        return;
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

  protected volverARecuperar(): void {
    this.sesion.olvidarDesafio();
    this.router.navigateByUrl('/acceso/recuperar');
  }

  protected volver(): void {
    this.sesion.olvidarDesafio();
    this.router.navigateByUrl('/acceso');
  }
}
