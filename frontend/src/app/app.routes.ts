import { inject } from '@angular/core';
import { Routes } from '@angular/router';
import { invitadoGuard, moduloGuard, sesionGuard } from './core/sesion/sesion.guards';
import { SesionService } from './core/sesion/sesion.service';
import { desafioGuard } from './features/acceso/comun/desafio.guard';
import { Shell } from './layout/shell/shell';

/**
 * Rutas raíz. Cada módulo se carga perezosamente desde features/<modulo>/<modulo>.routes.ts
 * y solo si el perfil lo incluye (moduloGuard). Los segmentos coinciden con MODULOS[].ruta.
 */
export const routes: Routes = [
  {
    // Acceso por correo + código (docs/LOGIN_CONTRATO.md). Todo solo para invitados; verificar y restablecer
    // además exigen un desafío en curso del propósito correcto (si no, regresan a /acceso).
    path: 'acceso',
    children: [
      { path: '', pathMatch: 'full', canActivate: [invitadoGuard], loadComponent: () => import('./features/acceso/acceso.page').then((m) => m.AccesoPage) },
      { path: 'verificar', canActivate: [invitadoGuard, desafioGuard('ACCESO')], loadComponent: () => import('./features/acceso/verificar.page').then((m) => m.VerificarPage) },
      { path: 'recuperar', canActivate: [invitadoGuard], loadComponent: () => import('./features/acceso/recuperar.page').then((m) => m.RecuperarPage) },
      { path: 'restablecer', canActivate: [invitadoGuard, desafioGuard('RECUPERACION')], loadComponent: () => import('./features/acceso/restablecer.page').then((m) => m.RestablecerPage) },
      { path: 'activar', canActivate: [invitadoGuard], loadComponent: () => import('./features/acceso/activar.page').then((m) => m.ActivarPage) },
      // La misma pantalla del código que el acceso; cambia el texto y a qué endpoint llama.
      { path: 'activar/verificar', canActivate: [invitadoGuard, desafioGuard('ACTIVACION')], loadComponent: () => import('./features/acceso/verificar.page').then((m) => m.VerificarPage) },
      { path: '**', redirectTo: '' },
    ],
  },
  { path: 'modulos', canActivate: [sesionGuard], loadComponent: () => import('./layout/selector-modulo/selector-modulo').then((m) => m.SelectorModulo) },
  {
    path: '',
    component: Shell,
    canActivate: [sesionGuard],
    children: [
      { path: 'admin', canMatch: [moduloGuard('admin')], loadChildren: () => import('./features/administracion/administracion.routes') },
      { path: 'plan', canMatch: [moduloGuard('plan')], loadChildren: () => import('./features/plan-trabajo/plan-trabajo.routes') },
      { path: 'informe', canMatch: [moduloGuard('informe')], loadChildren: () => import('./features/informe-actividades/informe-actividades.routes') },
      { path: 'reportes', canMatch: [moduloGuard('reportes')], loadChildren: () => import('./features/reportes/reportes.routes') },
      { path: '', pathMatch: 'full', redirectTo: () => inject(SesionService).rutaInicial() },
    ],
  },
  { path: '**', redirectTo: '' },
];
