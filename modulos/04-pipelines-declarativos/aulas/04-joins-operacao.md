# 4. Combinar fluxos e preparar a operação

Um pedido pode ter vários eventos: criado, entregue ou cancelado. Isso explica por que um join de pedidos com eventos de status pode produzir mais linhas que a tabela de pedidos. Antes de escolher a técnica, defina a granularidade: uma linha por pedido ou uma linha por evento?

## Duas perguntas, dois joins

**Enriquecer os pedidos novos com um cadastro de referência:** uma streaming table lê pedidos com `STREAM` e combina cada novo registro com uma leitura batch do cadastro. É o join stream-static/snapshot. O exemplo lê os dez clientes iniciais de `clientes/00.json` como referência, deliberadamente fixa para esta aula.

Uma mudança posterior na dimensão não recalcula automaticamente os pedidos já processados. Se você precisa que todo o histórico reflita o cadastro atual, use uma consulta/MV sobre o conjunto atual ou planeje um reprocessamento. Uma dimensão dinâmica com histórico será estudada no módulo 05.

**Combinar todos os pedidos com todos os status disponíveis:** uma MV lê ambas as tabelas sem `STREAM` e calcula seu join. Eventos que chegam depois podem passar a fazer parte do resultado em um refresh posterior. A MV pode usar refresh incremental quando aplicável; isso não muda a definição do resultado.

```mermaid
flowchart LR
  RP[Pedidos JSON] --> BP[Bronze pedidos] --> P[Prata pedidos]
  RS[Status JSON] --> BS[Bronze status] --> S[Prata status]
  P --> J[MV: uma linha por evento associado]
  S --> J
  J --> E[MV: entregas por dia]
  C[Cadastro inicial: leitura batch] --> EN[ST: novos pedidos enriquecidos]
  P --> EN
```

Não confunda esse desenho com **stream-stream join**. Um join entre dois DataFrames streaming pode manter eventos anteriores em estado para combiná-los com novas chegadas; watermark e condições temporais ajudam a limitar esse estado. Ele não significa simplesmente juntar dois lotes novos e esquecer o passado. Essa implementação avançada fica como extensão, não é requisito do laboratório.

## Levar a pipeline para uma rotina

| Decisão | Efeito prático |
|---|---|
| Triggered | Executa uma atualização e termina; útil com agenda ou outro disparador |
| Continuous | Continua acompanhando as fontes; exige avaliar latência e custo |
| Serverless | Serviço administra recursos; disponibilidade depende do workspace |
| Classic | Requer recursos/políticas de compute; dimensionamento e autoscaling devem ser revistos |
| Current/Preview | Canal estável para operação ou canal para validar novidades |
| Run as | Identidade cujas permissões são usadas na execução |

Em produção, uma identidade de serviço com permissões adequadas ajuda a evitar depender da conta pessoal de um aluno. Permissão para ver/editar uma pipeline e permissão para ler a fonte/escrever destinos são decisões distintas.

Depois de validar manualmente, configure agenda ou inclua a pipeline em um Lakeflow Job. Defina o fuso horário explicitamente; para uma loja brasileira, não aceite um horário exibido sem verificar o fuso. Configure alertas úteis de falha e, se necessário, início/sucesso. Não deixe um exercício contínuo rodando sem necessidade; conclua e revise a agenda criada.

## Event log como evidência

O grafo ajuda durante uma execução. O event log permite investigar eventos e métricas ao longo do tempo. Na configuração avançada, publique-o no Unity Catalog como `schema_bronze.m04_eventos`. O serviço também mantém um log interno; publicá-lo facilita acesso e análise controlados.

```sql
SELECT timestamp, event_type, level, message
FROM seu_catalogo.seu_schema_bronze.m04_eventos
ORDER BY timestamp DESC
LIMIT 50;
```

Use o `origin.update_id` para separar atualizações, quando presente no schema do log. A coluna `details` contém detalhes estruturados/JSON que variam conforme o tipo de evento. Filtre `event_type` antes de interpretar campos específicos. O módulo 05 fornece uma consulta de expectativas por atualização, evitando somar reprocessamentos como se fossem clientes novos.

Entregue uma pequena ficha operacional: nome da pipeline, proprietário, identidade de execução, fonte, destinos, modo, frequência, regra de alerta, consultas de conferência e procedimento para interromper uma agenda de laboratório.

Referências: [transformar dados e joins](https://docs.databricks.com/aws/en/ldp/transform), [modos triggered/continuous](https://docs.databricks.com/aws/en/ldp/pipeline-mode), [consultar o event log](https://docs.databricks.com/aws/en/ldp/monitor-event-logs).
