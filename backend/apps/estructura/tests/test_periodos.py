from datetime import date
from django.test import SimpleTestCase
from apps.core.excepciones import ReglaNegocio
from ..models import Periodo
from ..repositorios import RepositorioPeriodosMemoria
from ..servicios import ServicioPeriodos

class ServicioPeriodosTest(SimpleTestCase):
    """Conserva las reglas del futuro repositorio ORM sin exponerlo sobre public."""
    def setUp(self):
        self.repo=RepositorioPeriodosMemoria([Periodo(id='p1',clave='2025-2026 B',inicio=date(2026,2,9),fin=date(2026,6,12))])
        self.servicio=ServicioPeriodos(self.repo)
    def test_rechaza_traslape(self):
        with self.assertRaises(ReglaNegocio):
            self.servicio.crear(clave='X',inicio=date(2026,6,1),fin=date(2026,12,1))
    def test_rechaza_clave_repetida(self):
        with self.assertRaises(ReglaNegocio):
            self.servicio.crear(clave='2025-2026 B',inicio=date(2027,1,1),fin=date(2027,6,1))
    def test_crea_y_encuentra_vigente(self):
        p=self.servicio.crear(clave='2026-2027 A',inicio=date(2026,8,10),fin=date(2026,12,4))
        self.assertEqual(self.servicio.vigente(date(2026,11,23)).clave,p.clave)
