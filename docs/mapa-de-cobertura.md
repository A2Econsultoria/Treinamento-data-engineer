# Mapa de cobertura e adaptação

Esta edição reorganiza a cobertura técnica dos cinco cursos de Data Engineers em nove módulos de aprendizagem. Fundamentos foram acrescentados; demonstrações repetidas foram consolidadas; exemplos e dados foram contextualizados em um projeto de varejo. A cobertura é temática, e não uma tradução linha a linha dos notebooks originais.

O inventário fornecido continha487 arquivos:185 textuais/de dados e302 imagens. Os155 arquivos Python/SQL incluem aulas, laboratórios, fontes de projetos e helpers; os demais textos incluem dados, configurações e manifestos. [O inventário de origem](inventario-origem.csv) relaciona esses185 arquivos aos destinos desta edição. As302 imagens foram retiradas da distribuição adaptada e substituídas, quando necessário, por diagramas Mermaid próprios.

| Tema da origem | Onde estudar/praticar nesta edição |
|---|---|
| Papel da engenharia de dados, plataforma, lakehouse e Medallion | [00](../modulos/00-fundamentos/README.md), [01](../modulos/01-primeiros-passos/README.md), [04](../modulos/04-pipelines-declarativos/README.md) |
| Workspace, notebooks, múltiplas linguagens, compute e autoria assistida | [01](../modulos/01-primeiros-passos/README.md) |
| UC: catálogo/schema/tabela/volume, permissões, linhagem e descoberta | [01](../modulos/01-primeiros-passos/README.md), [02](../modulos/02-unity-catalog-delta/README.md) |
| Delta, ACID, schema, INSERT/UPDATE/DELETE e histórico | [02](../modulos/02-unity-catalog-delta/README.md) |
| Time travel, comparação de versões, retenção e recuperação | [02](../modulos/02-unity-catalog-delta/README.md) |
| CTAS, upload, read_files e COPY INTO | [01](../modulos/01-primeiros-passos/README.md), [03](../modulos/03-ingestao/README.md) |
| Auto Loader SQL/Python, streaming table, checkpoint e incremento | [03](../modulos/03-ingestao/README.md), [04](../modulos/04-pipelines-declarativos/README.md) |
| Metadados de arquivos, instante de ingestão, schema e rescued data | [03](../modulos/03-ingestao/README.md) |
| CSV com erros e correção observável | [03](../modulos/03-ingestao/README.md), [05](../modulos/05-qualidade-cdc/README.md) |
| JSON, base64, STRING/STRUCT/VARIANT e arrays | [03](../modulos/03-ingestao/README.md) |
| XML e rowTag | [03](../modulos/03-ingestao/README.md) |
| Conectores managed SaaS/bancos, gateways, Partner Connect | [03](../modulos/03-ingestao/README.md), com exercícios de arquitetura sem credenciais |
| Federation, Sharing, Marketplace e Zerobus | [03](../modulos/03-ingestao/README.md) |
| MERGE, precedência de eventos e exclusões | [03](../modulos/03-ingestao/README.md), [05](../modulos/05-qualidade-cdc/README.md) |
| ST, MV, views e organização de fontes SQL/Python | [04](../modulos/04-pipelines-declarativos/README.md) |
| Dependências declarativas, parâmetros/configuração, editor e dry run | [04](../modulos/04-pipelines-declarativos/README.md) |
| Refresh normal/completo, checkpoints e proteção contra resets | [04](../modulos/04-pipelines-declarativos/README.md) |
| Expectations: acompanhar, descartar ou falhar | [05](../modulos/05-qualidade-cdc/README.md) |
| CDC, SCD1/SCD2 e AUTO CDC em SQL/Python | [05](../modulos/05-qualidade-cdc/README.md) |
| Joins streaming/static, MV e noções de estado/watermark | [04](../modulos/04-pipelines-declarativos/README.md) |
| Pipeline em produção, triggered/continuous, Run as e event log | [04](../modulos/04-pipelines-declarativos/README.md), [05](../modulos/05-qualidade-cdc/README.md) |
| Jobs, tipos de tarefa, DAG e compute | [06](../modulos/06-orquestracao-jobs/README.md) |
| Parâmetros job/task, widgets, referências dinâmicas e task values | [06](../modulos/06-orquestracao-jobs/README.md) |
| Cron/timezone, file arrival, table update e continuous | [06](../modulos/06-orquestracao-jobs/README.md) |
| Run-if, If/Else, For Each e Run Job | [06](../modulos/06-orquestracao-jobs/README.md) |
| Retries, notificações, monitoramento, system tables e repair | [06](../modulos/06-orquestracao-jobs/README.md) |
| Software engineering, modularização e funções PySpark | [00](../modulos/00-fundamentos/README.md), [07](../modulos/07-git-testes-devops/README.md) |
| Pytest, fixtures, assertDataFrameEqual/assertSchemaEqual e integração | [07](../modulos/07-git-testes-devops/README.md) |
| DevOps/DataOps, testing pyramid, delivery/deployment e isolamento | [07](../modulos/07-git-testes-devops/README.md) |
| Git folders, branches, commits, push/pull, PR e revisão | [07](../modulos/07-git-testes-devops/README.md) |
| REST, CLI, SDK e bundles declarativos | [07](../modulos/07-git-testes-devops/README.md) |
| Setup, dados de apoio e limpeza | [Preparação](preparacao.md), notebooks compartilhados e gerador local |
| Síntese, próximos passos e projeto | [08](../modulos/08-projeto-final/README.md) |

## Mudanças intencionais

- Os datasets Marketplace e a infraestrutura específica da Academy foram substituídos por arquivos fictícios versionados e configuração de catálogo existente.
- A sequência começa com SQL/Python e aproxima ingestão, transformação e operação em um mesmo domínio.
- Erros intencionais são identificados como exercícios, com starters e soluções separados.
- Estados antigos de preview, nomes históricos e afirmações simplificadas foram revisados com documentação oficial. A edição diferencia UC/Delta, idempotência/deduplicação, retenção de log/arquivos e eventos/entidades.
- Casos bancários, de saúde e funcionários foram consolidados em exemplos de varejo quando serviam ao mesmo objetivo técnico. Um pequeno dataset de funcionários permanece para estudo complementar.
- Quizzes e avaliação final foram elaborados para esta edição; não reproduzem questões de certificação.

## Limite da verificação

Os scripts locais verificam sintaxe Python, dados, quizzes, links e referências. SQL, pipelines, Jobs, permissões e integrações precisam de execução no workspace. O [guia de manutenção](manutencao.md) registra esse roteiro de validação, incluindo o bundle de exemplo. A aprovação local não é evidência de execução de todos os workloads Databricks.
