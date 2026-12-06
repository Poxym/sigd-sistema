import { Routes } from '@angular/router';
import { proveerRepositorio } from '../../core/repositorios/proveer-repositorio';
import { AvisosService } from './comun/avisos';
import { rolInformeGuard } from './comun/permisos';
import { InformeModulo } from './informe-modulo';
import { InformeHttpRepository } from './data-access/informe.http.repository';
import { InformeMemoriaRepository } from './data-access/informe.memoria.repository';
import { InformeRepository } from './data-access/informe.repository';

/**
 * Rutas del módulo Informe de Actividades.
 * El menú (core/modulos/modulos.registry.ts) solo tiene panel, mi-informe y revision; las demás pantallas
 * son subrutas sin entrada en el menú. El repositorio se elige con `proveerRepositorio` (http | memoria).
 */
const vistaPrevia = () => import('./pages/vista-previa/vista-previa.page').then((m) => m.VistaPreviaPage);

export default [
  {
    path: '',
    component: InformeModulo,
    providers: [proveerRepositorio(InformeRepository, InformeHttpRepository, InformeMemoriaRepository), AvisosService],
    children: [
      { path: '', pathMatch: 'full', redirectTo: 'panel' },
      { path: 'panel', loadComponent: () => import('./pages/panel/panel.page').then((m) => m.PanelPage) },
      {
        path: 'mi-informe',
        canActivate: [rolInformeGuard('DOCENTE')],
        children: [
          { path: '', loadComponent: () => import('./pages/mi-informe/mi-informe.page').then((m) => m.MiInformePage) },
          { path: 'vista-previa', loadComponent: vistaPrevia },
        ],
      },
      {
        path: 'revision',
        canActivate: [rolInformeGuard('JEFE_CARRERA')],
        children: [
          { path: '', loadComponent: () => import('./pages/revision-lista/revision-lista.page').then((m) => m.RevisionListaPage) },
          { path: ':id', loadComponent: () => import('./pages/revision/revision.page').then((m) => m.RevisionPage) },
          { path: ':id/vista-previa', loadComponent: vistaPrevia },
        ],
      },
    ],
  },
] satisfies Routes;
