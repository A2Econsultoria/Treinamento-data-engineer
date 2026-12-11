# Sinais, SLO e incidentes acionáveis

## Objetivo

Definir sucesso do produto de dados de forma mensurável e transformar uma violação em ação operacional.

Job verde é um sinal de execução, não uma prova de qualidade ou atualidade. Observe disponibilidade, freshness, completude, taxa de rejeição, atraso, duração e custo. Para cada sinal, defina população, janela, fonte, frequência e responsável. Se a consulta que mede o sinal está atrasada, o próprio monitor também precisa de acompanhamento.

Um SLI é uma medida. Um SLO é seu objetivo em uma janela. Um SLA é um compromisso de serviço acordado, que pode ter consequências contratuais; não use os termos como equivalentes. Exemplo de SLO interno:99% das entregas previstas no mês publicadas até 30 minutos após a chegada completa da origem.

## Orçamento de erro

Com1000 observações e alvo 99%, há orçamento para10 ruins. Se ocorreram20 ruins, a taxa é98% e o burn rate relativo é2. A janela vazia não prova100%: falta observação. A solução calcula esses valores sem dependência da plataforma e testa os limites.

Um monitor de freshness precisa distinguir “origem legitimamente sem novidades” de “pipeline parada”. Use expectativa de chegada ou heartbeat, não apenas `max(data_evento)` sem contexto de negócio. Um domingo sem vendas pode ser diferente de uma fila acumulada.

## Alertas

Todo alerta deve responder: qual condição, qual impacto, quem atua, em quanto tempo e com qual runbook. Combine janelas curtas/longas quando apropriado para reduzir ruído e detectar consumo rápido de orçamento. Evite enviar um email por registro inválido sem agregação ou prioridade.

```mermaid
flowchart LR
    M[Métrica com contexto] --> R[Regra e janela]
    R --> A[Alerta com responsável]
    A --> I[Triagem e mitigação]
    I --> E[Evidência e aprendizado]
```

## Incidente

Separe detecção, triagem, contenção, recuperação e revisão posterior. Uma mitigação pode restaurar o serviço antes de resolver a causa definitiva. Registre horários, comandos, identidade e resultados. Não altere fontes e destinos aleatoriamente até a contagem parecer correta.

No lab, uma fixture tem 1000 entregas,20 fora do objetivo e um custo fictício. O resultado deve indicar violação e burn rate2; explique qual ação adotaria. Depois substitua pela sua janela observada no workspace e registre a origem da métrica.

Referências: [observabilidade de engenharia de dados](https://docs.databricks.com/aws/en/data-engineering/observability-best-practices) e [system tables de Jobs](https://docs.databricks.com/aws/en/admin/system-tables/jobs).
