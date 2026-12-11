"""Cliente GET para endpoint HTTPS de teste, com paginação por cursor.

O contrato HTTP é {itens: [...], proximo_cursor: string|null}. Tokens vêm de
ambiente/secret; redirects são recusados para não encaminhar autorização a outro host.
"""
import json
import time
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError


class SemRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def buscar_pagina(url, token, cursor=None, tentativas=3):
    partes = urlsplit(url)
    if partes.scheme != "https" or not partes.hostname or partes.username or partes.password or partes.fragment:
        raise ValueError("Use endpoint HTTPS sem credenciais/fragmento na URL")
    if not token or tentativas < 1:
        raise ValueError("Token e limite de tentativas são obrigatórios")
    params = [(k, v) for k, v in parse_qsl(partes.query) if k != "cursor"]
    if cursor is not None:
        params.append(("cursor", cursor))
    destino = urlunsplit((partes.scheme, partes.netloc, partes.path, urlencode(params), ""))
    req = Request(destino, headers={"Authorization": "Bearer " + token, "Accept": "application/json"})
    opener = build_opener(SemRedirect())
    for n in range(tentativas):
        try:
            with opener.open(req, timeout=15) as resposta:
                corpo = resposta.read(2_000_001)
                if len(corpo) > 2_000_000:
                    raise ValueError("Página excedeu limite de2MB; ajuste o contrato de paginação")
                pagina = json.loads(corpo)
                if not isinstance(pagina, dict) or not isinstance(pagina.get("itens"), list):
                    raise ValueError("Resposta fora do contrato")
                return pagina
        except HTTPError as exc:
            codigo = exc.code
            retry_after = exc.headers.get("Retry-After", "")
            exc.close()
            if codigo not in {429, 503} or n == tentativas - 1:
                # Não incluir URL, headers ou payload no erro público.
                raise RuntimeError(f"HTTP {codigo}; extração interrompida") from None
            espera = min(float(retry_after), 30) if retry_after.isdigit() else min(2 ** n, 30)
            time.sleep(espera)
    raise RuntimeError("Extração não concluída")
