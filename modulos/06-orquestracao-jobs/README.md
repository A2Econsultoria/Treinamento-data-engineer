# 06 — Orquestração com Lakeflow Jobs

Uma loja brasileira recebe pedidos de site, aplicativo e balcão em horários diferentes. Neste módulo você transforma notebooks independentes em um processo observável: conferir a entrada, tratar pedidos, produzir um resumo por canal e validar a publicação.

**Ao concluir:** desenhar DAGs; escolher compute e triggers; compartilhar parâmetros e resultados; criar condições e loops; reparar falhas; consultar histórico; separar jobs reutilizáveis para produção.

**Pré-requisitos:** executar ../../notebooks/00_configurar; conhecer DataFrames, SQL, Delta e Unity Catalog. Use compute compatível com o workspace. Os exemplos trabalham com dados sintéticos compartilhados e gravam somente tabelas jobs_* nos schemas do curso. Os notebooks de tarefas e soluções executam o setup comum por caminho relativo; preserve a estrutura ao importar o curso.

| Ordem | Leitura | Prática |
|---|---|---|
| 1 | [Jobs, tarefas, compute e DAG](aulas/01-jobs-tarefas-compute.md) | Desenhar sequência, funil e fan-out |
| 2 | [Parâmetros e comunicação](aulas/02-parametros-e-valores.md) | Publicar contagem e lista de canais |
| 3 | [Agendamentos e triggers](aulas/03-agendamentos-e-triggers.md) | Comparar cron, arquivo e tabela |
| 4 | [Condições e iteração](aulas/04-condicoes-e-iteracao.md) | Construir If/Else e For Each |
| 5 | [Operação e produção](aulas/05-operacao-e-producao.md) | Falhar, reparar e consultar histórico |

Reserve cerca de 3 horas, incluindo [os dois laboratórios](labs/README.md). Tente os starters antes das soluções. O quiz em quiz.json possui dez questões com explicações.

## Evidências esperadas

Guarde o desenho do DAG, a configuração de parâmetros e um run bem-sucedido. Registre também o erro proposital, o repair e a comparação das durações. Com apenas o lote 00, a entrada contém 100 pedidos. Depois de copiar o lote 01, contém 120. As tarefas reconstroem seus resultados por overwrite: isso torna o exercício repetível; não representa uma estratégia universal de ingestão incremental.

O setup compartilhado pode ser executado novamente sem remover lotes já copiados. Para testar o estado inicial em ambiente reutilizado, verifique a quantidade de arquivos antes de adotar a expectativa de 100 linhas. Os caminhos de entrada são volume_path/pedidos/00.json e 01.json; use copiar_lote(1, grupos=["pedidos"]) para simular a chegada.

## Escopo operacional

Criar/executar um job no seu workspace consome compute. Nenhum job, trigger, email ou publicação foi criado durante a preparação deste material. Ao terminar o lab, pause/remova os triggers que você configurou. Não remova tabelas de outros módulos.

Referências técnicas verificadas em 03/12/2026: [Jobs](https://docs.databricks.com/aws/en/jobs/), [For Each](https://docs.databricks.com/aws/en/jobs/tasks/for-each), [parâmetros dinâmicos](https://docs.databricks.com/aws/en/jobs/dynamic-value-references). A disponibilidade de tipos de task e triggers depende do workspace.

Adaptado de materiais da Databricks Academy. © 2026 Databricks, Inc. Todos os direitos reservados. Adaptação em português autorizada conforme declaração do mantenedor.
