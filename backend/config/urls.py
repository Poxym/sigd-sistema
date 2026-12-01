"""Django es la entrada HTTP; el repositorio canónico mantiene identidad y dominio compartidos."""
from django.contrib import admin
from django.urls import path, re_path
from apps.identidad.api.views import sesion
from apps.estructura.api.views import periodos, vigente
from apps.plan_trabajo.api.views import dominio, recurso_plan, salud

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('api/identidad/sesion/', sesion, name='sesion'),
    path('api/salud/', salud, name='salud'),
    path('api/estructura/periodos/', periodos, name='periodos'),
    path('api/estructura/periodos/vigente/', vigente, name='periodo-vigente'),
    path('integraciones/plan/', recurso_plan),
    path('integraciones/plan/<str:recurso>', recurso_plan),
    re_path(r'^api/plan-trabajo/(?P<ruta>[^?]+?)/?$', dominio),
    re_path(r'^api/(?P<ruta>[^?]+?)/?$', dominio),
]
