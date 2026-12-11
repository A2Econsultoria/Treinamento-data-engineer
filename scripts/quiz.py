"""Quiz de terminal, sem instalar pacotes; as respostas ficam no próprio material."""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from catalogo import caminhos_quiz

ROOT = Path(__file__).resolve().parents[1]


def carregar(caminho: Path) -> dict:
    data = json.loads(caminho.read_text(encoding="utf-8"))
    ids = set()
    for q in data["questoes"]:
        if q["id"] in ids:
            raise ValueError(f"ID repetido: {q['id']}")
        ids.add(q["id"])
        if len(q["alternativas"]) != 4 or type(q["correta"]) is not int or not 0 <= q["correta"] < 4:
            raise ValueError(f"Alternativas/gabarito inválidos em {q['id']}")
        for campo in ["enunciado", "explicacao", "referencia"]:
            if not q.get(campo, "").strip():
                raise ValueError(f"Campo {campo} vazio em {q['id']}")
    if not data["questoes"]:
        raise ValueError("O quiz precisa ter questões.")
    return data


def corrigir(questoes: list[dict], respostas: dict[str, int]) -> dict:
    itens = [dict(id=q["id"], correta=respostas.get(q["id"]) == q["correta"],
                  referencia=q["referencia"]) for q in questoes]
    acertos = sum(x["correta"] for x in itens)
    return dict(acertos=acertos, total=len(itens), percentual=round(100 * acertos / len(itens), 1) if itens else 0, itens=itens)


def markdown(data: dict) -> str:
    linhas = [f"# Quiz — {data['titulo']}", "", "Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.", ""]
    for n, q in enumerate(data["questoes"], 1):
        linhas.extend([f"## {n}. {q['enunciado']}", ""])
        linhas.extend(f"- **{'ABCD'[i]}.** {a}" for i, a in enumerate(q["alternativas"]))
        linhas.extend(["", "<details>", "<summary>Ver resposta e explicação</summary>", "",
                       f"**Resposta: {'ABCD'[q['correta']]}**", "", q["explicacao"], "",
                       f"[Revisar o conteúdo]({q['referencia']})", "", "</details>", ""])
    return "\n".join(linhas)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modulo", nargs="?", help="Número do módulo, por exemplo 00 ou 03")
    parser.add_argument("--listar", action="store_true")
    parser.add_argument("--nivel", type=int, choices=[1, 2, 3], help="Filtrar módulos por nível")
    parser.add_argument("--embaralhar", action="store_true")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--gerar-markdown", action="store_true")
    parser.add_argument("--salvar", type=Path, help="Arquivo local opcional com o resultado")
    args = parser.parse_args(argv)
    caminhos = caminhos_quiz(ROOT, args.nivel)
    if args.gerar_markdown:
        for caminho in caminhos:
            caminho.with_name("quiz.md").write_text(markdown(carregar(caminho)), encoding="utf-8")
        print(f"Gerados {len(caminhos)} quizzes em Markdown.")
        return 0
    if args.listar or args.modulo is None:
        for caminho in caminhos:
            data = carregar(caminho)
            print(f"{data['modulo']}: {data['titulo']} ({len(data['questoes'])} questões)")
        return 0
    candidatos = [p for p in caminhos if carregar(p)["modulo"] == args.modulo.zfill(2)]
    if len(candidatos) != 1:
        parser.error("Módulo não encontrado. Use --listar.")
    data = carregar(candidatos[0])
    questoes = list(data["questoes"])
    if args.embaralhar:
        random.Random(args.seed).shuffle(questoes)
    respostas = {}
    print(f"\n{data['titulo']}\nDigite A, B, C ou D; Q encerra sem salvar.\n")
    try:
        for n, q in enumerate(questoes, 1):
            print(f"{n}/{len(questoes)} — {q['enunciado']}")
            for i, alternativa in enumerate(q["alternativas"]):
                print(f"  {'ABCD'[i]}. {alternativa}")
            resposta = input("Resposta: ").strip().upper()
            while resposta not in {"A", "B", "C", "D", "Q"}:
                resposta = input("Use A, B, C, D ou Q: ").strip().upper()
            if resposta == "Q":
                print("Quiz interrompido; resultado não salvo.")
                return 0
            respostas[q["id"]] = "ABCD".index(resposta)
            print("Correto!" if respostas[q["id"]] == q["correta"] else f"Resposta esperada: {'ABCD'[q['correta']]}")
            print(q["explicacao"], "\nRevisão:", q["referencia"], "\n")
    except (EOFError, KeyboardInterrupt):
        print("\nQuiz interrompido; resultado não salvo.")
        return 0
    resultado = dict(modulo=data["modulo"], **corrigir(questoes, respostas))
    print(f"Resultado: {resultado['acertos']}/{resultado['total']} ({resultado['percentual']}%).")
    print("Sugestão: revise os erros e repita até alcançar 80%. Esta atividade é uma autoavaliação.")
    if args.salvar:
        args.salvar.write_text(json.dumps(resultado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"Resultado salvo em {args.salvar.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
