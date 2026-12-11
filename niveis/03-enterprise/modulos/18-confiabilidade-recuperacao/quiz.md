# Quiz — Confiabilidade, backfill e recuperação

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. Qual diferença é importante entre retry e backfill?

- **A.** Retry repete uma operação; backfill reconstrói uma população passada delimitada.
- **B.** São sempre o mesmo comando.
- **C.** Backfill significa apagar checkpoints sem análise.
- **D.** Retry sempre restaura todas as tabelas.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Mecanismos de retomada devem corresponder ao escopo do defeito.

[Revisar o conteúdo](aulas/01-backfill-e-idempotencia.md)

</details>

## 2. Por que capturar a versão da fonte antes de um backfill?

- **A.** Para impedir qualquer consulta futura.
- **B.** Para tornar a população de entrada reproduzível entre tentativas.
- **C.** Para substituir todos os testes.
- **D.** Para apagar o histórico.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Uma fonte mutável pode produzir correções diferentes se a fotografia não for definida.

[Revisar o conteúdo](aulas/01-backfill-e-idempotencia.md)

</details>

## 3. Qual intervalo evita sobreposição de fronteira em janelas adjacentes?

- **A.** Ambas sempre inclusivas sem deduplicação.
- **B.** Apenas um nome de arquivo sem datas.
- **C.** Início incluso e fim exclusivo, com semântica documentada.
- **D.** Qualquer intervalo com início após o fim.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

A convenção [inicio, fim) permite compor janelas contíguas sem duplicar a fronteira.

[Revisar o conteúdo](aulas/01-backfill-e-idempotencia.md)

</details>

## 4. O erro afeta só um dia da ouro. Qual risco de restaurar a tabela inteira para uma versão antiga?

- **A.** Sempre corrigir todos os problemas sem impacto.
- **B.** Garantir perda zero em todos os sistemas.
- **C.** Impedir qualquer reconciliação.
- **D.** Desfazer alterações corretas de outros dias ou consumidores.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

O mecanismo de correção deve respeitar a população afetada e escritas válidas posteriores.

[Revisar o conteúdo](aulas/01-backfill-e-idempotencia.md)

</details>

## 5. Como demonstrar idempotência do backfill do laboratório?

- **A.** Aplicá-lo duas vezes e comparar resultado e dados fora da janela.
- **B.** Somente abrir o notebook duas vezes.
- **C.** Renomear a tabela após cada falha.
- **D.** Fazer append do mesmo agregado duas vezes.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Repetição precisa preservar os invariantes do destino e do restante da população.

[Revisar o conteúdo](aulas/01-backfill-e-idempotencia.md)

</details>

## 6. Reusar checkpoint de produção para um replay incompatível é seguro por padrão?

- **A.** Sim; qualquer consulta aceita qualquer checkpoint.
- **B.** Não; é necessário planejar origem, estado, destino e publicação coerentes.
- **C.** Sim; se o tópico tiver o mesmo nome.
- **D.** Não; porque checkpoints nunca são usados em streaming.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Checkpoint pertence à execução e suas semânticas; reutilização indevida pode corromper a recuperação.

[Revisar o conteúdo](aulas/01-backfill-e-idempotencia.md)

</details>

## 7. Qual diferença entre HA e DR regional?

- **A.** São sinônimos de time travel.
- **B.** HA sempre replica tudo para qualquer cloud.
- **C.** HA trata disponibilidade dentro do escopo regional; DR planeja recuperação além dele.
- **D.** DR dispensa as fontes externas.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Falhas de zona e de região exigem estratégias e dependências diferentes.

[Revisar o conteúdo](aulas/02-dr-rpo-rto-e-retencao.md)

</details>

## 8. O que RPO e RTO expressam?

- **A.** Preço de lista e moeda.
- **B.** Número de branches e commits.
- **C.** Tipos de JSON e XML.
- **D.** Perda tolerável em tempo e tempo objetivo de recuperação do serviço.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Os objetivos devem ser acordados e comparados com perda/tempo observados num ensaio.

[Revisar o conteúdo](aulas/02-dr-rpo-rto-e-retencao.md)

</details>

## 9. O workspace alternativo abriu. Isso basta para afirmar RTO cumprido?

- **A.** Não; a recuperação funcional e os consumidores precisam ser validados.
- **B.** Sim; o login é todo o produto.
- **C.** Sim; qualquer tabela pode ficar incompleta.
- **D.** Não; RTO é apenas um número de contrato sem teste.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Meça a retomada do serviço dentro do escopo definido, não apenas a existência de infraestrutura.

[Revisar o conteúdo](aulas/02-dr-rpo-rto-e-retencao.md)

</details>

## 10. Qual controle é essencial durante failover/failback?

- **A.** Manter duas escritas irrestritas sem precedência.
- **B.** Evitar produtores concorrentes indevidos e conciliar divergências.
- **C.** Apagar identidades para acelerar login.
- **D.** Ignorar a última origem confiável.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Dupla escrita e divergência podem comprometer o estado mesmo quando os ambientes estão disponíveis.

[Revisar o conteúdo](aulas/02-dr-rpo-rto-e-retencao.md)

</details>
