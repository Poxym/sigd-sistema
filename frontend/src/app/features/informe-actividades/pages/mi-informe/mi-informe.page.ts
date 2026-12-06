import { ChangeDetectionStrategy, Component, inject } from '@angular/core';
import { ModuloActivoService } from '../../../../core/modulos/modulo-activo.service';
import { EncabezadoPagina } from '../../../../shared/ui/encabezado-pagina/encabezado-pagina';
import { EnConstruccion } from '../../components/en-construccion/en-construccion';

/** «Mi informe»: editor de las secciones A–I (editor del prototipo v3). Solo DOCENTE. */
@Component({
  selector: 'sigd-inf-mi-informe',
  imports: [EncabezadoPagina, EnConstruccion],
  templateUrl: './mi-informe.page.html',
  styleUrl: './mi-informe.page.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class MiInformePage {
  protected activo = inject(ModuloActivoService);
}
