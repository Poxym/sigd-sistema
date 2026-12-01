import { inject } from '@angular/core';
import { CanActivateFn, Router } from '@angular/router';
import { Desafio } from '../../../core/sesion/perfil.model';
import { SesionService } from '../../../core/sesion/sesion.service';

/** `verificar`, `restablecer` y `activar/verificar` solo tienen sentido con un desafío en curso del propósito correcto. */
export const desafioGuard = (proposito: Desafio['proposito']): CanActivateFn => () => {
  const desafio = inject(SesionService).desafio();
  return desafio?.proposito === proposito || inject(Router).parseUrl('/acceso');
};
