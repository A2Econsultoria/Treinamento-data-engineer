"""Gera dados fictícios e determinísticos; nenhuma conexão ou dependência externa."""
from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def escrever_json(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")


def escrever_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def gerar(destino: Path) -> dict:
    base = datetime(2026, 1, 1, tzinfo=timezone.utc)
    iso = lambda d: d.isoformat().replace("+00:00", "Z")
    clientes = [dict(cliente_id=i, nome=f"Pessoa Exemplo {i:02d}",
                     email=f"pessoa{i:02d}@example.invalid", cidade=["Recife", "Curitiba", "Manaus"][i % 3],
                     uf=["PE", "PR", "AM"][i % 3], operacao="NEW", timestamp=iso(base))
                for i in range(1, 11)]
    mudancas = [dict(clientes[1], cidade="Salvador", uf="BA", operacao="UPDATE", timestamp=iso(base + timedelta(days=14))),
                dict(clientes[4], nome="Pessoa Exemplo 05 Atualizada", operacao="UPDATE", timestamp=iso(base + timedelta(days=14, hours=1))),
                dict(cliente_id=8, nome=None, email=None, cidade=None, uf=None, operacao="DELETE", timestamp=iso(base + timedelta(days=14, hours=2))),
                dict(cliente_id=11, nome="Pessoa Exemplo 11", email="pessoa11@example.invalid", cidade="Belém", uf="PA", operacao="NEW", timestamp=iso(base + timedelta(days=15)))]
    pedidos = [dict(pedido_id=i, cliente_id=(i - 1) % 10 + 1,
                    data_pedido=iso(base + timedelta(days=(i - 1) // 10, hours=i % 12)),
                    total=round(25 + (i * 13 % 350) + (i % 4) * .25, 2),
                    canal="APP" if i % 2 else "SITE") for i in range(1, 101)]
    novos = [dict(pedido_id=i, cliente_id=(i - 101) % 11 + 1,
                  data_pedido=iso(base + timedelta(days=10 + (i - 101) // 10, hours=i % 12)),
                  total=round(40 + (i * 7 % 250), 2), canal="APP" if i % 2 else "SITE") for i in range(101, 121)]
    status = []
    for pedido in pedidos:
        data = datetime.fromisoformat(pedido["data_pedido"].replace("Z", "+00:00"))
        status.append(dict(pedido_id=pedido["pedido_id"], status="CRIADO", data_status=iso(data)))
        if pedido["pedido_id"] <= 80:
            status.append(dict(pedido_id=pedido["pedido_id"], status="ENTREGUE", data_status=iso(data + timedelta(days=2))))
        elif pedido["pedido_id"] <= 90:
            status.append(dict(pedido_id=pedido["pedido_id"], status="CANCELADO", data_status=iso(data + timedelta(hours=3))))
    status_novo = []
    for pedido in novos:
        data = datetime.fromisoformat(pedido["data_pedido"].replace("Z", "+00:00"))
        status_novo.append(dict(pedido_id=pedido["pedido_id"], status="CRIADO", data_status=iso(data)))
        if pedido["pedido_id"] <= 115:
            status_novo.append(dict(pedido_id=pedido["pedido_id"], status="ENTREGUE", data_status=iso(data + timedelta(days=1))))
        elif pedido["pedido_id"] <= 117:
            status_novo.append(dict(pedido_id=pedido["pedido_id"], status="CANCELADO", data_status=iso(data + timedelta(hours=1))))
    for grupo, lote0, lote1 in [("pedidos", pedidos, novos), ("clientes", clientes, mudancas), ("status", status, status_novo)]:
        escrever_json(destino / grupo / "00.json", lote0)
        escrever_json(destino / grupo / "01.json", lote1)
    escrever_csv(destino / "csv" / "00.csv", pedidos[:10])
    csv_sujo = [dict(novos[0], total="$100,00"), dict(novos[1], pedido_id="ERRO"), novos[2]]
    escrever_csv(destino / "csv" / "01.csv", csv_sujo)
    eventos = []
    for i in range(1, 11):
        value = dict(user_id=f"u{i:02d}", event_type="purchase" if i % 2 else "view",
                     event_timestamp=iso(base + timedelta(minutes=i)),
                     items=[dict(item_id=f"sku-{i:03d}", quantity=i % 3 + 1, price=10.5 + i)])
        eventos.append(dict(key=base64.b64encode(f"u{i:02d}".encode()).decode(),
                            value=base64.b64encode(json.dumps(value).encode()).decode(), timestamp=iso(base + timedelta(minutes=i))))
    escrever_json(destino / "eventos" / "00.json", eventos)
    funcionarios = [dict(EmployeeID=i, FirstName=f"Funcionario {i}", Country="BR" if i % 2 else "PT",
                         Department="Dados" if i % 2 else "Vendas", Salary=5000 + 500 * i,
                         HireDate=f"2025-01-{i:02d}", Operation="INSERT", ProcessDate="2026-01-01") for i in range(1, 7)]
    escrever_csv(destino / "funcionarios" / "00.csv", funcionarios)
    escrever_csv(destino / "funcionarios" / "01.csv", [dict(funcionarios[0], Salary=9000, Operation="UPDATE", ProcessDate="2026-01-15"),
                                                       dict(funcionarios[1], Operation="DELETE", ProcessDate="2026-01-15"),
                                                       dict(funcionarios[0], EmployeeID=7, FirstName="Funcionario 7", Operation="INSERT", ProcessDate="2026-01-15")])
    xml = destino / "xml" / "livros.xml"
    xml.parent.mkdir(parents=True, exist_ok=True)
    xml.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<livros>\n'
                   '  <livro id="1"><autor>Autora Exemplo</autor><titulo>Dados na prática</titulo></livro>\n'
                   '  <livro id="2"><autor>Autor Exemplo</autor><titulo>Aprendendo SQL</titulo></livro>\n'
                   '</livros>\n', encoding="utf-8")
    arquivos = {str(p.relative_to(destino)): {"bytes": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
                for p in sorted(destino.rglob("*")) if p.is_file() and p.name != "manifesto.json"}
    manifesto = dict(descricao="Dados inteiramente fictícios. Datas UTC. Valores monetários em BRL.",
                     contagens={"pedidos_00": 100, "pedidos_01": 20, "clientes_00": 10, "clientes_01_eventos": 4,
                                "clientes_atuais_apos_01": 10, "status_00": 190, "status_01": 37, "eventos_00": 10,
                                "csv_00": 10, "csv_01": 3}, arquivos=arquivos)
    (destino / "manifesto.json").write_text(json.dumps(manifesto, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return manifesto


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--destino", type=Path, default=ROOT / "dados" / "lotes")
    args = parser.parse_args()
    manifesto = gerar(args.destino)
    print(f"Gerados {len(manifesto['arquivos'])} arquivos em {args.destino.resolve()}")
