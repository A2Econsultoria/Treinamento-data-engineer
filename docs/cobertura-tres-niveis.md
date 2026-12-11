# Cobertura da formação em três níveis

O nível 1 permanece nos caminhos originais `modulos/00-*` a `modulos/08-*`. Os novos módulos são conteúdo de aprofundamento autoral, apoiado nas fontes oficiais citadas em cada aula. Não substituem a necessidade de adaptar uma solução ao domínio e à infraestrutura da organização.

| Competência | Nível 1 | Nível 2 | Nível 3 |
|---|---|---|---|
|SQL/Python/Spark|Fundamentos e transformação|Planos, experimentos e contratos|Revisão de decisões arquiteturais|
|Ingestão|Arquivos, Auto Loader e conceitos de conectores|Paginação, JDBC, Kafka e reconciliação|Identidades, rede e continuidade das dependências|
|Dados e mudanças|Delta, Medallion, CDC/SCD|Modelagem temporal, CDF e evolução|Políticas, ownership e recuperação|
|Streaming|Incremento e checkpoints|Watermarks, estado, replay e sink idempotente|Observabilidade e operação sob incidente|
|Entrega|Git, testes e exemplo de bundle|Release, targets, testes e promoção|IaC, estado, drift e responsabilidades|
|Operação|Jobs, retries e repair|Evidências de desempenho e deploy|SLO, FinOps, backfill, RPO/RTO e game day|

## Estrutura publicada

- Nível 1: 9 módulos, 36 aulas, 102 questões, laboratórios e projeto integrador originais preservados.
- Nível 2: 6 módulos, 12 aulas, 60 questões, seis laboratórios com soluções, extensões Kafka/HTTP/JDBC e bundle.
- Nível 3: 6 módulos, 12 aulas, 60 questões, seis laboratórios com soluções, consulta de billing, threat model, runbook e Terraform.
- Total: 21 módulos, 60 aulas e 222 questões comentadas. Os projetos profissionais e enterprise têm rubricas próprias.

O catálogo `curso.json` é a fonte de navegação das ferramentas. IDs de módulo são únicos entre os níveis; os comandos antigos do quiz continuam funcionando.

## O que a verificação automática comprova

A CI principal verifica sintaxe Python, referências, links, bancos de questões, dados determinísticos e regras testáveis localmente. Também executa os sete ensaios locais avançados e os testes do exemplo DevOps do nível 1.

Ela não executa Spark/SQL no Databricks, não conecta a um broker/banco real, não aplica políticas UC, não faz deploy e não provoca failover regional. Parse de YAML/HCL ou revisão de schema de bundle também não substituem execução autenticada. A [matriz de ambientes](ambientes-avancados.md) e as rubricas exigem registrar essas evidências separadamente.

## Critério de conclusão

Quizzes são autoavaliação, com sugestão de 80% após revisão. A prática exige também os invariantes e evidências definidos nas aulas. Onde não houver ambiente externo, o aluno pode concluir o ensaio local e manter explicitamente os critérios de infraestrutura pendentes. Isso conserva o valor do estudo sem declarar uma experiência que não ocorreu.
