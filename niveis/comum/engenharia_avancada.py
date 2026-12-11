"""Regras de contrato, conciliação e operação, sem dependência de Spark ou nuvem."""
from __future__ import annotations

from datetime import datetime
from decimal import Decimal, InvalidOperation
from hashlib import sha256
import json


def dinheiro(valor):
    if valor is None or isinstance(valor, bool):
        raise ValueError("Valor monetário ausente ou inválido")
    try:
        numero = Decimal(str(valor))
    except InvalidOperation as exc:
        raise ValueError("Valor monetário não numérico") from exc
    if not numero.is_finite() or numero < 0:
        raise ValueError("Valor monetário negativo ou não finito")
    try:
        arredondado = numero.quantize(Decimal("0.01"))
    except InvalidOperation as exc:
        raise ValueError("Precisão monetária fora do contrato") from exc
    if numero != arredondado:
        raise ValueError("Contrato aceita no máximo duas casas decimais")
    return numero


def instante(texto):
    data = datetime.fromisoformat(texto.replace("Z", "+00:00"))
    if data.tzinfo is None:
        raise ValueError("Instante deve informar timezone")
    return data


def validar_pedido(pedido):
    motivos = []
    for campo in ("pedido_id", "cliente_id"):
        if type(pedido.get(campo)) is not int or pedido[campo] <= 0:
            motivos.append(campo + "_invalido")
    try:
        dinheiro(pedido.get("total"))
    except ValueError:
        motivos.append("total_invalido")
    try:
        instante(pedido.get("data_pedido", ""))
    except (ValueError, AttributeError, TypeError):
        motivos.append("data_invalida")
    if pedido.get("canal") not in {"APP", "SITE"}:
        motivos.append("canal_invalido")
    return motivos


def conciliar(pedidos):
    ids = set()
    receita = Decimal("0")
    for p in pedidos:
        motivos = validar_pedido(p)
        if motivos:
            raise ValueError(f"Pedido {p.get('pedido_id')}: {', '.join(motivos)}")
        if p["pedido_id"] in ids:
            raise ValueError("Chave duplicada: " + str(p["pedido_id"]))
        ids.add(p["pedido_id"])
        receita += dinheiro(p["total"])
    return {"pedidos": len(ids), "receita": str(receita.quantize(Decimal("0.01")))}


def aplicar_eventos(estado, eventos):
    """Retorna cópia do estado com tombstones e sequência. Repetir preserva o estado.

    O contrato admite uma única mudança por chave/instante. Conflitos falham;
    registros mais antigos não desfazem uma alteração ou exclusão já aplicada.
    """
    resultado = {k: dict(v) for k, v in estado.items()}
    for evento in eventos:
        if type(evento.get("cliente_id")) is not int or evento["cliente_id"] <= 0:
            raise ValueError("Chave de evento inválida")
        if evento.get("operacao") not in {"NEW", "UPDATE", "DELETE"}:
            raise ValueError("Operação desconhecida")
        sequencia = instante(evento["timestamp"])
        chave = evento["cliente_id"]
        anterior = resultado.get(chave)
        if anterior:
            seq_anterior = instante(anterior["timestamp"])
            if sequencia < seq_anterior:
                continue
            if sequencia == seq_anterior:
                if evento != anterior:
                    raise ValueError("Empate conflitante de sequência")
                continue
        resultado[chave] = dict(evento)
    return resultado


def ativos(estado):
    return {k: dict(v) for k, v in estado.items() if v["operacao"] != "DELETE"}


def paginar(buscar, cursor=None, max_paginas=100):
    """buscar(cursor) retorna {itens: list, proximo_cursor: str|None}.

    A atualização de checkpoint de ingestão é responsabilidade do chamador,
    depois de persistir a página. Este helper não promete exactly-once HTTP.
    """
    if type(max_paginas) is not int or max_paginas < 1:
        raise ValueError("Limite de páginas inválido")
    if cursor is not None and not isinstance(cursor, str):
        raise ValueError("Cursor inicial inválido")
    vistos = set()
    for _ in range(max_paginas):
        if cursor in vistos:
            raise ValueError("Cursor repetido: paginação não progride")
        vistos.add(cursor)
        pagina = buscar(cursor)
        if not isinstance(pagina.get("itens"), list):
            raise ValueError("Resposta sem lista de itens")
        proximo = pagina.get("proximo_cursor")
        if proximo is not None and (not isinstance(proximo, str) or not proximo):
            raise ValueError("Cursor de resposta inválido")
        yield pagina["itens"], proximo
        if proximo is None:
            return
        cursor = proximo
    raise ValueError("Limite de páginas atingido antes do fim")


def avaliar_slo(total, bons, alvo=0.99):
    if type(total) is not int or type(bons) is not int or total <= 0 or not 0 <= bons <= total:
        raise ValueError("Informe observações válidas; janela vazia não comprova SLO")
    if not 0 < alvo < 1:
        raise ValueError("Alvo deve estar entre zero e um, exclusivamente")
    taxa = bons / total
    permitido = total * (1 - alvo)
    ruins = total - bons
    return {"total": total, "bons": bons, "taxa": taxa, "atende": taxa >= alvo,
            "ruins": ruins, "orcamento_restante": permitido - ruins,
            "burn_rate": (ruins / total) / (1 - alvo)}


def plano_backfill(inicio, fim, ambiente, versao_fonte):
    a, b = instante(inicio), instante(fim)
    if a >= b:
        raise ValueError("Janela deve ter início anterior ao fim; fim é exclusivo")
    if ambiente not in {"dev", "stage", "prod"}:
        raise ValueError("Ambiente desconhecido")
    if type(versao_fonte) is not int or versao_fonte < 0:
        raise ValueError("Capture a versão Delta da fonte")
    dados = {"inicio": a.isoformat(), "fim_exclusivo": b.isoformat(),
             "ambiente": ambiente, "versao_fonte": versao_fonte}
    dados["id"] = sha256(json.dumps(dados, sort_keys=True).encode()).hexdigest()[:16]
    return dados


def custo_por_mil(custo, registros):
    valor = dinheiro(custo)
    if type(registros) is not int or registros <= 0:
        raise ValueError("Registros deve ser inteiro positivo")
    return valor * Decimal(1000) / Decimal(registros)


def autorizar(grupos, acao, camada):
    """Modelo didático de decisão, não um substituto da avaliação UC real."""
    politicas = {("ler", "ouro"): {"analistas", "engenheiros"},
                 ("ler", "bronze"): {"engenheiros"},
                 ("gravar", "bronze"): {"engenheiros"},
                 ("gravar", "ouro"): {"engenheiros"}}
    return bool(set(grupos) & politicas.get((acao, camada), set()))
