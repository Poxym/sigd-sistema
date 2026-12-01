"""Controladores de integración. Reglas y autorización permanecen en el dominio común."""
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_http_methods
from apps.core.dominio import RepositorioDominio
from apps.identidad.api.views import cookie_sesion, respuesta

# Rutas explícitas: no es un proxy abierto. Las operaciones administrativas conservan los permisos del dominio.
EXACTAS = {'bootstrap', 'login', 'logout', 'password', 'documents', 'evidence', 'notifications/read',
           'catalog/publish', 'statistics', 'admin/tables', 'admin/record', 'admin/workspace',
           'admin/employee', 'admin/user', 'admin/period', 'periods'}


@csrf_protect
@require_http_methods(['GET', 'POST', 'PUT', 'DELETE'])
def dominio(request, ruta):
    import re
    valid = ruta in EXACTAS or re.fullmatch(r'documents/[a-zA-Z0-9_-]+(?:/(?:save|submit|review|visit|migrate|evidence|export))?', ruta) or re.fullmatch(r'evidence/[a-zA-Z0-9_-]+', ruta)
    if not valid:
        return JsonResponse({'error': 'Ruta no encontrada.'}, status=404)
    if request.GET:
        # Se reenvían solo filtros conocidos; el transporte nunca interpreta URLs del cliente.
        if set(request.GET) - {'period'}:
            return JsonResponse({'error': 'Filtro no permitido.'}, status=400)
        # Los reportes actuales consultan el periodo vigente; filtros históricos se sirven por el controlador específico.
        return JsonResponse({'error': 'Usa el controlador de reportes para filtros históricos.'}, status=400)
    body = request.body if request.method not in ('GET', 'HEAD') else None
    result = RepositorioDominio().solicitar('/api/' + ruta, request.method, body, cookie_sesion(request),
        {k: request.headers[k] for k in ('Content-Type', 'Idempotency-Key', 'X-Filename') if k in request.headers})
    return respuesta(result)


@require_http_methods(['GET'])
def salud(request):
    result = RepositorioDominio().solicitar('/api/health')
    return respuesta(result)


@require_http_methods(['GET'])
def recurso_plan(request, recurso=''):
    # Solo activos conocidos; nunca usar una ruta de archivo elegida por el navegador.
    rutas = {'': '/', 'app.js': '/app.js', 'api-client.js': '/api-client.js', 'puente.js': '/plan-bridge.js'}
    if recurso not in rutas:
        return HttpResponse(status=404)
    result = RepositorioDominio().solicitar(rutas[recurso])
    if recurso == '' and result.estado == 200:
        text = result.cuerpo.decode('utf-8').replace('src="/api-client.js"', 'src="/integraciones/plan/api-client.js"').replace('src="/app.js"', 'src="/integraciones/plan/app.js"')
        text = text.replace('</body>', '<script src="/integraciones/plan/puente.js"></script></body>')
        r = HttpResponse(text, content_type='text/html; charset=utf-8')
        r['Cache-Control'] = 'no-store'
        r['Content-Security-Policy'] = "frame-ancestors 'self'"
        return r
    return respuesta(result)
