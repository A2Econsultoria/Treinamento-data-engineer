# Databricks notebook source
# MAGIC %md
# MAGIC # Solução 05 — Validar qualidade, cadastro atual e versões
# MAGIC Execute primeiro o laboratório até preparar a fixture. Crie e execute a pipeline
# MAGIC com as fontes completas em `../pipelines/sql` ou `../pipelines/python`.
# MAGIC Este notebook consulta a saída pronta; ele não cria a pipeline por fora do editor.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
dbutils.widgets.dropdown("variante", "sql", ["sql", "python"], "Fontes da pipeline")
prefixo_tabelas = "m05_py_" if dbutils.widgets.get("variante") == "python" else "m05_"
assert prefixo_tabelas in {"m05_", "m05_py_"}


def tabela(camada, entidade):
    return f"`{my_catalog}`.`{camada}`.`{prefixo_tabelas}{entidade}`"


def contar(camada, entidade, filtro=""):
    return spark.sql(f"SELECT count(*) AS n FROM {tabela(camada, entidade)} {filtro}").first().n


assert contar(schema_bronze, "pedidos_brutos") == 5
assert contar(schema_prata, "pedidos_validos") == 2
assert contar(schema_prata, "pedidos_quarentena") == 3
assert contar(schema_prata, "pedidos_validos", "WHERE canal NOT IN ('SITE', 'APP')") == 1
assert contar(schema_prata, "pedidos_quarentena", "WHERE motivo IS NULL OR motivo = ''") == 0
display(spark.sql(f"SELECT pedido_id, data_pedido, total, motivo FROM {tabela(schema_prata, 'pedidos_quarentena')} ORDER BY pedido_id"))
display(spark.sql(f"SELECT * FROM {tabela(schema_ouro, 'aceitos_por_canal')} ORDER BY canal"))
print("Qualidade: 5 brutos = 2 aceitos + 3 rejeitados. O aviso de canal mantém a linha.")

# COMMAND ----------
arquivos = {item.name.rstrip("/") for item in dbutils.fs.ls(f"{volume_path}/clientes")}
com_mudancas = "01.json" in arquivos
eventos_esperados = 14 if com_mudancas else 10
versoes_esperadas = 13 if com_mudancas else 10
assert contar(schema_bronze, "clientes_brutos") == eventos_esperados, "Atualize a pipeline após a chegada dos arquivos."
assert contar(schema_prata, "clientes_eventos") == eventos_esperados
assert contar(schema_prata, "clientes_atuais") == 10
assert contar(schema_prata, "clientes_historico") == versoes_esperadas
assert contar(schema_prata, "clientes_historico", "WHERE __END_AT IS NULL") == 10
assert contar(schema_prata, "clientes_historico", "WHERE __END_AT IS NOT NULL") == (3 if com_mudancas else 0)
display(spark.sql(f"SELECT * FROM {tabela(schema_prata, 'clientes_atuais')} ORDER BY cliente_id"))
display(spark.sql(f"""
SELECT cliente_id, nome, cidade, uf, __START_AT, __END_AT
FROM {tabela(schema_prata, 'clientes_historico')}
WHERE cliente_id IN (2, 5, 8, 11)
ORDER BY cliente_id, __START_AT
"""))

# COMMAND ----------
if com_mudancas:
    assert contar(schema_prata, "clientes_atuais", "WHERE cliente_id = 8") == 0
    assert contar(schema_prata, "clientes_atuais", "WHERE cliente_id = 11") == 1
    for cliente in (2, 5):
        assert contar(schema_prata, "clientes_atuais", f"WHERE cliente_id = {cliente}") == 1
        assert contar(schema_prata, "clientes_historico", f"WHERE cliente_id = {cliente}") == 2
    assert contar(schema_prata, "clientes_historico", "WHERE cliente_id = 8 AND __END_AT IS NOT NULL") == 1
    print("CDC conferido: alterações mantêm uma chave atual e preservam versões no histórico.")
else:
    print("Lote inicial conferido. Copie o lote 01, atualize a pipeline e reexecute as verificações.")

# COMMAND ----------
# MAGIC %md
# MAGIC ## Investigar expectations no event log, se publicado
# MAGIC A consulta mantém atualização, dataset e nome da regra. Ela não transforma
# MAGIC o total de violações em número de pedidos distintos, nem mistura execuções.
# MAGIC Confira o schema/granularidade do log do seu ambiente antes de criar indicadores permanentes.

# COMMAND ----------
nome_log = f"{my_catalog}.{schema_bronze}.m05_eventos"
if spark.catalog.tableExists(nome_log):
    display(spark.sql(f"""
    WITH eventos AS (
      SELECT timestamp, origin.update_id AS atualizacao,
             explode(from_json(
               details:flow_progress:data_quality:expectations,
               'array<struct<name:string,dataset:string,passed_records:long,failed_records:long>>'
             )) AS regra
      FROM `{my_catalog}`.`{schema_bronze}`.m05_eventos
      WHERE event_type = 'flow_progress'
        AND details:flow_progress:status = 'COMPLETED'
    )
    SELECT timestamp, atualizacao, regra.dataset AS conjunto,
           regra.name AS expectativa, regra.passed_records AS aprovados,
           regra.failed_records AS violacoes
    FROM eventos ORDER BY timestamp DESC, conjunto, expectativa
    """))
else:
    print("Log opcional não publicado com o nome m05_eventos; confira também Table metrics no editor.")
