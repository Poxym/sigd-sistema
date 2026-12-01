import { HttpErrorResponse } from '@angular/common/http';
import { TestBed } from '@angular/core/testing';
import { firstValueFrom } from 'rxjs';
import { ErrorAcceso } from './perfil.model';
import { CODIGO_DEMO, PASSWORD_DEMO, SesionMemoriaRepository, SesionRepository } from './sesion.repository';
import { SesionService } from './sesion.service';

const ANA = 'ana.ramirez@unistmo.example';

/** Espera que el observable falle y devuelve el cuerpo `{codigo, mensaje, detalle}` y el HTTP. */
async function error(p: Promise<unknown>): Promise<ErrorAcceso & { status: number }> {
  try {
    await p;
  } catch (e) {
    const h = e as HttpErrorResponse;
    return { ...(h.error as ErrorAcceso), status: h.status };
  }
  throw new Error('Se esperaba un error');
}

// Patrón de prueba: se sustituye el repositorio por la implementación en memoria.
describe('SesionService', () => {
  let s: SesionService;
  let repo: SesionMemoriaRepository;
  let ahora: number;

  beforeEach(() => {
    sessionStorage.clear();
    TestBed.configureTestingModule({ providers: [{ provide: SesionRepository, useClass: SesionMemoriaRepository }] });
    s = TestBed.inject(SesionService);
    repo = TestBed.inject(SesionRepository) as SesionMemoriaRepository;
    ahora = Date.parse('2026-11-30T18:50:00Z');
    repo.ahora = () => ahora;
  });

  async function entrar(correo: string) {
    await firstValueFrom(s.iniciarAcceso({ correo, password: PASSWORD_DEMO }));
    return firstValueFrom(s.verificarCodigo(CODIGO_DEMO));
  }

  describe('acceso con código', () => {
    it('correo + contraseña emite un desafío y aún no hay sesión', async () => {
      const d = await firstValueFrom(s.iniciarAcceso({ correo: ` ${ANA.toUpperCase()} `, password: PASSWORD_DEMO }));
      expect(d.proposito).toBe('ACCESO');
      expect(d.correo_enmascarado).toBe('an***@unistmo.example');
      expect(d.intentos_restantes).toBe(3);
      expect(d.reenvios_restantes).toBe(3);
      expect(Date.parse(d.expira_en) - ahora).toBe(15 * 60_000);
      expect(d.codigo_demo).toBe(CODIGO_DEMO);
      expect(s.desafio()).toEqual(d);
      expect(s.autenticado()).toBe(false);
    });

    it('el código correcto inicia la sesión, limpia el desafío y avisa una vez a los módulos', async () => {
      const avisos: unknown[] = [];
      const oyente = (e: Event) => avisos.push((e as CustomEvent).detail);
      document.addEventListener('sigd:sesion-iniciada', oyente);
      const p = await entrar(ANA);
      expect(p.nombre).toBe('Ana Ramírez');
      expect(s.autenticado()).toBe(true);
      expect(s.desafio()).toBeNull();
      s.avisarInicioDeSesion();
      s.avisarInicioDeSesion();
      document.removeEventListener('sigd:sesion-iniciada', oyente);
      expect(avisos).toEqual([{ cuenta: '209' }]);
    });

    it('docente con dos módulos va al selector', async () => {
      await entrar(ANA);
      expect(s.modulos().map((m) => m.id)).toEqual(['plan', 'informe']);
      expect(s.rutaInicial()).toBe('/modulos');
    });

    it('Vicerrectoría entra directo a Reportes', async () => {
      await entrar('vicerrectoria@unistmo.example');
      expect(s.rutaInicial()).toBe('/reportes');
    });

    it('ya no se entra por número de empleado', async () => {
      const e = await error(firstValueFrom(s.iniciarAcceso({ correo: '209', password: PASSWORD_DEMO })));
      expect(e.codigo).toBe('credenciales');
    });

    it('rechaza contraseña incorrecta sin crear desafío', async () => {
      const e = await error(firstValueFrom(s.iniciarAcceso({ correo: ANA, password: 'x' })));
      expect(e).toMatchObject({ status: 400, codigo: 'credenciales' });
      expect(e.mensaje).toBeTruthy();
      expect(s.desafio()).toBeNull();
      expect(s.autenticado()).toBe(false);
    });

    it('código incorrecto descuenta intentos y al tercero bloquea', async () => {
      await firstValueFrom(s.iniciarAcceso({ correo: ANA, password: PASSWORD_DEMO }));
      expect(await error(firstValueFrom(s.verificarCodigo('111111')))).toMatchObject({ status: 400, codigo: 'codigo_incorrecto', detalle: { intentos_restantes: 2 } });
      expect(s.desafio()?.intentos_restantes).toBe(2);
      await error(firstValueFrom(s.verificarCodigo('111111')));
      expect(s.desafio()?.intentos_restantes).toBe(1);
      expect(await error(firstValueFrom(s.verificarCodigo('111111')))).toMatchObject({ status: 429, codigo: 'intentos_agotados' });
      expect(s.desafio()?.intentos_restantes).toBe(0);
      // Ni el código correcto sirve ya.
      expect((await error(firstValueFrom(s.verificarCodigo(CODIGO_DEMO)))).codigo).toBe('intentos_agotados');
      expect(s.autenticado()).toBe(false);
    });

    it('el código vence a los 15 minutos', async () => {
      await firstValueFrom(s.iniciarAcceso({ correo: ANA, password: PASSWORD_DEMO }));
      ahora += 15 * 60_000;
      expect(await error(firstValueFrom(s.verificarCodigo(CODIGO_DEMO)))).toMatchObject({ status: 410, codigo: 'codigo_expirado' });
    });

    it('reenvío: espera 60 s, reinicia intentos y vencimiento, máximo 3', async () => {
      await firstValueFrom(s.iniciarAcceso({ correo: ANA, password: PASSWORD_DEMO }));
      await error(firstValueFrom(s.verificarCodigo('111111')));
      const pronto = await error(firstValueFrom(s.reenviarCodigo()));
      expect(pronto).toMatchObject({ status: 429, codigo: 'reenvio_no_permitido', detalle: { segundos: 60 } });

      for (const quedan of [2, 1, 0]) {
        ahora += 61_000;
        const d = await firstValueFrom(s.reenviarCodigo());
        expect(d.reenvios_restantes).toBe(quedan);
        expect(d.intentos_restantes).toBe(3);
        expect(Date.parse(d.expira_en) - ahora).toBe(15 * 60_000);
        expect(s.desafio()).toEqual(d);
      }
      ahora += 61_000;
      expect(await error(firstValueFrom(s.reenviarCodigo()))).toMatchObject({ codigo: 'reenvio_no_permitido', detalle: { segundos: 0 } });
      await firstValueFrom(s.verificarCodigo(CODIGO_DEMO));
      expect(s.autenticado()).toBe(true);
    });

    it('sin desafío en curso, verificar falla como desafio_invalido', async () => {
      expect((await error(firstValueFrom(s.verificarCodigo(CODIGO_DEMO)))).codigo).toBe('desafio_invalido');
    });

    it('olvidarDesafio descarta el desafío', async () => {
      await firstValueFrom(s.iniciarAcceso({ correo: ANA, password: PASSWORD_DEMO }));
      s.olvidarDesafio();
      expect(s.desafio()).toBeNull();
    });

    it('cerrar limpia perfil y sesión guardada', async () => {
      await entrar(ANA);
      await s.cerrar();
      expect(s.autenticado()).toBe(false);
      expect(await firstValueFrom(repo.actual())).toBeNull();
    });
  });

  describe('recuperación de contraseña', () => {
    it('responde con la misma forma exista o no la cuenta', async () => {
      const existe = await firstValueFrom(s.solicitarRecuperacion(ANA));
      const noExiste = await firstValueFrom(s.solicitarRecuperacion('nadie@unistmo.example'));
      const { desafio_id: _a, codigo_demo: _c, ...a } = existe;
      const { desafio_id: _b, ...b } = noExiste;
      expect(existe.proposito).toBe('RECUPERACION');
      expect(Object.keys(b).sort()).toEqual(Object.keys(a).sort());
      expect(b.intentos_restantes).toBe(a.intentos_restantes);
      // El desafío "vacío" nunca acepta código.
      expect((await error(firstValueFrom(s.restablecerContrasena(CODIGO_DEMO, 'Nueva#Clave2027')))).codigo).toBe('codigo_incorrecto');
    });

    it('restablece y se entra con la contraseña nueva (la vieja ya no sirve)', async () => {
      await firstValueFrom(s.solicitarRecuperacion(ANA));
      await firstValueFrom(s.restablecerContrasena(CODIGO_DEMO, 'Nueva#Clave2027'));
      expect(s.desafio()).toBeNull();
      expect((await error(firstValueFrom(s.iniciarAcceso({ correo: ANA, password: PASSWORD_DEMO })))).codigo).toBe('credenciales');
      await firstValueFrom(s.iniciarAcceso({ correo: ANA, password: 'Nueva#Clave2027' }));
      await firstValueFrom(s.verificarCodigo(CODIGO_DEMO));
      expect(s.autenticado()).toBe(true);
    });

    it('contraseña débil: 422 con mensajes y el código sigue sirviendo', async () => {
      await firstValueFrom(s.solicitarRecuperacion(ANA));
      const e = await error(firstValueFrom(s.restablecerContrasena(CODIGO_DEMO, '123')));
      expect(e).toMatchObject({ status: 422, codigo: 'contrasena_invalida' });
      expect(e.detalle?.mensajes?.length).toBeGreaterThan(0);
      await firstValueFrom(s.restablecerContrasena(CODIGO_DEMO, 'Nueva#Clave2027'));
    });

    it('un desafío de recuperación no sirve para entrar', async () => {
      await firstValueFrom(s.solicitarRecuperacion(ANA));
      expect((await error(firstValueFrom(s.verificarCodigo(CODIGO_DEMO)))).codigo).toBe('desafio_invalido');
      expect(s.autenticado()).toBe(false);
    });

    it('el reenvío de recuperación usa su propio desafío', async () => {
      await firstValueFrom(s.solicitarRecuperacion(ANA));
      ahora += 61_000;
      const d = await firstValueFrom(s.reenviarCodigo());
      expect(d.proposito).toBe('RECUPERACION');
      expect(d.reenvios_restantes).toBe(2);
    });
  });

  describe('activar cuenta', () => {
    const DIANA = 'diana.cruz@unistmo.example';
    const NUEVA = 'MiClave#Segura2027';

    it('la cuenta pendiente no puede entrar hasta activarse', async () => {
      expect((await error(firstValueFrom(s.iniciarAcceso({ correo: DIANA, password: PASSWORD_DEMO })))).codigo).toBe('credenciales');
    });

    it('elige contraseña, confirma el código, queda con sesión y luego entra normal', async () => {
      const d = await firstValueFrom(s.solicitarActivacion({ correo: ` ${DIANA} `, password: NUEVA }));
      expect(d.proposito).toBe('ACTIVACION');
      expect(d.correo_enmascarado).toBe('di***@unistmo.example');
      expect(s.autenticado()).toBe(false);
      const p = await firstValueFrom(s.activarCuenta(CODIGO_DEMO));
      expect(p.nombre).toBe('Diana Cruz');
      expect(s.autenticado()).toBe(true);
      expect(s.desafio()).toBeNull();
      await s.cerrar();
      await firstValueFrom(s.iniciarAcceso({ correo: DIANA, password: NUEVA }));
      await firstValueFrom(s.verificarCodigo(CODIGO_DEMO));
      expect(s.autenticado()).toBe(true);
    });

    it('misma respuesta si la cuenta no existe o ya está activada, y ningún código sirve', async () => {
      for (const correo of ['nadie@unistmo.example', ANA]) {
        const d = await firstValueFrom(s.solicitarActivacion({ correo, password: NUEVA }));
        expect(d.proposito).toBe('ACTIVACION');
        expect(d.codigo_demo).toBeUndefined();
        expect((await error(firstValueFrom(s.activarCuenta(CODIGO_DEMO)))).codigo).toBe('codigo_incorrecto');
      }
      // Ana sigue entrando con su contraseña de siempre.
      expect((await firstValueFrom(s.iniciarAcceso({ correo: ANA, password: PASSWORD_DEMO }))).proposito).toBe('ACCESO');
    });

    it('contraseña débil: 422 con motivos y no se crea desafío', async () => {
      const e = await error(firstValueFrom(s.solicitarActivacion({ correo: DIANA, password: '1234' })));
      expect(e).toMatchObject({ status: 422, codigo: 'contrasena_invalida' });
      expect(e.detalle?.mensajes?.length).toBeGreaterThan(0);
      expect(s.desafio()).toBeNull();
    });

    it('tres códigos incorrectos bloquean y la cuenta sigue sin activar', async () => {
      await firstValueFrom(s.solicitarActivacion({ correo: DIANA, password: NUEVA }));
      await error(firstValueFrom(s.activarCuenta('000000')));
      await error(firstValueFrom(s.activarCuenta('000000')));
      expect((await error(firstValueFrom(s.activarCuenta('000000')))).codigo).toBe('intentos_agotados');
      expect(s.desafio()?.intentos_restantes).toBe(0);
      expect((await error(firstValueFrom(s.iniciarAcceso({ correo: DIANA, password: NUEVA })))).codigo).toBe('credenciales');
    });

    it('el código de activación no sirve para entrar, y el reenvío usa su propio desafío', async () => {
      await firstValueFrom(s.solicitarActivacion({ correo: DIANA, password: NUEVA }));
      expect((await error(firstValueFrom(s.verificarCodigo(CODIGO_DEMO)))).codigo).toBe('desafio_invalido');
      ahora += 61_000;
      expect((await firstValueFrom(s.reenviarCodigo())).proposito).toBe('ACTIVACION');
      await firstValueFrom(s.activarCuenta(CODIGO_DEMO));
      expect(s.autenticado()).toBe(true);
    });
  });
});
