# 1. Medallion: uma tarefa para cada camada

Imagine a operação da loja fictícia **Varejo Brasil**. O sistema publica um arquivo com cem pedidos e, no dia seguinte, outro com vinte. O relatório precisa refletir os 120 pedidos, sem contar novamente o primeiro arquivo.

Chamamos de **pipeline** o caminho que transforma dados de origem em dados utilizáveis. Na arquitetura medallion, organizamos esse caminho em camadas com responsabilidades claras:

| Camada | Pergunta que responde | Exemplo do curso |
|---|---|---|
| Bronze | O que chegou e de onde veio? | Pedido bruto, nome do arquivo e instante de ingestão |
| Prata | Como representar esse dado de forma consistente? | Data convertida em timestamp, colunas selecionadas |
| Ouro | Qual informação o negócio precisa consumir? | Quantidade e faturamento por dia |

```mermaid
flowchart LR
  A[Arquivos de pedidos] --> B[Bronze: dados recebidos]
  B --> P[Prata: tipos e organização]
  P --> O[Ouro: indicadores diários]
  O --> R[Relatório da loja]
```

As camadas expressam níveis de preparação. Não são três cópias obrigatórias de todas as tabelas, nem substituem decisões sobre acesso, custo ou necessidade do negócio.

## O primeiro problema: reler tudo

Uma implementação inicial pode usar `CREATE OR REPLACE TABLE ... AS SELECT ... FROM read_files(...)`. Isso é útil para aprender e para alguns lotes pequenos. Porém, se a consulta reconstrói o destino, ela volta a ler os arquivos antigos a cada execução. Se você trocar o overwrite por um append ingênuo, pode duplicar os pedidos já carregados.

O processamento **incremental** guarda progresso e trabalha sobre dados ainda não processados. Um **checkpoint** é parte desse estado de progresso; ele não é um backup dos dados de negócio.

| Execução | Arquivos novos | Novos pedidos | Pedidos acumulados |
|---|---:|---:|---:|
| Primeira | `00.json` | 100 | 100 |
| Segunda, sem chegada | Nenhum | 0 | 100 |
| Terceira | `01.json` | 20 | 120 |

Auto Loader acompanha a descoberta dos arquivos. Isso evita reler um arquivo já registrado; **não garante que dois arquivos diferentes não tragam o mesmo pedido**. Duplicação de eventos de negócio precisa de uma regra adicional. Também não se deve sobrescrever arquivos antigos para simular correções: publique eventos novos ou adote um contrato explícito de atualização.

## Quem faz o quê

Spark executa consultas distribuídas; Structured Streaming oferece leitura e processamento contínuo/incremental; Delta Lake armazena tabelas com transações e histórico. Unity Catalog organiza os objetos e seus acessos. As pipelines declarativas coordenam definições e dependências e administram o estado necessário para executá-las.

Lakeflow reúne recursos de ingestão, transformação e orquestração. Neste curso usamos o termo **Spark Declarative Pipelines (SDP)** para o modelo declarativo. A implementação gerenciada do Databricks acrescenta recursos próprios, como expectations e AUTO CDC; esses recursos não devem ser presumidos em toda instalação do Apache Spark.

## Bronze e prata incrementais; ouro correta

Uma streaming table de bronze recebe somente novos registros. Uma streaming table de prata pode transformar apenas esses registros novos. Já uma materialized view de ouro representa o resultado da consulta sobre o estado atual: por exemplo, todas as vendas agregadas por dia. O serviço pode atualizar esse resultado de forma incremental ou recomputá-lo, conforme suporte e custo. Declarar uma MV não promete que toda execução será incremental.

## Verificação de compreensão

Explique em voz alta: por que guardar o progresso dos arquivos evita uma releitura, mas não identifica automaticamente o mesmo `pedido_id` em dois arquivos? Depois desenhe a posição das colunas `arquivo_origem` e `ingerido_em` no fluxo.

Referências: [fundamentos das pipelines](https://docs.databricks.com/aws/en/ldp/), [refresh incremental de materialized views](https://docs.databricks.com/aws/en/optimizations/incremental-refresh).
