# 4. Aplicar as mudanças com AUTO CDC

Vamos manter os eventos recebidos em uma streaming table append-only e aplicar suas operações em dois destinos: cadastro atual e histórico. Uma fonte CDC não precisa ser o Change Data Feed do Delta: aqui o próprio produtor publica eventos em JSON. CDF é um recurso específico para ler mudanças de uma tabela Delta; é uma possível origem, não sinônimo de todo CDC.

## O fluxo SQL

As fontes completas estão em [`../pipelines/sql/02-clientes-cdc.sql`](../pipelines/sql/02-clientes-cdc.sql). Primeiro cria-se a tabela streaming de destino; depois um fluxo aplica as mudanças.

```sql
CREATE OR REFRESH STREAMING TABLE clientes_atuais;

CREATE FLOW manter_clientes AS AUTO CDC INTO clientes_atuais
FROM STREAM clientes_eventos
KEYS (cliente_id)
APPLY AS DELETE WHEN operacao = 'DELETE'
SEQUENCE BY sequencia
COLUMNS * EXCEPT (operacao, sequencia)
STORED AS SCD TYPE 1;
```

Leia em ordem: **onde** aplicar, **de onde** vêm eventos, **qual chave** identifica o cliente, **qual expressão** indica exclusão, **qual sequência** ordena mudanças e **quais atributos** armazenar. O fluxo não depende de os arquivos serem descobertos em ordem de nome.

Para Type 2, criamos outro destino e outro fluxo, com `STORED AS SCD TYPE 2`. A fonte SQL usa `TRACK HISTORY ON * EXCEPT (cliente_id)`: no contrato de saída desta aula, os outros atributos são `nome`, `email`, `cidade` e `uf`. Essa forma também evita diferenças de parser da lista explícita entre ambientes. A versão Python lista esses quatro atributos em `track_history_column_list`. Se adicionar colunas à saída, revise a política de histórico; metadados de ingestão não devem gerar novas versões apenas porque um processamento ocorreu novamente.

## A forma Python

```python
from pyspark import pipelines as dp
from pyspark.sql.functions import col, expr

dp.create_streaming_table(name="clientes_atuais")
dp.create_auto_cdc_flow(
    name="manter_clientes",
    target="clientes_atuais",
    source="clientes_eventos",
    keys=["cliente_id"],
    sequence_by=col("sequencia"),
    apply_as_deletes=expr("operacao = 'DELETE'"),
    except_column_list=["operacao", "sequencia"],
    stored_as_scd_type=1,
)
```

A variante completa inclui o Type 2 com `stored_as_scd_type=2` e `track_history_column_list`. A tabela de destino é declarada sem schema explícito para o mecanismo inferir os campos de controle. Se declarar um schema Type 2 manualmente, inclua `__START_AT` e `__END_AT` com o mesmo tipo da sequência.

## Laboratório passo a passo

1. Execute o setup e a célula que escreve os cinco registros de qualidade em sua pasta isolada.
2. Confira os cinco parâmetros e crie a pipeline apontando somente para `pipelines/sql/**` ou `pipelines/python/**`.
3. Execute dry run e atualização normal. Com somente clientes `00`, espere 10 brutos, 10 atuais e 10 versões.
4. Confira qualidade: 5 registros brutos, 2 aceitos e 3 em quarentena.
5. Execute `copiar_lote(1, grupos=["clientes"])` no notebook e atualize a pipeline.
6. Espere 14 eventos brutos, 10 atuais, 13 versões e 10 versões ativas.
7. Compare o cliente 2 no atual e no histórico; confira que o cliente 8 não está no atual, mas tem versão encerrada no histórico.
8. Reexecute sem arquivos novos: as contagens devem permanecer.

Se o lote 01 já foi copiado em uma prática anterior, comece pelas contagens finais. Não apague tabelas de outros módulos para forçar o cenário inicial. Para recomeçar do zero, use um novo prefixo/ambiente de laboratório e preserve a origem necessária.

## Cuidados que evitam resultados enganosos

- `NEW` e `UPDATE` válidos precisam de dados completos neste contrato; DELETE pode ter atributos nulos.
- O bronze protegido por `pipelines.reset.allowed=false` não pode ser reconstruído por um reset acidental.
- AUTO CDC mantém estado e usa retenções para eventos fora de ordem; dimensione essas retenções com a latência real da origem ao sair do laboratório.
- SCD2 permite consultar versões, mas não é uma cópia de segurança nem prova de cumprimento de uma obrigação de retenção.
- Snapshot é outra forma de origem: `AUTO CDC FROM SNAPSHOT` compara fotografias ordenadas. Não use uma fotografia completa como se cada linha fosse uma mudança com operação sem definir a semântica.
- `APPLY CHANGES` é o nome antigo encontrado em exemplos. As fontes novas usam `AUTO CDC`.

Referências: [sintaxe SQL AUTO CDC](https://docs.databricks.com/aws/en/ldp/developer/ldp-sql-ref-apply-changes-into), [create_auto_cdc_flow](https://docs.databricks.com/aws/en/ldp/developer/ldp-python-ref-apply-changes), [requisitos de CDC](https://docs.databricks.com/aws/en/ldp/cdc).
