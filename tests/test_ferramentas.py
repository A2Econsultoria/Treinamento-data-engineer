import base64
import csv
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from gerar_dados import gerar
from quiz import carregar, corrigir, markdown
from catalogo import caminhos_quiz, modulos


class TestDadosDoCurso(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.destino = Path(self.temp.name)
        self.manifesto = gerar(self.destino)

    def rows(self, grupo, lote):
        return [json.loads(linha) for linha in (self.destino / grupo / f"{lote:02d}.json").read_text().splitlines()]

    def test_geracao_reproduzivel(self):
        self.assertEqual(self.manifesto, gerar(self.destino))
        original = json.loads((ROOT / "dados/lotes/manifesto.json").read_text())
        self.assertEqual(self.manifesto, original)

    def test_pedidos_e_status_tem_granularidades_distintas(self):
        pedidos = self.rows("pedidos", 0) + self.rows("pedidos", 1)
        estados = self.rows("status", 0) + self.rows("status", 1)
        self.assertEqual(len(pedidos), 120)
        self.assertEqual(len({r["pedido_id"] for r in pedidos}), 120)
        self.assertEqual(len(estados), 227)
        self.assertEqual(sum(r["status"] == "ENTREGUE" for r in estados), 95)
        self.assertEqual(sum(r["status"] == "CANCELADO" for r in estados), 12)
        self.assertTrue({r["pedido_id"] for r in estados} <= {r["pedido_id"] for r in pedidos})

    def test_cdc_atualiza_remove_e_insere(self):
        atuais = {}
        for r in sorted(self.rows("clientes", 0) + self.rows("clientes", 1), key=lambda r: r["timestamp"]):
            if r["operacao"] == "DELETE":
                atuais.pop(r["cliente_id"], None)
            else:
                atuais[r["cliente_id"]] = r
        self.assertEqual(len(atuais), 10)
        self.assertNotIn(8, atuais)
        self.assertIn(11, atuais)
        self.assertEqual(atuais[2]["uf"], "BA")

    def test_casos_de_csv_e_base64_documentados(self):
        with (self.destino / "csv/01.csv").open() as f:
            linhas = list(csv.DictReader(f))
        self.assertEqual(len(linhas), 3)
        self.assertEqual(linhas[0]["total"], "$100,00")
        self.assertEqual(linhas[1]["pedido_id"], "ERRO")
        evento = self.rows("eventos", 0)[0]
        valor = json.loads(base64.b64decode(evento["value"]))
        self.assertEqual(valor["user_id"], "u01")
        self.assertEqual(len(valor["items"]), 1)
        self.assertIn("price", valor["items"][0])


class TestQuiz(unittest.TestCase):
    def test_correcao_nao_depende_da_ordem_das_questoes(self):
        questoes = [dict(id="a", correta=2, referencia="a.md"), dict(id="b", correta=0, referencia="b.md")]
        resultado = corrigir(list(reversed(questoes)), {"a": 2, "b": 3})
        self.assertEqual(resultado["acertos"], 1)
        self.assertEqual(resultado["percentual"], 50.0)

    def test_resposta_ausente_nao_conta_como_acerto(self):
        self.assertEqual(corrigir([dict(id="a", correta=0, referencia="a.md")], {})["acertos"], 0)

    def test_todos_os_bancos_podem_ser_carregados_e_corrigidos(self):
        bancos = caminhos_quiz()
        self.assertEqual([len(modulos(nivel=n)) for n in (1, 2, 3)], [9, 6, 6])
        for p in bancos:
            data = carregar(p)
            respostas = {q["id"]: q["correta"] for q in data["questoes"]}
            self.assertEqual(corrigir(data["questoes"], respostas)["percentual"], 100.0)
            self.assertEqual(markdown(data), p.with_name("quiz.md").read_text())

    def test_gabarito_invalido_e_repeticao_sao_rejeitados(self):
        with tempfile.TemporaryDirectory() as temp:
            p = Path(temp) / "quiz.json"
            q = dict(id="a", enunciado="Pergunta?", alternativas=["A", "B", "C", "D"], correta=4,
                     explicacao="Motivo", referencia="a.md")
            p.write_text(json.dumps(dict(questoes=[q])))
            with self.assertRaises(ValueError):
                carregar(p)
            q["correta"] = 0
            p.write_text(json.dumps(dict(questoes=[q, q])))
            with self.assertRaises(ValueError):
                carregar(p)


if __name__ == "__main__":
    unittest.main()
