"""Adaptador HTTP al repositorio canónico. Nunca copia usuarios ni documentos al ORM."""
import json
import re
from dataclasses import dataclass
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit, urlencode
from urllib.request import Request, build_opener, HTTPRedirectHandler

from django.conf import settings


@dataclass
class Resultado:
    estado: int
    cuerpo: bytes
    cabeceras: dict

    def json(self):
        return json.loads(self.cuerpo)


class SinRedireccion(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class RepositorioDominio:
    """Destino fijo de configuración; el cliente no puede elegir host ni URL arbitraria."""

    def solicitar(self, ruta, metodo='GET', cuerpo=None, cookie='', cabeceras=None, query=None):
        base = settings.SIGD_DOMAIN_URL.rstrip('/')
        destino = urlsplit(base)
        if destino.scheme not in ('http', 'https') or not destino.hostname or destino.path or destino.username:
            raise ValueError('SIGD_DOMAIN_URL debe ser un origen HTTP sin credenciales ni ruta.')
        if not re.fullmatch(r'/[a-zA-Z0-9_./-]*', ruta) or '..' in ruta or '//' in ruta:
            raise ValueError('Ruta de dominio inválida.')
        headers = {'X-SIGD-Request': '1'}
        if cookie:
            headers['Cookie'] = cookie
        for k, v in (cabeceras or {}).items():
            if k.lower() in ('content-type', 'idempotency-key', 'x-filename'):
                headers[k] = v
        suffix = '?' + urlencode(query, doseq=True) if query else ''
        req = Request(base + ruta + suffix, data=cuerpo, headers=headers, method=metodo)
        try:
            with build_opener(SinRedireccion).open(req, timeout=settings.SIGD_DOMAIN_TIMEOUT) as r:
                return Resultado(r.status, r.read(), dict(r.headers))
        except HTTPError as e:
            return Resultado(e.code, e.read(), dict(e.headers))
        except (URLError, TimeoutError, OSError):
            return Resultado(503, b'{"error":"El servicio de dominio no esta disponible."}', {})
