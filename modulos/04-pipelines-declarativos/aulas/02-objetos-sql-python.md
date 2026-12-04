# 2. Escolher o objeto certo

Um nome parecido não significa o mesmo comportamento. Nesta aula, compare quatro objetos antes de editar a pipeline.

| Objeto | Guarda resultados? | Uso neste módulo |
|---|---|---|
| Streaming table | Sim, com processamento incremental | Ingestão e transformação de novos pedidos |
| Materialized view (MV) | Sim; atualizada pela consulta definidora | Indicadores e join completo de pedidos/status |
| View | Não; guarda uma consulta | Consulta publicada para consumidores |
| Temporary view | Não; definição interna à pipeline | Seleção intermediária reutilizada na ouro |

Uma view comum não torna uma consulta incremental. Neste contexto, views publicadas requerem pipeline Unity Catalog e não são fontes streaming. Uma temporary view organiza a lógica, mas não é uma tabela de saída para o analista.

## SQL: bronze, prata e ouro

O exemplo simplificado abaixo mostra a forma de cada definição; o código completo está em [`../pipelines/sql/01-pedidos.sql`](../pipelines/sql/01-pedidos.sql).

```sql
CREATE OR REFRESH STREAMING TABLE bronze_exemplo AS
SELECT *, _metadata.file_name AS arquivo_origem
FROM STREAM read_files('/Volumes/catalogo/schema/volume/pedidos',
  format => 'json');

CREATE OR REFRESH STREAMING TABLE prata_exemplo AS
SELECT pedido_id, try_cast(data_pedido AS TIMESTAMP) AS instante_pedido,
       CAST(total AS DECIMAL(12,2)) AS total
FROM STREAM bronze_exemplo;

CREATE OR REFRESH MATERIALIZED VIEW ouro_exemplo AS
SELECT date(instante_pedido) AS dia, count(*) AS quantidade,
       sum(total) AS faturamento
FROM prata_exemplo
GROUP BY date(instante_pedido);
```

`STREAM` na leitura dos arquivos ativa semântica incremental com Auto Loader. Na leitura da bronze, significa acompanhar novos registros da tabela. A MV lê a prata sem `STREAM`, para representar sua consulta completa. Não conclua que streaming tables nunca permitem agregações: Structured Streaming suporta operações com estado; seu desenho exige atenção a janelas, watermark, retenção e modo de saída. A MV é a escolha acessível para o indicador completo deste curso.

## Python: a mesma intenção

```python
from pyspark import pipelines as dp
from pyspark.sql import functions as F

@dp.table(name="bronze_exemplo")
def bronze_exemplo():
    return (spark.readStream.format("cloudFiles")
            .option("cloudFiles.format", "json")
            .schema("pedido_id LONG, data_pedido STRING, total DOUBLE")
            .load("/Volumes/catalogo/schema/volume/pedidos"))

@dp.materialized_view(name="ouro_exemplo")
def ouro_exemplo():
    return (spark.read.table("bronze_exemplo")
            .groupBy(F.to_date("data_pedido").alias("dia"))
            .agg(F.count("*").alias("quantidade")))
```

As funções decoradas **retornam DataFrames**. Não chame `collect`, `count`, `write`, `display` ou `.start()` dentro delas: o mecanismo pode avaliá-las mais de uma vez ao planejar e executar. Validação e visualização ficam nos notebooks externos. A fonte Python completa usa os parâmetros do laboratório e nomes `m04_py_*`.

`@dp.temporary_view` define uma view interna; `@dp.table` identifica uma tabela com leitura streaming; `@dp.materialized_view` torna explícito o resultado materializado de uma leitura batch. Você pode combinar arquivos SQL e Python na mesma pipeline, desde que cada objeto tenha uma definição única.

## Dependências antes da ordem dos arquivos

Se a ouro referencia a prata e a prata referencia a bronze, o mecanismo constrói esse grafo. Renomear `01-pedidos.sql` para `99-pedidos.sql` não inverte essas dependências. Uma referência incorreta, por outro lado, impede a resolução do grafo.

```mermaid
flowchart TD
 B[m04_pedidos: streaming table] --> P[m04_pedidos: streaming table prata]
 P --> V[m04_pedidos_analise: temporary view]
 V --> O[m04_vendas_dia: materialized view]
 O --> C[m04_vendas_dia_consulta: view]
```

## Para quem já encontrou DLT

Materiais antigos usam `LIVE TABLE`, `STREAMING LIVE TABLE`, `LIVE VIEW`, `import dlt` e `APPLY CHANGES`. Neste curso as definições novas usam streaming table, materialized view, `pyspark.pipelines` e AUTO CDC. Reconheça os nomes antigos ao ler código existente; não misture exemplos de gerações diferentes sem verificar sua semântica.

Exercício: escolha o objeto para (a) novos arquivos, (b) consulta de faturamento recalculada e armazenada, (c) filtro lógico publicado sem armazenar resultados. Justifique cada escolha em uma frase.

Referências: [SQL e Python](https://docs.databricks.com/aws/en/ldp/developer/sql-vs-python), [API Python](https://docs.databricks.com/aws/en/ldp/developer/python-ref), [decorador table](https://docs.databricks.com/aws/en/ldp/developer/ldp-python-ref-table), [view publicada](https://docs.databricks.com/aws/en/ldp/developer/ldp-sql-ref-create-view), [temporary view](https://docs.databricks.com/aws/en/ldp/developer/ldp-sql-ref-create-temporary-view).
