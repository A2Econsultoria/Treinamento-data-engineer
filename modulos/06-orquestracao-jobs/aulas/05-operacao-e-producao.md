# Operação, recuperação e produção

Uma execução pode falhar por indisponibilidade transitória, parâmetro incorreto, mudança de schema ou erro de lógica. Retry ajuda no primeiro caso; repetir indefinidamente um erro determinístico apenas consome recursos. Configure tentativas, intervalo e timeout segundo o tempo de recuperação esperado.

Notificações devem apontar para uma ação: falha de ingestão para quem mantém a origem, atraso para quem acompanha o SLA, conclusão para quem precisa consumir. Jobs oferece eventos e destinos configuráveis; email, Teams, Slack, PagerDuty e webhook dependem das integrações administradas no workspace. Nenhuma notificação é enviada por estes arquivos.

## Reparar uma execução

1. Abra Runs e localize o run com falha.
2. Selecione a task e leia erro, parâmetros, logs e snapshot do código.
3. Corrija a causa. No lab 02, altere falhar de true para false.
4. Use Repair run e confira tarefas selecionadas e dependentes.
5. Compare tentativas original e reparada.
6. Corrija também a definição permanente do job.

O override de repair pertence àquela recuperação; ele não atualiza automaticamente os defaults futuros. Quando o código mudou, registre qual commit corresponde à correção. Escritas idempotentes facilitam a recuperação; efeitos externos, como cobrança ou envio de mensagem, precisam de proteção contra repetição.

## Consultar histórico

As system tables exigem acesso e disponibilidade na conta. O schema é system.lakeflow, dentro do catálogo system. As tabelas de timeline repartem execuções longas em intervalos, por isso uma linha não representa sempre um run inteiro.

~~~sql
WITH duracoes AS (
  SELECT workspace_id, job_id, run_id,
         MIN(period_start_time) AS inicio,
         MAX(period_end_time) AS fim,
         SUM(timestampdiff(SECOND, period_start_time, period_end_time)) AS segundos
  FROM system.lakeflow.job_run_timeline
  WHERE period_start_time >= current_timestamp() - INTERVAL 7 DAYS
  GROUP BY workspace_id, job_id, run_id
)
SELECT * FROM duracoes ORDER BY inicio DESC;
~~~

Use workspace_id junto com job_id em joins entre metadados e execuções. Metadados podem conter histórico de alterações: selecione a versão adequada antes de juntar para não multiplicar linhas. jobs/job_tasks descrevem definições; job_run_timeline/job_task_run_timeline descrevem períodos de execução; pipelines descreve pipelines. Sem permissão, analise o histórico pela UI e documente a limitação.

Timeline e detalhes de query ajudam a separar espera, planejamento e execução. Investigue I/O, arquivos, spill, joins e skew antes de aumentar compute. Compare cargas equivalentes e meça p50/p95 por período.

## Transformar o lab em operação

Um job pai pode chamar um job filho de publicação com Run Job. Divida por responsabilidade coesa; documente entradas, saídas e parâmetros. Evite cadeias profundas sem visibilidade sobre falhas.

Use código comprometido em Git com branch/tag/commit selecionado pelo job, revisão de PR e implantação reproduzível com bundles. Uma alteração local em Git folder não deve mudar silenciosamente a versão de produção. Identidade de execução e propriedade devem usar service principals com acesso suficiente às entradas e destinos; autoria pessoal do notebook não concede acesso ao run.

Separe ambientes por catálogo/schema e permissões. Aplique parâmetros de ambiente, monitore duração/custo, defina responsável e procedimento de recuperação. Não promova agendamentos ativos por acidente; valide o primeiro run antes de habilitar recorrência.

Fonte: [system tables de Jobs](https://docs.databricks.com/aws/en/admin/system-tables/jobs).
