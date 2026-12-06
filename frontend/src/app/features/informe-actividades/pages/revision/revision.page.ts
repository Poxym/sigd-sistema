import { ChangeDetectionStrategy, Component, inject, input } from '@angular/core';
import { ModuloActivoService } from '../../../../core/modulos/modulo-activo.service';
import { EncabezadoPagina } from '../../../../shared/ui/encabezado-pagina/encabezado-pagina';
import { EnConstruccion } from '../../components/en-construccion/en-construccion';

/** Revisión de un informe por Jefatura (review del prototipo v3). Solo JEFE_CARRERA. */
@Component({
  selector: 'sigd-inf-revision',
  imports: [EncabezadoPagina, EnConstruccion],
  templateUrl: './revision.page.html',
  styleUrl: './revision.page.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class RevisionPage {
  protected activo = inject(ModuloActivoService);
  /** Parámetro `:id` de la ruta. */
  id = input.required<string>();
}
