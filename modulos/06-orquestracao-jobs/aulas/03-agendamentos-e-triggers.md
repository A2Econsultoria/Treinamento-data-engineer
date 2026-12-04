# Agendamentos e triggers

Um trigger decide quando iniciar o job; a lógica de leitura decide o que processar. Um file-arrival trigger não torna uma leitura batch incremental. No exercício, a task lê todos os JSON disponíveis e reconstrói somente as tabelas jobs_*.

| Trigger | Quando faz sentido | Atenção |
|---|---|---|
| Manual / API / CLI / SDK | Depuração, backfill, recuperação | Registrar parâmetros da execução |
| Scheduled | Fechamento diário às 08h de São Paulo | Timezone e mudanças de horário |
| File arrival | Arquivos chegam irregularmente | Monitorar o subdiretório correto |
| Table update | Downstream depende de tabelas atualizadas | Escolher ANY ou ALL deliberadamente |
| Continuous | Uma execução deve suceder a anterior | Não equivale a trigger contínuo do Spark |

No modo contínuo do Jobs, um novo run começa após o anterior terminar; a plataforma coordena reinício/retry. Uma query Structured Streaming possui seus próprios triggers e checkpoints. Não misture essas duas camadas.

## Agendamento

Na UI, abra Schedules & Triggers, escolha Scheduled e selecione America/Sao_Paulo. O editor avançado usa expressão cron do tipo Quartz. Por exemplo, 0 0 8 * * ? representa diariamente às 08:00:00 no timezone escolhido. Use a prévia da UI para conferir próximas execuções. Não copie cron Unix de cinco campos sem adaptação.

## Chegada de arquivo

Observe volume_path + "/pedidos/". O setup inicial entrega apenas 00.json; copiar_lote(1, grupos=["pedidos"]) acrescenta 01.json. Configure o trigger, teste a conexão e então simule a chegada. Alterar um arquivo existente não é um procedimento confiável para provocar um novo run.

Minimum time between triggers limita a frequência; Wait after last change espera um período sem novas chegadas para agrupar um lote. Não transforme essa espera em garantia de completude: uma entrega com manifesto ou marcador explícito pode ser necessária no processo real. A checagem é de melhor esforço e não garante latência de um minuto.

## Atualização de tabela

Selecione as tabelas relevantes e a política: ANY executa quando uma delas muda; ALL aguarda mudanças nas selecionadas. O trigger responde a alterações, não garante uma transação única entre várias origens. A task deve validar se os lotes são compatíveis. Intervalo mínimo e espera após a última alteração ajudam a reduzir execuções excessivas.

Consulte requisitos de Unity Catalog, permissões e recursos disponíveis no workspace antes de escolher o trigger. Os limites variam com file events e evolução da plataforma; este curso não fixa um número de arquivos como regra.

**Experimento:** execute manualmente, configure file arrival, copie 01, compare 100/120 pedidos, depois pause o trigger. Explique por que repetir o run não deveria duplicar o resultado deste lab.

Fontes: [file arrival](https://docs.databricks.com/aws/en/jobs/file-arrival-triggers), [table update](https://docs.databricks.com/aws/en/jobs/trigger-table-update).
