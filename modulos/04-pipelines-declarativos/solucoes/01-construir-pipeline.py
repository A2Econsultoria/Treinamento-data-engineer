# Databricks notebook source
# MAGIC %md
# MAGIC # Solução 04 — Configuração, consultas e evidências
# MAGIC As definições completas estão em `../pipelines/sql` e `../pipelines/python`.
# MAGIC Configure e execute a pipeline como no laboratório antes das células de verificação.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
import json

print(json.dumps({"catalogo": my_catalog, "schema_bronze": schema_bronze,
                  "schema_prata": schema_prata, "schema_ouro": schema_ouro,
                  "entrada": volume_path}, ensure_ascii=False, indent=2))
dbutils.widgets.dropdown("variante", "sql", ["sql", "python"], "Fontes da pipeline")
prefixo_tabelas = "m04_py_" if dbutils.widgets.get("variante") == "python" else "m04_"
assert prefixo_tabelas in {"m04_", "m04_py_"}


def tabela(camada, entidade):
    return f"`{my_catalog}`.`{camada}`.`{prefixo_tabelas}{entidade}`"


arquivos_pedidos = {item.name.rstrip("/") for item in dbutils.fs.ls(f"{volume_path}/pedidos")}
esperado_pedidos = 120 if "01.json" in arquivos_pedidos else 100
arquivos_status = {item.name.rstrip("/") for item in dbutils.fs.ls(f"{volume_path}/status")}
esperado_status = 227 if "01.json" in arquivos_status else 190
for camada in (schema_bronze, schema_prata):
    obtido = spark.sql(f"SELECT count(*) AS n FROM {tabela(camada, 'pedidos')}").first().n
    assert obtido == esperado_pedidos, f"{camada}: {obtido}; esperado {esperado_pedidos}. Atualize a pipeline."
print(f"Bronze e prata: {esperado_pedidos} pedidos cada.")

# COMMAND ----------
display(spark.sql(f"""
SELECT arquivo_origem, count(*) AS quantidade
FROM {tabela(schema_bronze, 'pedidos')}
GROUP BY arquivo_origem ORDER BY arquivo_origem
"""))
display(spark.sql(f"DESCRIBE HISTORY {tabela(schema_bronze, 'pedidos')}"))
display(spark.sql(f"SELECT * FROM {tabela(schema_ouro, 'vendas_dia')} ORDER BY dia"))
quantidade_ouro = spark.sql(f"SELECT sum(quantidade) AS n FROM {tabela(schema_ouro, 'vendas_dia')}").first().n
assert quantidade_ouro == esperado_pedidos

# COMMAND ----------
contagem_join = spark.sql(f"SELECT count(*) AS n FROM {tabela(schema_ouro, 'pedidos_status')}").first().n
assert contagem_join == esperado_status, f"Join={contagem_join}, esperado={esperado_status}. Confira os dois fluxos."
enriquecidos = spark.sql(f"SELECT count(*) AS n FROM {tabela(schema_prata, 'pedidos_enriquecidos')}").first().n
assert enriquecidos == esperado_pedidos
display(spark.sql(f"""
SELECT count(*) AS linhas, count(DISTINCT pedido_id) AS pedidos_distintos
FROM {tabela(schema_ouro, 'pedidos_status')}
"""))
# SQL publica uma view comum; Python usa a MV diretamente.
if prefixo_tabelas == "m04_":
    display(spark.sql(f"SELECT * FROM {tabela(schema_ouro, 'vendas_dia_consulta')} ORDER BY dia"))

# COMMAND ----------
# MAGIC %md
# MAGIC ## Próxima execução
# MAGIC Execute `copiar_lote(1, grupos=["pedidos", "status"])`, atualize a pipeline e
# MAGIC reexecute as verificações. Sem arquivos novos, as mesmas contagens devem permanecer.
# MAGIC O join contém uma linha por evento associado, por isso sua contagem difere dos pedidos.
# MAGIC Uma referência fixa não preenche automaticamente um cliente novo ausente do cadastro inicial.

# COMMAND ----------
# Consulta opcional: funciona se você publicou o event log com esse nome.
log = f"`{my_catalog}`.`{schema_bronze}`.m04_eventos"
if spark.catalog.tableExists(f"{my_catalog}.{schema_bronze}.m04_eventos"):
    display(spark.sql(f"SELECT timestamp, event_type, level, message FROM {log} ORDER BY timestamp DESC LIMIT 30"))
else:
    print("Event log publicado é opcional. Consulte também os detalhes da execução no editor.")
