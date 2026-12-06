import { ChangeDetectionStrategy, Component, input } from '@angular/core';

/** Tarjeta provisional de una pantalla del Informe que se migra en una etapa posterior. Usa `.pendiente` de _sigd.scss. */
@Component({
  selector: 'sigd-inf-en-construccion',
  templateUrl: './en-construccion.html',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class EnConstruccion {
  etapa = input.required<number>();
  descripcion = input.required<string>();
}
