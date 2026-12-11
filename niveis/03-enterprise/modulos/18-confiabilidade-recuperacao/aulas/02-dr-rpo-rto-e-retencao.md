# Recuperação de desastre, RPO e RTO

## Objetivo

Planejar e ensaiar a retomada de um produto quando uma falha ultrapassa o escopo de uma tarefa ou tabela.

Alta disponibilidade dentro de uma região e DR entre regiões resolvem problemas distintos. Time travel, clone e retenção de log não substituem, sozinhos, um plano regional. Um cenário de desastre inclui fontes, armazenamento, catálogo, políticas, identidades, rede, código, dependências, schedulers e consumidores.

RPO expressa a perda de dados tolerável em tempo; RTO expressa o tempo para restaurar o serviço dentro do objetivo. São decisões de negócio que precisam de medição em ensaio. Uma configuração de replicação não prova que o RTO foi cumprido.

## Estratégias

Compare serviço gerenciado de DR, quando disponível e adequado, com estratégias próprias para recursos não atendidos, topologias específicas e requisitos cross-cloud. Verifique escopo de replicação, restrições, frequência, custo e procedimento atual do recurso. Não presuma paridade entre clouds/regiões/edições.

```mermaid
flowchart LR
    P[Ambiente primário] --> R[Replicação definida]
    R --> S[Ambiente de recuperação]
    F[Decisão de failover] --> S
    S --> C[Conciliação e retomada dos consumidores]
```

Uma réplica pode propagar uma exclusão acidental. Combine prevenção, retenção, cópias/restauração e segregação de responsabilidade segundo o risco. O armazenamento precisa de estratégia própria; o log de transações não recria arquivos fisicamente removidos.

## Runbook de ensaio

Inventarie dependências e seus donos. Defina gatilho para declarar desastre, autoridade para failover e como evitar dois produtores simultâneos. Registre qual versão/dado será recuperado, como as identidades obtêm acesso e como os consumidores mudam de destino.

Meça do instante declarado de indisponibilidade até a validação funcional, não apenas até o workspace abrir. Compare a última operação confiável na origem com a recuperada para calcular perda observada. Exercite também failback, resolução de divergências e desativação do ambiente alternativo.

O material inclui um template de runbook e um ensaio local de manifesto. Executar o notebook de backfill em um único workspace não é teste de DR regional. A atividade externa exige dois ambientes e coordenação com os responsáveis pela infraestrutura; marque esses critérios como pendentes até executá-los.

**Aceite:** RPO/RTO definidos, inventário completo, perda/tempo observados, evidências de reconciliação e procedimento para impedir dupla escrita.

Referência: [Disaster recovery e escopo atual](https://docs.databricks.com/aws/en/admin/disaster-recovery).
