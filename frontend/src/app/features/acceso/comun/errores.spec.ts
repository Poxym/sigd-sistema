import { leerError } from './errores';

describe('leerError', () => {
  it('usa el cuerpo del backend tal cual', () => {
    const e = leerError({ error: { codigo: 'codigo_incorrecto', mensaje: 'Código incorrecto.', detalle: { intentos_restantes: 2 } } });
    expect(e).toEqual({ codigo: 'codigo_incorrecto', mensaje: 'Código incorrecto.', detalle: { intentos_restantes: 2 } });
  });

  it('pone un texto de respaldo si falta el mensaje o el error no es del backend', () => {
    expect(leerError({ error: { codigo: 'credenciales' } }).mensaje).toBe('Correo o contraseña incorrectos.');
    expect(leerError(new Error('red')).codigo).toBe('desconocido');
    expect(leerError(null).mensaje).toContain('No fue posible');
  });
});
