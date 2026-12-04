"""Testes reais de fronteiras e entradas fora do contrato."""
import unittest
from varejo_devops.regras import classificar_total, normalizar_canal


class TestFaixas(unittest.TestCase):
    def test_limites_inclusivos_e_exclusivos(self):
        casos = [(0, "BAIXO"), (99.99, "BAIXO"), (100, "MEDIO"),
                 (499.99, "MEDIO"), (500, "ALTO"), (1000, "ALTO")]
        for total, esperado in casos:
            with self.subTest(total=total):
                self.assertEqual(classificar_total(total), esperado)

    def test_nulos_e_nao_numericos(self):
        for valor in [None, "", "abc", True, False]:
            with self.subTest(valor=valor):
                self.assertEqual(classificar_total(valor), "INVALIDO")

    def test_negativo_e_nao_finitos(self):
        for valor in [-0.01, float("nan"), float("inf"), float("-inf")]:
            with self.subTest(valor=valor):
                self.assertEqual(classificar_total(valor), "INVALIDO")

    def test_decimal_textual_nao_perde_fronteira(self):
        self.assertEqual(classificar_total("499.999"), "MEDIO")
        self.assertEqual(classificar_total("500.00"), "ALTO")


class TestCanais(unittest.TestCase):
    def test_canal_com_espaco_e_caixa(self):
        self.assertEqual(normalizar_canal(" app "), "APP")
        self.assertEqual(normalizar_canal("Site"), "SITE")
        self.assertEqual(normalizar_canal("loja"), "LOJA")

    def test_nulo_vazio_desconhecido(self):
        for valor in [None, "", " ", "EMAIL", 123]:
            with self.subTest(valor=valor):
                self.assertEqual(normalizar_canal(valor), "OUTRO")

    def test_normalizacao_idempotente(self):
        for valor in [" APP ", "SITE", None, "qualquer"]:
            self.assertEqual(normalizar_canal(normalizar_canal(valor)), normalizar_canal(valor))


if __name__ == "__main__":
    unittest.main()
