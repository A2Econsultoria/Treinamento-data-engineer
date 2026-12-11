# Projeto enterprise: produto de dados governado

## Objetivo

Demonstrar que o produto de vendas pode ser operado por uma equipe, com identidades, acesso, custo, incidente e recuperação definidos.

Use o projeto profissional como aplicação. Acrescente uma fronteira enterprise verificável: grupos de consumidores, identidade de execução, classificação de campos, observabilidade, estratégia de ambiente e runbook. O objetivo não é criar recursos caros sem necessidade; é justificar e testar as propriedades requeridas.

## Entregas

1. Arquitetura com fontes, rede, armazenamento, catálogo, aplicação, consumidores e responsáveis.
2. Matriz de autorização e políticas com teste positivo e negativo em identidades distintas.
3. Identidade de CI e Run as, autenticação e processo de rotação/revogação.
4. SLO com SLI, janela, orçamento de erro e alerta acionável.
5. Métrica de consumo/custo por produto, com unidade e tratamento de correções.
6. Plano de deploy e infraestrutura, ownership de recursos e destinos separados.
7. Backfill idempotente e ensaio de recuperação com RPO/RTO definidos e medidos.
8. Dossiê de evidências que diferencie local, workspace e infraestrutura externa.

## Ameaças e falhas obrigatórias

Introduza uma tentativa de escrita por consumidor, uma violação de contrato, uma release com destino errado e um evento de atraso além da tolerância. Prove o blo queio ou a mitigação esperada. Uma permissão excessiva deve ser detectada mesmo se o Job continuar funcionando.

Para recuperação, delimite uma população, capture a fonte confiável e preserve dados válidos fora do intervalo. Para DR regional, use ambientes autorizados e controle quem pode escrever durante failover/failback. Uma simulação em memória mede a lógica, não a disponibilidade de outra região.

```mermaid
flowchart TD
    R[Requisitos e ameaças] --> A[Arquitetura e identidades]
    A --> D[Produto de dados]
    D --> O[SLO, custos e auditoria]
    O --> G[Game day]
    G --> M[Melhorias e aceite]
```

A solução local executa contratos de acesso, SLO, custo e manifesto de backfill sobre fixtures. Ela produz um relatório de ensaio e deixa os critérios externos explicitamente pendentes. Complete com as execuções reais dos módulos15–19 para concluir a formação prática.

**Armadilha:** preencher uma checklist inteira com “sim” porque os templates existem. A evidência precisa indicar comando, identidade, ambiente, instante e resultado observado.
