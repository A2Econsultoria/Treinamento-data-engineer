# Aula 03 — Incrementais com Auto Loader

## Objetivos

- Montar uma ingestão Python com fonte `cloudFiles` e destino Delta.
- Diferenciar estado do fluxo, schema e dados de entrada.
- Criar uma streaming table em Databricks SQL.
- Prever o efeito de reexecutar, trocar a origem ou perder um checkpoint.

## Um estado entre execuções

Quando milhares de arquivos chegam todos os dias, a equipe precisa descobrir novidades e retomar o processamento após interrupções. Auto Loader resolve a ingestão incremental de arquivos e utiliza Structured Streaming. Os resultados podem ser consumidos em uma agenda finita ou em um pipeline contínuo. A descoberta não garante ordem por nome de arquivo; se a ordem importa, use um campo do próprio dado. Consulte a [visão geral do Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/).

Considere três locais com papéis distintos:

| Local | Conteúdo | Consequência de tratá-lo como temporário |
|---|---|---|
| Origem | Arquivos recebidos | Perder a possibilidade de reler ou auditar |
| Estado/schema | Progresso e contrato observados pelo fluxo | Recomeçar uma leitura ou provocar incompatibilidade |
| Destino | Tabela Delta publicada | Perder resultados já processados |

A aplicação é coerente quando esses três pontos representam o mesmo fluxo. A pasta de schema registra sua evolução; o checkpoint preserva progresso e estado da consulta. Nos exemplos Python usamos subdiretórios separados para facilitar inspeção.

## Exemplo Python finito

O código abaixo presume uma pasta exclusiva já preparada para o fluxo. Em um notebook Serverless, AvailableNow processa o que está disponível e termina. Ele é apropriado para o experimento e para cargas incrementais agendadas; o trigger Once existe por compatibilidade, mas está obsoleto. As restrições de triggers em notebooks/jobs Serverless estão na [documentação de compute](https://docs.databricks.com/aws/en/compute/serverless/limitations).

```python
from pyspark.sql import functions as F

schema_pedido = "pedido_id BIGINT, cliente_id BIGINT, data_pedido STRING, total DOUBLE, canal STRING"
origem = f"{volume_path}/m03_exemplo_auto/entrada"
estado = f"{volume_path}/m03_exemplo_auto/estado"
destino = f"`{my_catalog}`.`{schema_labs}`.`m03_auto_exemplo`"

entrada = (spark.readStream.format("cloudFiles")
    .option("cloudFiles.format", "json")
    .option("cloudFiles.schemaLocation", f"{estado}/schema")
    .option("cloudFiles.schemaEvolutionMode", "rescue")
    .option("rescuedDataColumn", "_rescued_data")
    .schema(schema_pedido)
    .load(origem)
    .select("*", F.col("_metadata.file_name").alias("arquivo_origem")))

consulta = (entrada.writeStream
    .option("checkpointLocation", f"{estado}/checkpoint")
    .trigger(availableNow=True)
    .toTable(destino))
consulta.awaitTermination()
```

`awaitTermination` espera a conclusão do fluxo antes de consultar a contagem. Sem essa espera, sua célula seguinte pode observar uma tabela ainda incompleta. Use um checkpoint exclusivo para cada consulta independente; compartilhar um diretório entre fluxos diferentes mistura seus contratos de progresso.

O modo `rescue` torna deliberada a política desta prática: novas informações incompatíveis ficam preservadas para análise. A equipe decide depois se altera o contrato. A [referência de schema do Auto Loader](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema) descreve também `addNewColumns`, `failOnNewColumns` e `none`. Não prometa que toda mudança será aceita sem interrupção: determinados modos atualizam o schema e pedem uma nova execução.

## Inferência não é uma decisão neutra

Um total `100` e um código `00100` parecem números, mas talvez precisem de tipos diferentes. Inferir um código como número remove zeros à esquerda. Por outro lado, manter um total como texto transfere a conversão para outra etapa. No curso adotamos schema explícito para pedidos e resgate para desvios.

Auto Loader e `spark.read` não devem ser considerados leitores com defaults idênticos. Quando se escolhe inferência, a opção `cloudFiles.inferColumnTypes` altera como Auto Loader infere tipos em formatos textuais. Documente a opção utilizada e valide os tipos reais em vez de deduzi-los pela aparência da amostra.

## Streaming table em SQL

Em Databricks SQL, uma streaming table permite declarar uma leitura incremental. Um pipeline administrado executa a ingestão e a atualização. Você não configura manualmente o checkpoint desse recurso como no exemplo Python. Consulte a [sintaxe de CREATE STREAMING TABLE](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-create-streaming-table).

Execute o exemplo em SQL Warehouse compatível. Substitua catálogo/schema/caminho pelos valores da sua configuração. O schema de destino deve ser `schema_labs`, enquanto o volume de origem fica no schema Bronze.

```sql
CREATE OR REFRESH STREAMING TABLE `seu_catalogo`.`de_curso_labs`.`m03_pedidos_sql`
SCHEDULE EVERY 1 DAY
AS
SELECT pedido_id, cliente_id, data_pedido, total, canal,
       _metadata.file_name AS arquivo_origem
FROM STREAM read_files(
  '/Volumes/seu_catalogo/de_curso_bronze/entrada/pedidos',
  format => 'json',
  schema => 'pedido_id BIGINT, cliente_id BIGINT, data_pedido STRING, total DOUBLE, canal STRING',
  rescuedDataColumn => '_rescued_data'
);

REFRESH STREAMING TABLE `seu_catalogo`.`de_curso_labs`.`m03_pedidos_sql`;
```

O agendamento é opcional e usa recursos quando ocorre; para a exploração, você pode omiti-lo e atualizar manualmente. A disponibilidade depende da configuração do workspace. Não execute esse SQL como se fosse uma consulta batch comum em qualquer compute: suportar o parser não significa executar a ingestão no mesmo contexto.

## O experimento que prova o incremental

O [laboratório 03](../laboratorios/03_auto_loader.py) cria uma entrada isolada com o lote 00. A primeira execução ingere seu conteúdo. A segunda, sem mudança, mantém a contagem. Em seguida o lote 01 chega, e a terceira execução aumenta apenas pelo novo lote.

Esse resultado depende de usar o mesmo destino, origem e checkpoint. Se você apagar o checkpoint e mantiver o destino, o fluxo pode interpretar arquivos antigos como novidades. Se apagar só o destino e mantiver o checkpoint, o estado pode indicar que arquivos já foram processados. Para reiniciar um exercício, o lab cria outro par destino/estado identificado; para produção, desenhe explicitamente a recuperação.

## Armadilha: usar o nome do arquivo como relógio

`00.json` e `01.json` tornam a prática fácil de acompanhar, mas não criam garantia de processamento ordenado. Arquivos podem chegar atrasados ou ser descobertos em outra ordem. Para um cadastro, use o timestamp ou sequência da alteração e uma política de desempate; para eventos, considere o tempo do evento e os limites de atraso do processamento.

Outra armadilha é entender “exactly once” como “cada cliente aparece uma vez”. O estado protege o processamento técnico do fluxo. A chave e a política de versões continuam necessárias para resolver duplicidades de negócio.

## Verificação de entendimento

Explique, sem executar código, o que acontece em três situações: repetir a consulta sem arquivos novos; publicar o mesmo conteúdo com outro nome; excluir o checkpoint e reler toda a origem. Sua resposta deve mencionar qual unidade o fluxo acompanha e se o destino preserva registros anteriores.
