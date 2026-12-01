import { ErrorAcceso } from '../../../core/sesion/perfil.model';

/** Textos de respaldo por si el servidor no manda `mensaje` (o el error no viene del backend). */
const TEXTOS: Record<string, string> = {
  credenciales: 'Correo o contraseña incorrectos.',
  desafio_invalido: 'Esta solicitud ya no es válida. Vuelve a empezar.',
  codigo_incorrecto: 'El código no es correcto.',
  codigo_expirado: 'El código venció.',
  intentos_agotados: 'Agotaste los intentos para este código.',
  reenvio_no_permitido: 'Todavía no puedes pedir otro código.',
  contrasena_invalida: 'La contraseña nueva no cumple los requisitos.',
};

/** Normaliza cualquier error (HttpErrorResponse u objeto del repositorio en memoria) a `ErrorAcceso`. */
export function leerError(e: unknown): ErrorAcceso {
  const cuerpo = (e as { error?: Partial<ErrorAcceso> } | null)?.error;
  const codigo = typeof cuerpo?.codigo === 'string' ? cuerpo.codigo : 'desconocido';
  const mensaje = cuerpo?.mensaje || TEXTOS[codigo] || 'No fue posible completar la operación. Intenta de nuevo.';
  return { codigo, mensaje, detalle: cuerpo?.detalle };
}
