import { ChangeDetectionStrategy, Component, afterNextRender, inject, signal } from '@angular/core';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { SesionService } from '../../core/sesion/sesion.service';
import { errorDeCorreo, leerError } from './comun/errores';
import { MarcoAcceso } from './comun/marco-acceso';

/**
 * Activar cuenta, paso 1: para quien ya fue dado de alta por Administración y todavía no tiene contraseña.
 * Pide correo, contraseña y confirmación; luego se envía un código al correo (/acceso/activar/verificar).
 * La respuesta es la misma exista o no la cuenta.
 */
@Component({
  selector: 'sigd-activar',
  imports: [ReactiveFormsModule, RouterLink, MarcoAcceso],
  templateUrl: './activar.page.html',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class ActivarPage {
  private sesion = inject(SesionService);
  private router = inject(Router);
  protected form = inject(FormBuilder).nonNullable.group({
    correo: ['', [Validators.required, Validators.email]],
    password: '',
    confirmacion: '',
  });
  protected verClave = signal(false);
  protected verConfirmacion = signal(false);
  protected enviando = signal(false);
  protected error = signal<string | null>(null);
  protected erroresClave = signal<string[]>([]);
  protected errorConfirmacion = signal<string | null>(null);
  protected intentado = signal(false);

  constructor() {
    this.sesion.olvidarDesafio();
    afterNextRender(() => document.getElementById('correo')?.focus());
  }

  protected errorCorreo(): string | null {
    return errorDeCorreo(this.form.controls.correo, this.intentado());
  }

  activar(): void {
    this.intentado.set(true);
    this.error.set(null);
    this.erroresClave.set([]);
    this.errorConfirmacion.set(null);
    const { correo, password, confirmacion } = this.form.getRawValue();
    if (!password) this.erroresClave.set(['Elige una contraseña.']);
    if (!confirmacion) this.errorConfirmacion.set('Vuelve a escribir la contraseña.');
    else if (password && confirmacion !== password) this.errorConfirmacion.set('Las contraseñas no coinciden.');
    if (this.errorCorreo()) return document.getElementById('correo')?.focus();
    if (this.erroresClave().length) return document.getElementById('pw')?.focus();
    if (this.errorConfirmacion()) return document.getElementById('confirmacion')?.focus();

    this.enviando.set(true);
    this.sesion.solicitarActivacion({ correo, password }).subscribe({
      next: () => this.router.navigateByUrl('/acceso/activar/verificar'),
      error: (e) => {
        this.enviando.set(false);
        const err = leerError(e);
        if (err.codigo === 'contrasena_invalida') {
          // Los motivos vienen de los validadores de Django (mismas reglas que al restablecer).
          this.erroresClave.set(err.detalle?.mensajes?.length ? err.detalle.mensajes : [err.mensaje]);
          this.form.patchValue({ password: '', confirmacion: '' });
          setTimeout(() => document.getElementById('pw')?.focus());
          return;
        }
        this.error.set(err.mensaje);
      },
    });
  }
}
