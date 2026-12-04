# PySpark essencial

## Objetivo

Construir uma transformação de DataFrame e explicar quando o processamento realmente acontece.

Spark processa dados distribuídos. O driver coordena um plano e os executores realizam trabalho em partições. PySpark oferece uma API Python para descrever esse plano. Um DataFrame é uma relação com schema; ele não é uma lista Python com todos os dados na memória local.

```python
from pyspark.sql import functions as F
from pyspark.sql.types import StructType, StructField, LongType, DoubleType

schema = StructType([
    StructField("pedido_id", LongType(), False),
    StructField("total", DoubleType(), True),
])
df = spark.createDataFrame([(1, 100.0), (2, None), (3, 500.0)], schema)
tratado = df.withColumn(
    "classe",
    F.when(F.col("total").isNull(), "SEM_VALOR")
     .when(F.col("total") < 0, "INVALIDO")
     .when(F.col("total") >= 500, "ALTO")
     .otherwise("PADRAO")
)
tratado.show()
```

`select`, `filter`, `withColumn`, `join` e `groupBy` constroem transformações. `show`, `count`, `collect` e gravações são ações que exigem execução. Essa avaliação preguiçosa permite ao otimizador combinar e reorganizar operações preservando seu significado.

Use funções nativas de Spark, como `F.upper`, `F.to_date` e `F.when`, antes de recorrer a uma UDF Python. As funções nativas fazem parte do plano e têm otimizações próprias. Uma função Python que devolve uma expressão `Column` pode ser um helper comum; isso não a torna automaticamente uma UDF.

## SQL e DataFrames

Você pode registrar uma view temporária e consultar o mesmo resultado em SQL:

```python
tratado.createOrReplaceTempView("pedidos_classificados")
spark.sql("SELECT classe, COUNT(*) AS total FROM pedidos_classificados GROUP BY classe").show()
```

Views temporárias pertencem à sessão. Uma tarefa de Job diferente pode ter outra sessão; para trocar resultados entre tarefas, grave uma tabela persistente ou use parâmetros/task values para valores pequenos.

## Joins, schema e escala

Selecione as colunas necessárias e filtre cedo quando fizer sentido. Antes de um join, verifique tipos e cardinalidade da chave. Depois, confirme a quantidade de registros e os nulos esperados. `dropDuplicates` remove duplicações segundo as colunas escolhidas; não resolve sozinho qual atualização deve prevalecer.

Evite `collect()` e `toPandas()` em tabelas grandes: ambos podem trazer dados para a memória do driver. O projeto final agrega primeiro e visualiza um resultado pequeno. Use `explain()` para observar o plano e perceber onde joins e agregações distribuem trabalho.

## Exercício

Refaça a classificação acima em SQL usando `CASE WHEN`. Depois filtre apenas `ALTO` e conte os registros. Explique por que `df.withColumn(...)` não modifica `df`: a transformação retorna um novo DataFrame.

Referências: [Guia PySpark](https://spark.apache.org/docs/latest/api/python/getting_started/index.html) e [funções SQL](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/functions.html).
