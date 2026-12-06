import { ChangeDetectionStrategy, Component, computed, inject } from '@angular/core';
import { ModuloActivoService } from '../../../../core/modulos/modulo-activo.service';
import { SesionService } from '../../../../core/sesion/sesion.service';
import { EncabezadoPagina } from '../../../../shared/ui/encabezado-pagina/encabezado-pagina';
import { EnConstruccion } from '../../components/en-construccion/en-construccion';
import { PanelDelDocente } from '../../components/panel-docente/panel-docente';

/**
 * «Panel de control» del Informe (dp / dj del prototipo v3).
 * Quien tiene rol DOCENTE ve su panel de docente (también Luis, que además es jefe: su Jefatura está en
 * «Revisión de informes»); si no (Coordinación), el panel de Jefatura.
 */
@Component({
  selector: 'sigd-inf-panel',
  imports: [EncabezadoPagina, EnConstruccion, PanelDelDocente],
  templateUrl: './panel.page.html',
  styleUrl: './panel.page.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class PanelPage {
  protected activo = inject(ModuloActivoService);
  private sesion = inject(SesionService);
  protected esDocente = computed(() => this.sesion.perfil()?.roles.includes('DOCENTE') ?? false);
}
