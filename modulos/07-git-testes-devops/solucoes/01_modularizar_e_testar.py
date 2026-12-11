# Databricks notebook source
# MAGIC %md
# MAGIC # Solução 01 — Pacote e testes
# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar
# COMMAND ----------
import sys
modulo = curso_root / "modulos/07-git-testes-devops"
sys.path.insert(0, str(modulo / "src"))
from varejo_devops.regras import classificar_total
assert [classificar_total(v) for v in [99.99, 100, 499.99, 500]] == ["BAIXO", "MEDIO", "MEDIO", "ALTO"]
# COMMAND ----------
# Testes Python sem dependências externas:
import unittest
suite = unittest.defaultTestLoader.discover(str(modulo / "tests/unit"))
resultado = unittest.TextTestRunner(verbosity=2).run(suite)
assert resultado.wasSuccessful(), "Testes unitários falharam."
# COMMAND ----------
# MAGIC %md
# MAGIC Para pytest, adicione-o às dependências do seu ambiente e selecione `true` no widget `testar_spark`.
# MAGIC tests/spark requer PySpark e sessão compatível; testes locais não comprovam integração com Unity Catalog.
# MAGIC Workspace Files não suporta criar `__pycache__`: desativamos bytecode e o cache do pytest antes da descoberta.
# COMMAND ----------
dbutils.widgets.dropdown("testar_spark", "false", ["false", "true"], "Executar testes Spark")
if dbutils.widgets.get("testar_spark") == "true":
    sys.dont_write_bytecode = True
    import pytest
    codigo = pytest.main(["-q", str(modulo / "tests/spark"), "-p", "no:cacheprovider"])
    assert codigo == 0, f"pytest retornou {codigo}; consulte a saída dos testes."
else:
    print("Testes Spark não executados. Selecione testar_spark=true para incluí-los.")
