# Databricks notebook source
# MAGIC %md
# MAGIC # Laboratório 05 — Estado atual de clientes com MERGE
# MAGIC **Tempo:** 45–60 min. **Pré-requisito:** aula 06.
# MAGIC Aplique NEW, UPDATE e DELETE mantendo uma linha por cliente e protegendo
# MAGIC versões recentes contra eventos antigos. Use soft delete com `excluido`;
# MAGIC a visão de ativos filtra essa coluna. Solução: `../solucoes/05_merge_de_clientes.py`.

# COMMAND ----------
# MAGIC %run ../../../notebooks/00_configurar

# COMMAND ----------
from pyspark.sql import functions as F
from pyspark.sql.window import Window

copiar_lote(1, grupos=["clientes"])
destino = f"{qi(my_catalog)}.{qi(schema_labs)}.m03_clientes_estado"
schema_cliente = "cliente_id BIGINT, nome STRING, email STRING, cidade STRING, uf STRING, operacao STRING, timestamp STRING"
lote_00 = spark.read.schema(schema_cliente).json(f"{volume_path}/clientes/00.json")
lote_01 = spark.read.schema(schema_cliente).json(f"{volume_path}/clientes/01.json")
display(lote_01)

# COMMAND ----------
# MAGIC %md
# MAGIC ## 1. Preparar as alterações
# MAGIC Complete preparar_lote: converta timestamp para atualizado_em, normalize
# MAGIC operacao com upper, valide chave/data/operação NEW|UPDATE|DELETE, elimine
# MAGIC duplicatas exatamente iguais e retenha a mudança mais recente por chave.
# MAGIC Um empate de mesma chave e timestamp com conteúdos diferentes deve falhar,
# MAGIC pois a fonte não deu uma ordem suficiente para escolher entre eles.

# COMMAND ----------
def preparar_lote(df):
    # TODO: validar, rejeitar ambiguidades e usar row_number por chave/tempo.
    raise NotImplementedError("TODO 1: preparar uma fonte determinística para MERGE.")

# COMMAND ----------
# MAGIC %md
# MAGIC ## 2. Criar o estado inicial
# MAGIC Prepare lote_00 e grave uma tabela Delta em destino com cliente_id, nome,
# MAGIC email, cidade, uf, atualizado_em e excluido (BOOLEAN).
# MAGIC Uma linha DELETE deve gerar tombstone excluido=true; preserve seu timestamp.
# MAGIC Para reiniciar este lab, recrie apenas essa tabela.

# COMMAND ----------
# TODO: preparar e gravar o estado inicial.
raise NotImplementedError("TODO 2: inicializar a tabela de clientes.")

# COMMAND ----------
# MAGIC %md
# MAGIC ## 3. Aplicar um lote por MERGE
# MAGIC Complete aplicar_lote: preparar a fonte; registrar uma temp view; aplicar
# MAGIC MERGE pela chave. Atualize somente se a versão da origem for mais recente
# MAGIC ou igual à do destino. Para DELETE, marque excluido=true sem apagar a linha;
# MAGIC para NEW/UPDATE, atualize atributos e excluido=false. Se a chave ainda não
# MAGIC existe, insira inclusive tombstones, pois eles protegem contra atrasos.

# COMMAND ----------
def aplicar_lote(df):
    # TODO: preparar, criar view e executar o MERGE com lista explícita de colunas.
    raise NotImplementedError("TODO 3: aplicar mudanças com guarda temporal.")

# COMMAND ----------
aplicar_lote(lote_01)
estado = spark.table(destino)
assert estado.count() == estado.select("cliente_id").distinct().count()
assert estado.where("cliente_id = 8 AND excluido").count() == 1
assert estado.where("cliente_id = 2 AND cidade = 'Salvador' AND NOT excluido").count() == 1
assert estado.where("cliente_id = 11 AND NOT excluido").count() == 1
display(estado.orderBy("cliente_id"))

# COMMAND ----------
# MAGIC %md
# MAGIC ## 4. Verificar repetição e atraso
# MAGIC Tire um retrato do estado em memória local (o conjunto é minúsculo),
# MAGIC reaplique lote_01 e comprove igualdade. Depois aplique a versão inicial do
# MAGIC cliente 2 e confirme que ele continua em Salvador. Faça o mesmo com o cliente
# MAGIC 8 e confirme que uma versão antiga não desfaz sua exclusão.

# COMMAND ----------
# TODO: demonstrar repetição e proteção de eventos antigos.
raise NotImplementedError("TODO 4: verificar estado, atraso e tombstones.")

# COMMAND ----------
# MAGIC %md
# MAGIC ## Entrega e decisão de arquitetura
# MAGIC Consulte ativos com `excluido=false`. Explique por que não usamos
# MAGIC WHEN NOT MATCHED BY SOURCE THEN DELETE sobre o lote incremental.
# MAGIC Desenhe a captura de uma origem SQL Server com gateway/staging e a de um
# MAGIC SaaS por API, identificando credencial, estado, destino e métrica de atraso.
# MAGIC Este desenho é uma prática de arquitetura; nenhuma conexão externa é criada.
