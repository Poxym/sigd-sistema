import { Routes } from '@angular/router';
import { PlanFrame } from './plan-frame';

export default [
  { path: '', pathMatch: 'full', redirectTo: 'mi-plan' },
  ...['mi-plan', 'historial', 'bandeja', 'notificaciones', 'ayuda'].map(pantalla => ({
    path: pantalla, component: PlanFrame, data: { pantalla },
  })),
] satisfies Routes;
