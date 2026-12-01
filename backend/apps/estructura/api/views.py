"""Adaptación del contrato Angular al periodo canónico; sin escritura en el ORM experimental."""
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_http_methods
from apps.core.dominio import RepositorioDominio
from apps.identidad.api.views import cookie_sesion, respuesta

MAPA={'clave':'code','inicio':'start','fin':'end','semanas_efectivas':'effective_weeks','minutos_nominales_semana':'nominal_weekly_minutes','minutos_maximos_semana':'maximum_weekly_minutes','aplicar_maximo':'enforce_maximum','umbral_reprobacion':'rejection_threshold'}

def dto(p):
    return {'id':p['id'],**{k:p[v] for k,v in MAPA.items()},'estado':'ACTIVO' if p['state']=='open' else 'INACTIVO'}

@csrf_protect
@require_http_methods(['GET','POST'])
def periodos(request):
    repo=RepositorioDominio()
    if request.method=='GET':
        r=repo.solicitar('/api/periods',cookie=cookie_sesion(request))
        return JsonResponse([dto(p) for p in r.json()],safe=False) if r.estado==200 else respuesta(r)
    try:
        data=json.loads(request.body)
        if not isinstance(data,dict) or set(data)-set(MAPA):
            raise ValueError()
    except (ValueError,TypeError):
        return JsonResponse({'codigo':'entrada','mensaje':'Datos de periodo inválidos.'},status=400)
    r=repo.solicitar('/api/periods','POST',json.dumps({MAPA[k]:v for k,v in data.items()}).encode(),cookie_sesion(request),{'Content-Type':'application/json'})
    if r.estado==201:
        return JsonResponse(dto(r.json()),status=201)
    return JsonResponse({'codigo':'regla_negocio','mensaje':r.json().get('error','No se pudo crear el periodo.')},status=r.estado)

@require_http_methods(['GET'])
def vigente(request):
    r=RepositorioDominio().solicitar('/api/bootstrap',cookie=cookie_sesion(request))
    return JsonResponse(dto(r.json()['period'])) if r.estado==200 else respuesta(r)
