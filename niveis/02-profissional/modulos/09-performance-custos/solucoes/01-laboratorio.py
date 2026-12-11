# Databricks notebook source
# MAGIC %md
# MAGIC # Experimento de join e layout
# MAGIC Execute no Databricks. Recursos m09_* ficam no schema de laboratório.
# MAGIC Confira as aulas e registre resultados reais; este arquivo não foi executado na nuvem pela CI.

# COMMAND ----------
# MAGIC %run ../../../../../notebooks/00_configurar

# COMMAND ----------

from pyspark.sql import functions as F
from time import perf_counter
from statistics import median

dbutils.widgets.text('linhas', '50000')
dbutils.widgets.dropdown('testar_clustering', 'false', ['false', 'true'])
n = int(dbutils.widgets.get('linhas'))
if not 1000 <= n <= 5_000_000:
    raise ValueError('Use de 1000 a 5000000 linhas e observe sua quota de compute.')
base = f'{qi(my_catalog)}.{qi(schema_labs)}.m09_base'
pedidos = spark.range(n).select(F.col('id').alias('pedido_id'),
 F.when((F.col('id') % 10) < 9, F.lit(0)).otherwise(F.col('id') % 10000).alias('cliente_id'),
 ((F.col('id') % 10000) / 100).cast('decimal(12,2)').alias('total'))
pedidos.write.mode('overwrite').option('overwriteSchema','true').saveAsTable(base)
pedidos = spark.table(base)
clientes = spark.range(10000).select(F.col('id').alias('cliente_id'),
 F.concat(F.lit('REGIAO_'), (F.col('id') % 5).cast('string')).alias('regiao'))

def consulta(broadcast):
    dim = F.broadcast(clientes) if broadcast else clientes
    return pedidos.join(dim,'cliente_id').groupBy('regiao').agg(F.sum('total').alias('receita'))

for usar_broadcast in [False,True]:
    consulta(usar_broadcast).explain('formatted')
medidas = {False: [], True: []}
referencia = None
for repeticao in range(4):
    for variante in ([False,True] if repeticao % 2 == 0 else [True,False]):
        inicio = perf_counter()
        linhas = sorted(tuple(r) for r in consulta(variante).collect())
        duracao = perf_counter() - inicio
        if referencia is None: referencia = linhas
        assert linhas == referencia, 'A otimização mudou o resultado.'
        if repeticao: medidas[variante].append(duracao)
print({str(k): {'segundos': v, 'mediana': median(v)} for k,v in medidas.items()})
print('Não há ganho mínimo prometido: registre plano, compute e variabilidade.')
if dbutils.widgets.get('testar_clustering') == 'true':
    destino = f'{qi(my_catalog)}.{qi(schema_labs)}.m09_clusterizada'
    spark.sql(f'CREATE OR REPLACE TABLE {destino} CLUSTER BY (cliente_id) AS SELECT * FROM {base}')
    spark.sql(f'OPTIMIZE {destino}')
    display(spark.sql(f'DESCRIBE DETAIL {destino}'))
    # Compare o mesmo filtro nas duas tabelas; esta base pequena pode não demonstrar ganho.
    # IDs terminados em 9 existem no lado minoritário da distribuição sintética.
    resultados = []
    for tabela in [base, destino]:
        consulta_filtro = spark.sql(f'SELECT count(*) AS n, sum(total) AS receita FROM {tabela} WHERE cliente_id=989')
        resultados.append(tuple(consulta_filtro.first()))
        display(consulta_filtro)
    assert resultados[0][0] > 0, 'O filtro deve selecionar dados da fixture.'
    assert resultados[0] == resultados[1], 'O clustering mudou o resultado do filtro.'
