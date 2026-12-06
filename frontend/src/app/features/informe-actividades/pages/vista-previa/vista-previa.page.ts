import { ChangeDetectionStrategy, Component, inject, input } from '@angular/core';
import { ModuloActivoService } from '../../../../core/modulos/modulo-activo.service';
import { EncabezadoPagina } from '../../../../shared/ui/encabezado-pagina/encabezado-pagina';
import { EnConstruccion } from '../../components/en-construccion/en-construccion';

/**
 * Vista previa del informe (preview del prototipo v3). Dos rutas la usan:
 * - `mi-informe/vista-previa` (docente): el informe actual, o `?informe=<id>` para un periodo anterior;
 * - `revision/:id/vista-previa` (Jefatura).
 */
@Component({
  selector: 'sigd-inf-vista-previa',
  imports: [EncabezadoPagina, EnConstruccion],
  templateUrl: './vista-previa.page.html',
  styleUrl: './vista-previa.page.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class VistaPreviaPage {
  protected activo = inject(ModuloActivoService);
  /** Parámetro `:id` de la ruta de Jefatura. */
  id = input<string>();
  /** Parámetro `?informe=` de la ruta del docente. */
  informe = input<string>();
}
