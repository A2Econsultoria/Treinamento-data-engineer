# Laboratório — Corrigir um dia e ensaiar retomada

## Preparação

Databricks para backfill Delta; ensaio regional é runbook de infraestrutura.

Leia as duas aulas e use somente recursos de laboratório. Os starters interrompem até você implementar as tarefas. As soluções são referências comparáveis, não evidências de uma execução que você ainda não fez.

## Atividades

1. Execute o notebook de backfill: a ouro do dia 2 está cem vezes maior. Capture a versão de origem usada na correção.

2. Aplique a janela início incluso/fim exclusivo, repita e comprove receita50 no dia 2;dias 1 e 3 preservados.

3. Preencha templates/runbook.md com dependências, autoridade, RPO/RTO, controle de dupla escrita e failback.

4. Extensão regional: realize o ensaio em ambientes autorizados e meça o tempo até o consumidor validar e a perda observada. Não confunda o notebook local comDR regional.

## Resultado e entrega

Backfill estável e restante preservado. CritérioDR requer ensaio separado com RPO/RTO observados.

Entregue comandos, parâmetros sem segredos, observações e uma explicação de falha/repetição. [Starter](01-laboratorio.py) · [Solução](../solucoes/01-laboratorio.py).
