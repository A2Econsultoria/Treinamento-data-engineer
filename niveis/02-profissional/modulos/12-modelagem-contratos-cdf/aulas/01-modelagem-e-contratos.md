# Granularidade, dimensões e contratos de dados

## Objetivo

Projetar tabelas que respondam perguntas de negócio sem ambiguidade e detectar mudanças incompatíveis antes de publicar indicadores.

Um contrato descreve granularidade, chave, campos, tipos, nulabilidade, domínio, moeda, timezone e semântica de mudanças. Acrescente dono, consumidores, frequência esperada e política de evolução. Um schema tecnicamente válido pode violar o contrato: `total=-1` é um número, mas pode não representar uma venda permitida.

No modelo da loja, a fato de pedidos tem uma linha por pedido. A dimensão de clientes possui atributos de cadastro. Um evento de status tem outra granularidade. Juntar todos os eventos e depois somar a receita multiplica valores; a modelagem deve orientar o join e o indicador.

## Estado atual e dimensão histórica

Uma dimensão SCD1 permite analisar pedidos usando atributos atuais. Uma dimensão SCD2 permite relacionar o pedido à versão válida no instante da operação. Essa diferença muda a resposta a “receita por UF”: uma mudança de endereço pode redistribuir vendas antigas em uma visão atual, sem mudar o histórico comercial real.

Para um join histórico, defina intervalo `[inicio, fim)` e trate fim aberto. Garanta que os intervalos de uma mesma chave não se sobreponham. Uma chave substituta pode identificar cada versão da dimensão; a chave natural identifica a entidade de negócio.

```sql
ON p.cliente_id = d.cliente_id
AND p.instante_pedido >= d.inicio
AND (p.instante_pedido < d.fim OR d.fim IS NULL)
```

Se duas versões atendem ao mesmo pedido, há um erro de intervalos ou de desempate. Não use `DISTINCT` apenas para esconder a multiplicação.

## Evolução do contrato

Adicionar uma coluna opcional costuma ser menos arriscado que renomear um campo, mudar unidade monetária ou alterar uma chave. Mesmo adições podem quebrar consumidores que dependem de `SELECT *` e posição. Classifique a alteração e planeje compatibilidade, coexistência de versões e migração dos consumidores.

No laboratório, o validador rejeita IDs inválidos, valores não finitos, datas sem fuso, canais desconhecidos e duplicações. O arquivo de contrato é versionado. Uma mudança intencional do contrato exige novos casos de teste, não somente habilitar mergeSchema.

## Aceite

Entregue o diagrama da fato/dimensão, contrato e testes positivos/negativos. Demonstre uma mudança de endereço e explique como variam as análises SCD1/SCD2. Reconcilie o número de pedidos antes/depois dos joins e a soma monetária com precisão decimal.

**Armadilha:** tratar ausência como exclusão. Um lote incremental que não menciona um cliente não prova que ele deixou de existir.

Referências: [Medallion](https://docs.databricks.com/aws/en/lakehouse/medallion) e [CDC e SCD em pipelines](https://docs.databricks.com/aws/en/ldp/cdc).
