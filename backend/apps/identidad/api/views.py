"""Acceso institucional único: credenciales y cookie sigd del dominio canónico."""
import json
from django.http import HttpResponse, JsonResponse
from django.middleware.csrf import get_token, rotate_token
from django.views.decorators.csrf import csrf_protect, ensure_csrf_cookie
from django.views.decorators.http import require_http_methods
from apps.core.dominio import RepositorioDominio

ROLES = {'teacher': 'DOCENTE', 'head': 'JEFE_CARRERA', 'admin': 'ADMINISTRADOR',
         'vice': 'VICERRECTORIA', 'rector': 'RECTORIA', 'secretary': 'SECRETARIA_ACADEMICA'}


def cookie_sesion(request):
    value = request.COOKIES.get('sigd', '')
    # La cookie del dominio se genera en base64url; no reenviar cookies de Django.
    if not value or any(c not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_' for c in value):
        return ''
    return 'sigd=' + value


def respuesta(resultado):
    r = HttpResponse(resultado.cuerpo, status=resultado.estado,
                     content_type=resultado.cabeceras.get('Content-Type', 'application/json'))
    for key in ('Content-Disposition', 'Retry-After'):
        if key in resultado.cabeceras:
            r[key] = resultado.cabeceras[key]
    raw = resultado.cabeceras.get('Set-Cookie', '')
    if raw.startswith('sigd='):
        r['Set-Cookie'] = raw
    r['Cache-Control'] = 'no-store'
    return r


def perfil(datos):
    p = datos['profile']
    return {'id': p['id'], 'nombre': p['n'], 'correo': p['m'], 'numero_empleado': p['k'],
            'roles': [ROLES.get(r, r) for r in p['roles']], 'modulos': p['mods'],
            'must_change': bool(p.get('mustChange'))}


@ensure_csrf_cookie
@csrf_protect
@require_http_methods(['GET', 'POST', 'DELETE'])
def sesion(request):
    repo = RepositorioDominio()
    get_token(request)
    if request.method == 'GET':
        result = repo.solicitar('/api/bootstrap', cookie=cookie_sesion(request))
        if result.estado == 401:
            return HttpResponse(status=204, headers={'Cache-Control': 'no-store'})
    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            identifier, password = data['identificador'], data['password']
            if not isinstance(identifier, str) or not isinstance(password, str) or not identifier.strip() or len(identifier) > 254 or len(password) > 1024:
                raise ValueError()
        except (ValueError, KeyError, TypeError):
            return JsonResponse({'mensaje': 'Indica usuario y contraseña válidos.'}, status=400)
        result = repo.solicitar('/api/login', 'POST', json.dumps({'identifier': identifier, 'password': password}).encode(),
                                cabeceras={'Content-Type': 'application/json'})
        if result.estado == 200:
            rotate_token(request)
    else:
        result = repo.solicitar('/api/logout', 'POST', b'{}', cookie_sesion(request), {'Content-Type': 'application/json'})
        if result.estado == 200:
            r = HttpResponse(status=204, headers={'Cache-Control': 'no-store'})
            r.delete_cookie('sigd', samesite='Strict')
            return r
        return respuesta(result)
    if result.estado == 200:
        r = JsonResponse(perfil(result.json()))
        raw = result.cabeceras.get('Set-Cookie', '')
        if raw.startswith('sigd='):
            r['Set-Cookie'] = raw
        r['Cache-Control'] = 'no-store'
        return r
    error = result.json().get('error', 'No fue posible iniciar sesión.')
    return JsonResponse({'mensaje': error, 'codigo': 'credenciales' if result.estado == 401 else 'dominio'}, status=result.estado)
