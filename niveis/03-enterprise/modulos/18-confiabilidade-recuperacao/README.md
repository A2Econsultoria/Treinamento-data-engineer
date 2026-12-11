# 18 — Confiabilidade, backfill e recuperação

**Nível 3.** Ensaiar reprocessamento, correção, RPO/RTO e retomada sem duplicação.

Pré-requisito: concluir o nível anterior e ler as aulas precedentes deste nível. Reserve de 3 a 5 horas por módulo, com tempo adicional para as integrações que você provisionar. O projeto final deve ser apresentado com evidências, não apenas com o quiz.

## Roteiro

1. [Aula 1](aulas/01-backfill-e-idempotencia.md): conceitos, decisões e exemplos.
2. [Aula 2](aulas/02-dr-rpo-rto-e-retencao.md): operação, falhas e investigação.
3. [Roteiro detalhado](laboratorios/roteiro.md) e [Laboratório](laboratorios/01-laboratorio.py): implemente antes de consultar a [solução](solucoes/01-laboratorio.py).
4. [Quiz comentado](quiz.md) ou `python3 scripts/quiz.py 18` a partir da raiz.

## Ambiente e entrega

Databricks para backfill Delta; ensaio regional é runbook de infraestrutura.

Consulte [a matriz de ambientes](../../../../docs/ambientes-avancados.md). A solução descreve seu modo de execução no cabeçalho. Notebooks source são abertos no Databricks; scripts locais são executados com Python a partir da raiz do repositório. Nenhum template é executado automaticamente na nuvem pela CI deste curso.

Entregue: hipótese e contrato, comando/configuração usada, resultado observado, interpretação de uma falha e evidência de repetição. Os critérios detalhados estão nas aulas e na solução. Resultados sintéticos não são benchmarks nem garantias de SLA de produção.

Este conteúdo avançado foi elaborado para a formação a partir dos conceitos da trilha e de documentação técnica oficial citada nas aulas. Não contém imagens da Academy. Atribuições da base: [ATRIBUICOES](../../../../ATRIBUICOES.md).

[Índice do nível](../../README.md) · [Formação completa](../../../../README.md)
