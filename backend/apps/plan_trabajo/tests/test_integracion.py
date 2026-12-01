"""Recorrido real Django -> HTTP Node -> SQLite; no dobles de autenticación."""
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import time
from urllib.request import urlopen
from unittest import SkipTest
from django.test import SimpleTestCase, Client, override_settings
from apps.core.dominio import RepositorioDominio


class IntegracionPlanTest(SimpleTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        if not shutil.which('node'):
            raise SkipTest('Requiere Node >=24 para el dominio real.')
        cls.tmp=tempfile.TemporaryDirectory()
        with socket.socket() as s:
            s.bind(('127.0.0.1',0))
            port=s.getsockname()[1]
        cls.origin=f'http://127.0.0.1:{port}'
        env={**os.environ,'DB_PROVIDER':os.environ.get('SIGD_TEST_DB_PROVIDER','sqlite'),'SIGD_DEMO':'1','PORT':str(port),'HOST':'127.0.0.1','DATA_DIR':cls.tmp.name}
        project=Path(__file__).resolve().parents[4]
        cls.process=subprocess.Popen(['node','--import','./test/fixed-clock.mjs','src/server.mjs'],cwd=project,env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        cls.override=override_settings(SIGD_DOMAIN_URL=cls.origin)
        cls.override.enable()
        for _ in range(100):
            try:
                with urlopen(cls.origin+'/api/health',timeout=1) as r:
                    if r.status==200:
                        return
            except OSError:
                time.sleep(.1)
        cls.process.terminate()
        cls.override.disable()
        cls.tmp.cleanup()
        raise RuntimeError('No inició el dominio de pruebas.')

    @classmethod
    def tearDownClass(cls):
        cls.process.terminate()
        cls.process.wait(timeout=10)
        cls.override.disable()
        cls.tmp.cleanup()
        super().tearDownClass()

    def cliente(self, cuenta='209'):
        c=Client(enforce_csrf_checks=True)
        self.assertEqual(c.get('/api/identidad/sesion/').status_code,204)
        r=self.post(c,'/api/identidad/sesion/',{'identificador':cuenta,'password':'Unistmo#2026'})
        self.assertEqual(r.status_code,200,r.content)
        self.assertTrue('sigd' in c.cookies or 'Set-Cookie' in r.headers)
        # La cabecera cruda Set-Cookie del dominio se analiza explícitamente en el cliente de pruebas.
        if r.headers.get('Set-Cookie'):
            c.cookies.load(r.headers['Set-Cookie'])
        return c,r.json()

    def post(self,c,url,data,method='POST',key=None):
        headers={'HTTP_X_CSRFTOKEN':c.cookies['csrftoken'].value}
        if key:
            headers['HTTP_IDEMPOTENCY_KEY']=key
        return c.generic(method,url,json.dumps(data),content_type='application/json',**headers)

    def test_login_exige_csrf_aun_sin_sesion(self):
        c=Client(enforce_csrf_checks=True)
        self.assertEqual(c.post('/api/identidad/sesion/',data=json.dumps({'identificador':'209','password':'Unistmo#2026'}),content_type='application/json').status_code,403)

    def test_login_por_correo_cookie_y_roles_canonicos(self):
        c,p=self.cliente('luis.lopez@unistmo.example')
        self.assertEqual(p['id'],'u118')
        self.assertEqual(p['roles'],['DOCENTE','JEFE_CARRERA'])
        self.assertEqual(p['modulos'],['plan','informe','reportes'])
        self.assertEqual(c.get('/api/identidad/sesion/').json()['id'],p['id'])
        self.assertIn('HttpOnly',c.cookies['sigd'].OutputString())

    def test_mismo_error_para_usuario_y_password_invalidos(self):
        c=Client(enforce_csrf_checks=True)
        c.get('/api/identidad/sesion/')
        a=self.post(c,'/api/identidad/sesion/',{'identificador':'no-existe','password':'incorrecta'})
        b=self.post(c,'/api/identidad/sesion/',{'identificador':'209','password':'incorrecta'})
        self.assertEqual((a.status_code,a.json()),(b.status_code,b.json()))

    def test_quinto_fallo_bloquea_siguiente_intento(self):
        c=Client(enforce_csrf_checks=True)
        c.get('/api/identidad/sesion/')
        for _ in range(5):
            self.assertEqual(self.post(c,'/api/identidad/sesion/',{'identificador':'bloqueo-prueba','password':'x'}).status_code,401)
        self.assertEqual(self.post(c,'/api/identidad/sesion/',{'identificador':'  BLOQUEO-PRUEBA  ','password':'x'}).status_code,429)

    def test_csrf_rota_despues_del_login(self):
        c=Client(enforce_csrf_checks=True)
        c.get('/api/identidad/sesion/')
        before=c.cookies['csrftoken'].value
        r=self.post(c,'/api/identidad/sesion/',{'identificador':'302','password':'Unistmo#2026'})
        self.assertEqual(r.status_code,200)
        self.assertNotEqual(before,c.cookies['csrftoken'].value)

    def test_no_acepta_origen_ajeno(self):
        c=Client(enforce_csrf_checks=True)
        c.get('/api/identidad/sesion/')
        r=c.post('/api/identidad/sesion/',data='{}',content_type='application/json',HTTP_X_CSRFTOKEN=c.cookies['csrftoken'].value,HTTP_ORIGIN='https://ajeno.example')
        self.assertEqual(r.status_code,403)

    def test_no_autenticado_no_puede_leer_planes(self):
        self.assertEqual(Client().get('/api/bootstrap').status_code,401)

    def test_csrf_obligatorio_en_el_guardado(self):
        c,_=self.cliente()
        self.assertEqual(c.post('/api/documents',data='{"kind":"PLAN"}',content_type='application/json').status_code,403)

    def test_docente_no_administra_catalogos(self):
        c,_=self.cliente()
        self.assertEqual(self.post(c,'/api/catalog/publish',{'periodId':'x','catalog':{}}).status_code,403)

    def test_flujo_plan_revision_e_informe_comparten_identidad(self):
        c,_=self.cliente('301')
        p=self.post(c,'/api/plan-trabajo/documents/',{'kind':'PLAN'}).json()
        self.assertEqual(p['id'][14],'7')
        self.assertEqual(self.post(c,f"/api/documents/{p['id']}/submit",{'revision':p['revision']},key='incompleto-django').status_code,422)
        for a in p['sections'].values():
            a['completion']='done'
            if not a['rows']:
                a['applicability']='not_applicable'
        p=self.post(c,f"/api/documents/{p['id']}/save",{'content':p,'revision':p['revision']}).json()
        stale=self.post(c,f"/api/documents/{p['id']}/save",{'content':p,'revision':p['revision']-1})
        self.assertEqual(stale.status_code,409)
        revision=p['revision']
        first=self.post(c,f"/api/documents/{p['id']}/submit",{'revision':revision},key='enviar-django-real')
        self.assertEqual(first.status_code,200,first.content)
        p=first.json()
        repeated=self.post(c,f"/api/documents/{p['id']}/submit",{'revision':revision},key='enviar-django-real')
        self.assertEqual(repeated.json(),p)
        self.assertEqual(self.post(c,f"/api/documents/{p['id']}/save",{'content':p,'revision':p['revision']}).status_code,409)
        head,_=self.cliente('118')
        for section in p['catalogSnapshot']['sections']:
            if section['active']:
                r=self.post(head,f"/api/documents/{p['id']}/visit",{'version':p['version'],'section':section['id']})
                self.assertEqual(r.status_code,200,r.content)
        approved=self.post(head,f"/api/documents/{p['id']}/review",{'revision':p['revision'],'decision':'approved','comment':''},key='aprobar-django-real')
        self.assertEqual(approved.status_code,200,approved.content)
        report=self.post(c,'/api/documents',{'kind':'REPORT'})
        self.assertEqual(report.status_code,201,report.content)
        self.assertEqual(report.json()['planVersion'],approved.json()['version'])

    def test_docente_ajeno_no_lee_plan(self):
        c,_=self.cliente('303')
        p=self.post(c,'/api/documents',{'kind':'PLAN'}).json()
        other,_=self.cliente('209')
        self.assertEqual(other.get('/api/documents/'+p['id']).status_code,403)

    def test_logout_revoca_cookie_del_dominio(self):
        c,_=self.cliente('302')
        r=self.post(c,'/api/identidad/sesion/',{},method='DELETE')
        self.assertEqual(r.status_code,204)
        self.assertEqual(c.get('/api/identidad/sesion/').status_code,204)

    def test_recurso_plan_usa_rutas_de_integracion(self):
        r=Client().get('/integraciones/plan/')
        self.assertEqual(r.status_code,200)
        self.assertIn(b'/integraciones/plan/puente.js',r.content)
        self.assertIn(b'/integraciones/plan/app.js',r.content)
        self.assertEqual(Client().get('/integraciones/plan/secreto.env').status_code,404)

    def test_transporte_rechaza_destinos_y_rutas_arbitrarios(self):
        with self.assertRaises(ValueError):
            RepositorioDominio().solicitar('//evil.example')
        with self.assertRaises(ValueError):
            RepositorioDominio().solicitar('/../secreto')
        with override_settings(SIGD_DOMAIN_URL='http://user:pass@localhost'):
            with self.assertRaises(ValueError):
                RepositorioDominio().solicitar('/api/health')

    def test_dependencia_caida_falla_cerrado(self):
        with override_settings(SIGD_DOMAIN_URL='http://127.0.0.1:1'):
            self.assertEqual(Client().get('/api/identidad/sesion/').status_code,503)


    def test_periodos_conservan_contrato_angular_y_permisos(self):
        c,_=self.cliente('209')
        data={'clave':'2030-2031 A','inicio':'2030-08-01','fin':'2030-12-01'}
        self.assertEqual(self.post(c,'/api/estructura/periodos/',data).status_code,403)
        admin,_=self.cliente('001')
        created=self.post(admin,'/api/estructura/periodos/',data)
        self.assertEqual(created.status_code,201,created.content)
        self.assertEqual(created.json()['clave'],data['clave'])
        self.assertEqual(created.json()['id'][14],'7')
        data['clave']='2030-2031 B'
        self.assertEqual(self.post(admin,'/api/estructura/periodos/',data).status_code,422)
        self.assertTrue(any(p['id']==created.json()['id'] for p in c.get('/api/estructura/periodos/').json()))

    def test_contrasena_temporal_bloquea_captura_hasta_cambiar(self):
        admin,_=self.cliente('001')
        new={'employee_number':'999','first_name':'Prueba','last_name':'Temporal','email':'temporal999@unistmo.example','password':'Temporal#2026!','role':'teacher','career':'comp'}
        self.assertEqual(self.post(admin,'/api/admin/user',new).status_code,201)
        c=Client(enforce_csrf_checks=True);c.get('/api/identidad/sesion/')
        r=self.post(c,'/api/identidad/sesion/',{'identificador':'999','password':'Temporal#2026!'})
        self.assertEqual(r.status_code,200,r.content)
        self.assertTrue(r.json()['must_change'])
        c.cookies.load(r.headers['Set-Cookie'])
        self.assertEqual(self.post(c,'/api/documents',{'kind':'PLAN'}).status_code,403)
        self.assertEqual(self.post(c,'/api/password',{'current':'Temporal#2026!','next':'NuevaClave#2026!'}).status_code,200)
        self.assertFalse(c.get('/api/identidad/sesion/').json()['must_change'])
        self.assertEqual(self.post(c,'/api/documents',{'kind':'PLAN'}).status_code,201)

    def test_filtro_de_periodo_de_reportes_se_conserva(self):
        c,_=self.cliente('100')
        period=c.get('/api/bootstrap').json()['period']['id']
        r=c.get('/api/statistics',{'period':period})
        self.assertEqual(r.status_code,200,r.content)
        self.assertEqual(c.get('/api/statistics',{'url':'https://ajeno.example'}).status_code,400)
