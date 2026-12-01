import { TestBed } from '@angular/core/testing';
import { Router, UrlTree, provideRouter } from '@angular/router';
import { firstValueFrom } from 'rxjs';
import { moduloGuard } from './sesion.guards';
import { CODIGO_DEMO, PASSWORD_DEMO, SesionMemoriaRepository, SesionRepository } from './sesion.repository';
import { SesionService } from './sesion.service';

async function entrar(correo: string) {
  const s = TestBed.inject(SesionService);
  await firstValueFrom(s.iniciarAcceso({ correo, password: PASSWORD_DEMO }));
  await firstValueFrom(s.verificarCodigo(CODIGO_DEMO));
}

describe('moduloGuard', () => {
  beforeEach(() => {
    TestBed.configureTestingModule({ providers: [provideRouter([]), { provide: SesionRepository, useClass: SesionMemoriaRepository }] });
  });

  it('un docente que pide Administración vuelve al selector', async () => {
    await entrar('ana.ramirez@unistmo.example');
    const r = await TestBed.runInInjectionContext(() => moduloGuard('admin')({} as never, [], {} as never) as Promise<boolean | UrlTree>);
    expect(TestBed.inject(Router).serializeUrl(r as UrlTree)).toBe('/modulos');
  });

  it('deja pasar a un módulo del perfil', async () => {
    await entrar('ana.ramirez@unistmo.example');
    expect(await TestBed.runInInjectionContext(() => moduloGuard('plan')({} as never, [], {} as never))).toBe(true);
  });
});
