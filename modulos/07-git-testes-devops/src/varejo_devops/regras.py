"""Regras escalares: sem Spark, I/O ou estado externo."""
from decimal import Decimal, InvalidOperation


def classificar_total(total):
    """Classifica total finito não negativo; nulos e valores inválidos são INVALIDO."""
    if total is None or isinstance(total, bool):
        return "INVALIDO"
    try:
        valor = Decimal(str(total))
    except (InvalidOperation, ValueError, TypeError):
        return "INVALIDO"
    if not valor.is_finite() or valor < 0:
        return "INVALIDO"
    if valor < 100:
        return "BAIXO"
    if valor < 500:
        return "MEDIO"
    return "ALTO"


def normalizar_canal(canal):
    """Normaliza um canal conhecido; desconhecidos e nulos viram OUTRO."""
    normalizado = str(canal).strip().upper() if canal is not None else ""
    return normalizado if normalizado in {"APP", "SITE", "LOJA"} else "OUTRO"
