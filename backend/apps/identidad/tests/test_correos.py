"""Correos del SIGD (propuesta D, 2026-12-07): escudo de la Universidad del Istmo como imagen interna (cid),
sin la dirección del enlace a la vista y con «tu correo» en lugar de «correo institucional»."""
from django.core import mail
from django.test import SimpleTestCase, override_settings

from ..correo import CID_ESCUDO, enviar_correo, redactar_codigo, redactar_invitacion
from ..dominio_acceso import Proposito

URL = "https://sigd.example/acceso/activar"


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class CorreosTest(SimpleTestCase):
    def enviar(self, asunto, cuerpo, html):
        enviar_correo(asunto, cuerpo, html, "elena@unistmo.example")
        [m] = mail.outbox
        return m, m.message()

    def test_el_escudo_viaja_dentro_del_correo_junto_al_html(self):
        m, msg = self.enviar(*redactar_invitacion("Elena", URL))
        self.assertEqual(m.to, ["elena@unistmo.example"])
        html = msg.get_body(("html",))
        relacionado = next(p for p in msg.walk() if p.get_content_type() == "multipart/related")
        [imagen] = [p for p in relacionado.iter_parts() if p.get_content_maintype() == "image"]
        self.assertEqual(imagen["Content-ID"], f"<{CID_ESCUDO}>")
        self.assertEqual(imagen.get_content_disposition(), "inline")
        self.assertGreater(len(imagen.get_content()), 500)
        self.assertIn(f'src="cid:{CID_ESCUDO}"', html.get_content())
        self.assertIn("Universidad del Istmo", html.get_content())
        # El texto simple sigue sin imágenes.
        self.assertIsNotNone(msg.get_body(("plain",)))

    def test_invitacion_sin_la_direccion_a_la_vista_y_con_tu_correo(self):
        asunto, cuerpo, html = redactar_invitacion("Elena", URL)
        self.assertIn(f'href="{URL}"', html, "el botón lleva el enlace")
        self.assertEqual(html.count(URL), 1, "la dirección no se muestra como texto")
        self.assertIn(URL, cuerpo, "el texto simple sí la trae: es la única forma de llegar sin HTML")
        for texto in (html, cuerpo):
            self.assertNotIn("institucional", texto)
        self.assertIn("Escribe tu correo", html)

    def test_codigo_en_seis_casillas_con_su_vigencia(self):
        _, cuerpo, html = redactar_codigo(Proposito.ACTIVACION, "819717", "Gamaliel")
        for d in "819717":
            self.assertIn(f">{d}</td>", html)
        self.assertIn("Vence en 5 minutos", html)
        self.assertIn("819717", cuerpo)
        self.assertIn("Gamaliel", html)
