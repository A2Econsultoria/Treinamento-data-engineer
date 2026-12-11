# Game day, critérios e encerramento

## Objetivo

Conduzir um ensaio controlado de incidente e decidir o aceite com base em evidências e riscos residuais.

Um game day testa pessoas, processo e tecnologia. Defina escopo, população fictícia, janela, participantes, condição de interrupção e autoridade para retomar. Não provo que indisponibilidade em recursos compartilhados para ilustrar o curso.

## Roteiro

1. Declare o cenário: uma regra defeituosa publicou indicadores incompletos.
2. O monitor deve detectar freshness/completude fora do objetivo e acionar o responsável.
3. A triagem identifica commit, run, intervalo e consumidores.
4. A equipe blo queia promoção e impede dupla escrita.
5. A correção passa por teste, backfill delimitado e conciliação.
6. O consumidor confirma a retomada; registram-se perda observada, duração e custo adicional.
7. Uma revisão posterior identifica causa, controles que funcionaram e ações com responsáveis.

## Rubrica

|Critério|Pontos|Evidência|
|---|---:|---|
|Arquitetura e responsabilidades|15|ADR, inventário e owners|
|Governança e segurança|25|Políticas e duas identidades, incluindo negação|
|Operação e custos|20|SLIs, orçamento, alerta e cálculo conciliado|
|Entrega e infraestrutura|15|Revisão de planos, targets e estado|
|Recuperação|25|Backfill repetido, RPO/RTO e consumidores validados|

Sugestão:80 pontos, sem exposição de dados nem perda silenciosa. Credenciais no repositório, ausência de controle de escrita no failover ou impossibilidade de conciliar resultados são falhas críticas, independentemente da soma de pontos.

## Evidências e limites

Publique somente dados fictícios e exemplos sem segredos. Evidência local pode provar uma regra matemática ou contrato de software; não comprova autenticação real, propagação de política UC, acesso a system tables ou DR regional. Marque os critérios não executados como pendentes e registre a infraestrutura necessária para concluí-los.

Uma decisão de não usar multi-região pode ser correta se os requisitos e riscos a justificarem. Nesse caso, apresente objetivos, dependências, estratégia de disponibilidade e risco aceito. Não prometa um RPO/RTO que não foi demonstrado.

Finalize com um plano de melhoria priorizado por impacto e custo. O curso fornece uma base de formação profissional e enterprise; a aplicação precisa de adaptação à cloud, edição, organização e domínio real.

Referências: [DR](https://docs.databricks.com/aws/en/admin/disaster-recovery), [governança](https://docs.databricks.com/aws/en/data-governance/unity-catalog/best-practices) e [observabilidade](https://docs.databricks.com/aws/en/data-engineering/observability-best-practices).
