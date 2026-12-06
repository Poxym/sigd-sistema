import { ChangeDetectionStrategy, Component, inject } from '@angular/core';
import { ModuloActivoService } from '../../../../core/modulos/modulo-activo.service';
import { EncabezadoPagina } from '../../../../shared/ui/encabezado-pagina/encabezado-pagina';
import { EnConstruccion } from '../../components/en-construccion/en-construccion';

/** «Revisión de informes»: lista de Jefatura (dj del prototipo v3). Solo JEFE_CARRERA. */
@Component({
  selector: 'sigd-inf-revision-lista',
  imports: [EncabezadoPagina, EnConstruccion],
  templateUrl: './revision-lista.page.html',
  styleUrl: './revision-lista.page.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class RevisionListaPage {
  protected activo = inject(ModuloActivoService);
}
