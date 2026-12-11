"""Catálogo único dos níveis; mantém os caminhos dos módulos originais."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def modulos(root=ROOT, nivel=None):
    data = json.loads((root / "curso.json").read_text(encoding="utf-8"))
    registros = data["modulos"]
    ids = [m["id"] for m in registros]
    pastas = [m["pasta"] for m in registros]
    if len(set(ids)) != len(ids) or len(set(pastas)) != len(pastas):
        raise ValueError("Catálogo contém ID ou pasta repetidos")
    for m in registros:
        destino = (root / m["pasta"]).resolve()
        if not destino.is_relative_to(root.resolve()) or m["nivel"] not in {1, 2, 3}:
            raise ValueError("Caminho ou nível inválido no catálogo")
    return [m for m in registros if nivel is None or m["nivel"] == nivel]


def caminhos_quiz(root=ROOT, nivel=None):
    return [root / m["pasta"] / "quiz.json" for m in modulos(root, nivel)]
