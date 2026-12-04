# 1. O que fazer quando o dado viola uma regra?

Um pedido com valor negativo pode representar um erro, uma devolução ou outro tipo de evento. Antes de escrever uma validação, defina o contrato: neste exercício a pasta contém **pedidos de venda**, com valor não negativo e data interpretável. Devoluções precisam de outro contrato.

Uma **expectation** é uma condição avaliada durante o processamento. Ela registra a qualidade e pode determinar como tratar a linha. Não substitui conversas com quem produz e consome o dado.

| Ação | SQL | Python | Consequência |
|---|---|---|---|
| Avisar | `EXPECT (condicao)` | `@dp.expect` | Mantém a linha e registra a violação |
| Descartar | `ON VIOLATION DROP ROW` | `@dp.expect_or_drop` | Exclui a linha daquele destino |
| Falhar | `ON VIOLATION FAIL UPDATE` | `@dp.expect_or_fail` | Interrompe o fluxo afetado |

O nome da constraint ajuda a identificar a regra na interface e no event log. Use nomes que comuniquem o problema: `pedido_com_id`, `data_interpretavel`, `total_nao_negativo`. Várias regras podem ser aplicadas ao mesmo objeto. Uma falha não implica que todos os fluxos independentes já concluídos serão desfeitos.

## Um exemplo completo de decisão

```sql
CREATE OR REFRESH STREAMING TABLE pedidos_validos
(
  CONSTRAINT pedido_com_id EXPECT (pedido_id IS NOT NULL) ON VIOLATION DROP ROW,
  CONSTRAINT total_nao_negativo EXPECT (total IS NOT NULL AND total >= 0)
    ON VIOLATION DROP ROW,
  CONSTRAINT canal_conhecido EXPECT (canal IN ('SITE', 'APP'))
)
AS SELECT * FROM STREAM pedidos_preparados;
```

O canal desconhecido permanece na tabela: o objetivo é medir a mudança de origem sem perder uma venda válida. Já o ID ausente e o valor negativo impedem o registro de alcançar esse destino. A condição precisa ser verdadeira para satisfazer a regra; trate nulos explicitamente em vez de depender de comparação que resulte em `NULL`.

```python
@dp.table(name="pedidos_validos")
@dp.expect_or_drop("pedido_com_id", "pedido_id IS NOT NULL")
@dp.expect_or_drop("total_nao_negativo", "total IS NOT NULL AND total >= 0")
@dp.expect("canal_conhecido", "canal IN ('SITE', 'APP')")
def pedidos_validos():
    return spark.readStream.table("pedidos_preparados")
```

Também existem variantes `expect_all`, `expect_all_or_drop` e `expect_all_or_fail` para um dicionário de regras. Cada nome continua tendo métricas próprias. Para o iniciante, começar com uma regra por linha facilita enxergar a política adotada.

## Falhar é uma decisão operacional

Uma chave ausente em um fluxo financeiro pode justificar falha imediata. Um bairro novo no cadastro pode justificar aviso. Ao escolher falha, descreva quem investigará, como corrigirá a origem e quando reexecutará. Repetir a mesma atualização sem corrigir a causa reproduz o problema.

O arquivo [`../pipelines/falha/01-falha-critica.sql`](../pipelines/falha/01-falha-critica.sql) contém uma demonstração deliberada. Inclua-o **somente em outra pipeline**, pois sua fonte inclui um ID nulo. A atualização deve falhar; isso é o resultado esperado. O exercício principal descarta esse registro e continua.

## Sua vez

Escolha uma ação e justifique: (a) total negativo em uma venda, (b) código de canal novo, (c) chave ausente em evento de alteração de cliente. Não existe uma política universal: sua justificativa deve explicar a consequência de manter, perder ou interromper o dado.

Referências: [expectations e métricas](https://docs.databricks.com/aws/en/ldp/expectations), [decoradores Python](https://docs.databricks.com/aws/en/ldp/developer/ldp-python-ref-expectations).
