# Databricks notebook source
# MAGIC %md
# MAGIC # Verificar a tabela de integração m13_pedidos
# MAGIC Crie essa tabela no schema de cada target conforme o roteiro do laboratório.

# COMMAND ----------
dbutils.widgets.text("catalogo", "")
dbutils.widgets.text("schema", "")
def qi(v):
    return "`" + v.replace("`", "``") + "`"
catalogo, schema = dbutils.widgets.get("catalogo"), dbutils.widgets.get("schema")
if not catalogo or not schema:
    raise ValueError("Parâmetros catalogo e schema são obrigatórios.")
tabela = f"{qi(catalogo)}.{qi(schema)}.m13_pedidos"
df = spark.table(tabela)
if df.limit(1).count() == 0:
    raise ValueError("Fixture vazia não comprova o teste de integração.")
if df.where("pedido_id IS NULL OR total IS NULL OR total<0 OR canal IS NULL OR canal NOT IN ('APP','SITE')").limit(1).count():
    raise ValueError("Violação de contrato: promoção deve ser interrompida.")
if df.count() != df.select("pedido_id").distinct().count():
    raise ValueError("Duplicidade de pedido_id.")
print({"tabela": tabela, "linhas": df.count(), "contrato": "aprovado"})
