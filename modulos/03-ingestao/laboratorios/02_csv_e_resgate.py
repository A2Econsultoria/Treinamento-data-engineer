# Databricks notebook source
# MAGIC %md
# MAGIC # Laboratório 02 — CSV, resgate e quarentena
# MAGIC **Tempo:** 40–50 min. **Pré-requisito:** aula 04.
# MAGIC Preserve os pedidos recebidos, recupere o preço com símbolo monetário por
# MAGIC uma regra explícita e encaminhe a chave inválida para revisão.
# MAGIC O total lido precisa se reconciliar com aceitos + pendentes.
# MAGIC Solução: `../solucoes/02_csv_e_resgate.py`.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
from pyspark.sql import functions as F

copiar_lote(1, grupos=["csv"])
bronze = f"{qi(my_catalog)}.{qi(schema_labs)}.m03_csv_bronze"
aceitos = f"{qi(my_catalog)}.{qi(schema_labs)}.m03_csv_aceitos"
pendentes = f"{qi(my_catalog)}.{qi(schema_labs)}.m03_csv_pendentes"
schema_pedido = "pedido_id BIGINT, cliente_id BIGINT, data_pedido STRING, total DOUBLE, canal STRING"
display(spark.sql(f"SELECT * FROM text.`{volume_path}/csv/01.csv`"))

# COMMAND ----------
# MAGIC %md
# MAGIC ## 1. Ingerir com contrato e rastreabilidade
# MAGIC Crie `bronze` com CTAS e `read_files`. Defina formato CSV, cabeçalho,
# MAGIC separador vírgula, `schema_pedido` e `rescuedDataColumn`.
# MAGIC Acrescente `arquivo_origem`, `arquivo_modificado_em` e `ingerido_em`.
# MAGIC Mantenha todos os registros, incluindo os incompatíveis.

# COMMAND ----------
# TODO: criar a tabela Bronze e atribuir sua leitura à variável dados.
raise NotImplementedError("TODO 1: ingerir CSV com schema e resgate.")

# COMMAND ----------
dados = spark.table(bronze)
assert {"_rescued_data", "arquivo_origem", "arquivo_modificado_em", "ingerido_em"}.issubset(dados.columns)
display(dados.where(F.col("_rescued_data").isNotNull()))

# COMMAND ----------
# MAGIC %md
# MAGIC ## 2. Normalizar apenas o preço conhecido
# MAGIC Crie `normalizados`, conservando as colunas originais. Extraia o campo
# MAGIC `total` de `_rescued_data`, remova `$` e espaços e substitua a vírgula
# MAGIC decimal por ponto. Use `try_cast` para obter DOUBLE e `coalesce` com o total
# MAGIC já válido. Nomeie o resultado `total_normalizado` e mantenha também
# MAGIC `total_original_resgatado`. Essa regra atende `$100,00`, não é um parser
# MAGIC universal para qualquer moeda ou separador de milhar.

# COMMAND ----------
# TODO: construir o DataFrame normalizados sem descartar nenhuma linha.
raise NotImplementedError("TODO 2: recuperar o preço conservando a evidência.")

# COMMAND ----------
# MAGIC %md
# MAGIC ## 3. Classificar aceitos e pendências
# MAGIC Acrescente `motivo_pendencia` em `classificados`. Ordem de prioridade:
# MAGIC chave de pedido ausente/inválida; cliente ausente; total irrecuperável;
# MAGIC total negativo; campos resgatados que a regra não cobre. Para a última
# MAGIC regra, desconsidere somente as chaves `total` e `_file_path` do resgate.
# MAGIC Um motivo nulo significa que o contrato mínimo deste exercício foi atendido.
# MAGIC Grave as tabelas `aceitos` e `pendentes` em overwrite, sem apagar a Bronze.

# COMMAND ----------
# TODO: classificar e gravar as duas saídas Delta.
raise NotImplementedError("TODO 3: publicar os resultados e as pendências.")

# COMMAND ----------
n_lidos = dados.count()
n_aceitos = spark.table(aceitos).count()
n_pendentes = spark.table(pendentes).count()
assert n_lidos == n_aceitos + n_pendentes
assert spark.table(aceitos).where("pedido_id IS NULL OR total_normalizado IS NULL").count() == 0
assert spark.table(pendentes).where("get_json_object(_rescued_data, '$.pedido_id') = 'ERRO'").count() == 1
assert spark.table(aceitos).where("total_original_resgatado = '$100,00' AND total_normalizado = 100").count() == 1
display(spark.table(pendentes))
print({"lidos": n_lidos, "aceitos": n_aceitos, "pendentes": n_pendentes})

# COMMAND ----------
# MAGIC %md
# MAGIC ## Entrega
# MAGIC Explique por que o identificador `ERRO` não foi convertido para um número
# MAGIC inventado. Agrupe por origem e motivo e descreva qual informação o time
# MAGIC precisaria para corrigir a pendência. Qual regra adicional seria necessária
# MAGIC para aceitar com segurança um preço como `R$ 1.234,56`?
