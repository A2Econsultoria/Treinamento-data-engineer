"""Verificações locais do material; não executa notebooks nem acessa o Databricks."""
from __future__ import annotations

import ast
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote

from quiz import ROOT, carregar, markdown
from catalogo import modulos


def verificar(root: Path = ROOT) -> tuple[list[str], dict]:
    erros = []
    metricas = dict(modulos=0, aulas=0, questoes=0, python=0, markdown=0, arquivos=0)
    arquivos = [p for p in root.rglob("*") if p.is_file() and not any(x in {".git", "__pycache__", ".pytest_cache"} for x in p.relative_to(root).parts)]
    metricas["arquivos"] = len(arquivos)
    for caminho in arquivos:
        rel = caminho.relative_to(root)
        if caminho.suffix == ".py":
            metricas["python"] += 1
            try:
                ast.parse(caminho.read_text(encoding="utf-8"), filename=str(rel))
            except SyntaxError as exc:
                erros.append(f"Python inválido {rel}:{exc.lineno}: {exc.msg}")
            for alvo in re.findall(r"(?m)^# MAGIC %run\s+(.+)$", caminho.read_text(encoding="utf-8")):
                alvo = alvo.strip().strip('"')
                if not (caminho.parent / (alvo + ".py")).is_file() and not (caminho.parent / alvo).is_file():
                    erros.append(f"%run não encontrado em {rel}: {alvo}")
        elif caminho.suffix == ".md":
            metricas["markdown"] += 1
            texto = caminho.read_text(encoding="utf-8")
            if "aulas" in rel.parts:
                metricas["aulas"] += 1
            if sum(1 for linha in texto.splitlines() if linha.lstrip().startswith("```")) % 2:
                erros.append(f"Cerca de código sem fechamento em {rel}")
            for alvo in re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", texto):
                alvo = alvo.split("#", 1)[0].strip().strip("<>")
                if not alvo or re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", alvo):
                    continue
                if not (caminho.parent / unquote(alvo)).exists():
                    erros.append(f"Link local não encontrado em {rel}: {alvo}")
            if re.search(r"<img\b|!\[[^\]]*\]\(", texto, re.I):
                erros.append(f"Imagem raster/externa a revisar em {rel}; esta edição usa diagramas próprios.")
        if caminho.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp"}:
            erros.append(f"Imagem não prevista nesta edição: {rel}")

    ids = set()
    registros = modulos(root)
    for registro in registros:
        pasta = root / registro["pasta"]
        metricas["modulos"] += 1
        for nome in ["README.md", "quiz.json", "quiz.md"]:
            if not (pasta / nome).is_file():
                erros.append(f"Arquivo obrigatório ausente: {pasta.relative_to(root) / nome}")
        try:
            data = carregar(pasta / "quiz.json")
            if data["modulo"] != pasta.name[:2]:
                erros.append(f"Número de módulo divergente em {pasta.name}")
            if data["modulo"] != registro["id"]:
                erros.append(f"ID divergente no catálogo: {pasta.name}")
            for q in data["questoes"]:
                metricas["questoes"] += 1
                if q["id"] in ids:
                    erros.append(f"ID de questão repetido globalmente: {q['id']}")
                ids.add(q["id"])
                if not (pasta / q["referencia"]).is_file():
                    erros.append(f"Referência ausente em {q['id']}: {q['referencia']}")
            if (pasta / "quiz.md").read_text(encoding="utf-8") != markdown(data):
                erros.append(f"Quiz Markdown desatualizado: {pasta.name}. Execute --gerar-markdown.")
        except (OSError, ValueError, KeyError, TypeError) as exc:
            erros.append(f"Quiz inválido em {pasta.name}: {exc}")
    descobertos = {str(p.parent.relative_to(root)) for p in root.rglob("quiz.json") if ".git" not in p.parts}
    if descobertos != {m["pasta"] for m in registros}:
        erros.append("Há módulo ausente ou não registrado em curso.json.")
    try:
        base = root / "dados" / "lotes"
        manifesto = json.loads((base / "manifesto.json").read_text())
        for nome, info in manifesto["arquivos"].items():
            conteudo = (base / nome).read_bytes()
            if len(conteudo) != info["bytes"] or hashlib.sha256(conteudo).hexdigest() != info["sha256"]:
                erros.append(f"Arquivo de dados difere do manifesto: {nome}")
    except (OSError, ValueError, KeyError) as exc:
        erros.append(f"Manifesto de dados inválido: {exc}")
    return erros, metricas


def main() -> int:
    erros, metricas = verificar()
    print(json.dumps(metricas, ensure_ascii=False, indent=2))
    if erros:
        print("\nFalhas:")
        for erro in erros:
            print(f"- {erro}")
        return 1
    print("\nMaterial local consistente. Execução Databricks/Spark não foi verificada por este comando.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
