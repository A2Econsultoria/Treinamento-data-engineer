import contextlib
import importlib.util
import io
import json
import runpy
import sys
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "niveis/comum"))
sys.path.insert(0, str(ROOT / "scripts"))
from engenharia_avancada import (dinheiro, validar_pedido, conciliar, aplicar_eventos,
                                 ativos, paginar, avaliar_slo, plano_backfill,
                                 custo_por_mil, autorizar)
from catalogo import modulos, caminhos_quiz


class Contratos(unittest.TestCase):
    def setUp(self):
        self.pedido = dict(pedido_id=1, cliente_id=1, total="10.25", canal="APP",
                           data_pedido="2026-01-01T00:00:00Z")

    def test_valores_monetarios_e_limites(self):
        self.assertEqual(dinheiro("0.10") + dinheiro("0.20"), Decimal("0.30"))
        for v in [None, True, -1, "NaN", "Infinity", "0.001", "x", "1" * 100]:
            with self.subTest(v=v), self.assertRaises(ValueError):
                dinheiro(v)

    def test_chave_booleana_data_sem_fuso_e_canal(self):
        self.assertEqual(validar_pedido(self.pedido), [])
        errado = dict(self.pedido, pedido_id=True, data_pedido="2026-01-01", canal="OUTRO")
        self.assertEqual(set(validar_pedido(errado)), {"pedido_id_invalido", "data_invalida", "canal_invalido"})

    def test_conciliacao_rejeita_duplicidade(self):
        self.assertEqual(conciliar([self.pedido]), {"pedidos": 1, "receita": "10.25"})
        with self.assertRaises(ValueError):
            conciliar([self.pedido, self.pedido])


class Incrementos(unittest.TestCase):
    def setUp(self):
        self.novo = dict(cliente_id=1, nome="A", operacao="NEW", timestamp="2026-01-01T00:00:00Z")
        self.exclusao = dict(cliente_id=1, nome=None, operacao="DELETE", timestamp="2026-01-02T00:00:00Z")

    def test_tombstone_resiste_a_replay_e_ordem_inversa(self):
        estado = aplicar_eventos({}, [self.novo, self.exclusao])
        self.assertEqual(ativos(estado), {})
        self.assertEqual(aplicar_eventos(estado, [self.novo, self.exclusao]), estado)
        self.assertEqual(aplicar_eventos({}, [self.exclusao, self.novo]), estado)

    def test_empate_conflitante_falha_sem_alterar_entrada(self):
        estado = aplicar_eventos({}, [self.novo])
        with self.assertRaises(ValueError):
            aplicar_eventos(estado, [dict(self.novo, nome="Outro")])
        self.assertEqual(estado[1], self.novo)

    def test_paginacao_progresso_e_limites(self):
        paginas = {None: {"itens": [1], "proximo_cursor": "a"}, "a": {"itens": [2], "proximo_cursor": None}}
        self.assertEqual(list(paginar(paginas.__getitem__)), [([1], "a"), ([2], None)])
        with self.assertRaises(ValueError):
            list(paginar(lambda c: {"itens": [], "proximo_cursor": "a"}))
        with self.assertRaises(ValueError):
            list(paginar(paginas.__getitem__, max_paginas=1))
        with self.assertRaises(ValueError):
            list(paginar(paginas.__getitem__, max_paginas=0))


class Operacao(unittest.TestCase):
    def test_slo_e_janela_vazia(self):
        r = avaliar_slo(1000, 980)
        self.assertFalse(r["atende"])
        self.assertAlmostEqual(r["burn_rate"], 2)
        self.assertLess(r["orcamento_restante"], 0)
        self.assertTrue(avaliar_slo(1000, 990)["atende"])
        for args in [(0, 0), (10, 11), (10, -1)]:
            with self.assertRaises(ValueError):
                avaliar_slo(*args)

    def test_backfill_deterministico_e_fronteiras(self):
        args = ("2026-01-01T00:00:00Z", "2026-01-02T00:00:00Z", "dev", 3)
        self.assertEqual(plano_backfill(*args), plano_backfill(*args))
        self.assertNotEqual(plano_backfill(*args)["id"], plano_backfill(*args[:3], 4)["id"])
        with self.assertRaises(ValueError):
            plano_backfill(args[1], args[0], "dev", 3)
        with self.assertRaises(ValueError):
            plano_backfill(args[0], args[1], "desconhecido", 3)

    def test_custo_e_default_deny(self):
        self.assertEqual(custo_por_mil("120", 6000), Decimal("20"))
        self.assertEqual(custo_por_mil("120", 3000), Decimal("40"))
        with self.assertRaises(ValueError):
            custo_por_mil("120", 0)
        self.assertTrue(autorizar(["analistas"], "ler", "ouro"))
        self.assertFalse(autorizar(["analistas"], "gravar", "bronze"))
        self.assertFalse(autorizar(["engenheiros"], "acao_desconhecida", "ouro"))


class EstruturaEEnsaios(unittest.TestCase):
    def test_caminhos_do_nivel1_preservados(self):
        antigos = {str(p.relative_to(ROOT)) for p in (ROOT / "modulos").glob("*/quiz.json")}
        self.assertEqual(antigos, {str(p.relative_to(ROOT)) for p in caminhos_quiz(nivel=1)})
        self.assertEqual(len(modulos()), 21)

    def test_solucoes_locais_executam_sem_nuvem(self):
        for m in modulos():
            if m["id"] not in {"11", "13", "14", "16", "17", "19", "20"}:
                continue
            p = ROOT / m["pasta"] / "solucoes/01-laboratorio.py"
            with self.subTest(modulo=m["id"]), contextlib.redirect_stdout(io.StringIO()) as saida:
                runpy.run_path(str(p), run_name="__main__")
                self.assertTrue(saida.getvalue().strip())


class ClienteHTTP(unittest.TestCase):
    def test_rejeita_destino_inseguro_antes_de_conectar(self):
        p = next(ROOT.glob("niveis/02-profissional/modulos/11-*/exemplos/http_cliente.py"))
        spec = importlib.util.spec_from_file_location("http_curso", p)
        modulo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(modulo)
        for url in ["http://exemplo.invalid/", "https://u:senha@exemplo.invalid/", "https://exemplo.invalid/#fragmento"]:
            with self.subTest(url=url), self.assertRaises(ValueError):
                modulo.buscar_pagina(url, "token-ficticio")
        self.assertIsNone(modulo.SemRedirect().redirect_request(None, None, 302, "", {}, "https://outro.invalid"))


if __name__ == "__main__":
    unittest.main()
