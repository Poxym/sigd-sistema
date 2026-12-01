import { Component, HostListener, computed, inject } from '@angular/core';
import { DomSanitizer } from '@angular/platform-browser';
import { ActivatedRoute, Router } from '@angular/router';
import { SesionService } from '../../core/sesion/sesion.service';

@Component({
  selector: 'sigd-plan-integrado',
  template: `<iframe title="Plan de Trabajo SIGD" [src]="src" referrerpolicy="same-origin"></iframe>`,
  styles: [`:host { display:block; height:100dvh; } iframe { display:block; border:0; width:100%; height:100%; }`],
})
export class PlanFrame {
  private router = inject(Router);
  private sesion = inject(SesionService);
  private route = inject(ActivatedRoute);
  readonly src = inject(DomSanitizer).bypassSecurityTrustResourceUrl(
    `/integraciones/plan/?pantalla=${encodeURIComponent(this.route.snapshot.data['pantalla'] ?? 'mi-plan')}`,
  );

  @HostListener('window:message', ['$event'])
  mensaje(event: MessageEvent) {
    if (event.origin !== window.location.origin || event.source !== document.querySelector('iframe')?.contentWindow) return;
    const data = event.data;
    if (data?.type === 'sigd:sesion-cerrada') { this.sesion.limpiar(); void this.router.navigateByUrl('/acceso'); }
    if (data?.type === 'sigd:clave-actualizada') window.location.assign('/');
    if (data?.type === 'sigd:modulo') {
      const paths: Record<string, string> = { admin: '/admin', plan: '/plan', informe: '/informe', reportes: '/reportes' };
      if (paths[data.modulo]) void this.router.navigateByUrl(paths[data.modulo]);
    }
  }
}
