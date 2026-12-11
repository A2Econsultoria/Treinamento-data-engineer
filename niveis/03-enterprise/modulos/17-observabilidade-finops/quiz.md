# Quiz — Observabilidade, SLO e FinOps

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. Um Job terminou com sucesso. Qual conclusão ainda precisa de evidência?

- **A.** Que os dados estão atuais, completos e corretos para o consumidor.
- **B.** Que a execução possui algum status.
- **C.** Que existe um arquivo no Git.
- **D.** Que o Job tem um nome.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Sucesso de execução não substitui SLIs de conteúdo e disponibilidade.

[Revisar o conteúdo](aulas/01-slos-e-incidentes.md)

</details>

## 2. Qual relação descreve SLI, SLO e SLA?

- **A.** São três nomes para uma senha.
- **B.** Medida, objetivo numa janela e compromisso de serviço acordado.
- **C.** São sempre a mesma métrica técnica.
- **D.** SLA é apenas qualquer contagem de tabela.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Os termos têm papéis diferentes; um SLO interno não vira automaticamente um compromisso contratual.

[Revisar o conteúdo](aulas/01-slos-e-incidentes.md)

</details>

## 3. Com 1000 observações, 980 boas e alvo 99%, qual é a taxa e o burn rate relativo?

- **A.** 99% e 0.
- **B.** 100% e 1.
- **C.** 98% e 2.
- **D.** 98 DBUs e 20%.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Há 20 ruins para orçamento de 10; a razão de consumo do orçamento é 2.

[Revisar o conteúdo](aulas/01-slos-e-incidentes.md)

</details>

## 4. Uma janela não tem observações. Como tratá-la?

- **A.** Sempre como aprovação total.
- **B.** Como prova de falha de todos os clientes.
- **C.** Como custo unitário zero garantido.
- **D.** Como ausência de evidência, não como 100% de sucesso automaticamente.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

O monitor precisa de semântica para ausência de dados e expectativa de chegada.

[Revisar o conteúdo](aulas/01-slos-e-incidentes.md)

</details>

## 5. O que torna um alerta acionável?

- **A.** Condição, impacto, responsável, janela e runbook definidos.
- **B.** Uma mensagem para cada linha sem priorização.
- **C.** Somente um emoji vermelho.
- **D.** Um destino que ninguém acompanha.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Um sinal deve levar a uma resposta operacional, com contexto e ownership.

[Revisar o conteúdo](aulas/01-slos-e-incidentes.md)

</details>

## 6. Um domingo não teve vendas. max(data_evento) antigo prova pipeline parada?

- **A.** Sim; qualquer ausência é incidente.
- **B.** Não; é necessário considerar expectativa de chegada ou heartbeat.
- **C.** Sim; desde que o Job esteja verde.
- **D.** Não; métricas nunca podem indicar falha.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Freshness sem contexto pode confundir inatividade legítima com falha.

[Revisar o conteúdo](aulas/01-slos-e-incidentes.md)

</details>

## 7. Na billing, por que retrações e republicações importam?

- **A.** Porque todas devem ser somadas como valores absolutos positivos.
- **B.** Porque apenas originais são sempre a verdade final.
- **C.** Porque correções podem alterar o consumo líquido assinado.
- **D.** Porque indicam a moeda de todo contrato.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Filtrar ou tratar sinais incorretamente pode distorcer a estimativa de consumo.

[Revisar o conteúdo](aulas/02-finops-e-system-tables.md)

</details>

## 8. Por que juntar consumo e preço apenas por SKU pode ser errado?

- **A.** Porque SKU nunca pode ser usado em join.
- **B.** Porque os preços são sempre iguais para qualquer tempo.
- **C.** Porque consumo não tem unidade.
- **D.** Pode associar várias vigências/unidades/clouds e multiplicar registros.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Preço deve corresponder às dimensões e à janela aplicáveis, evitando fan-out.

[Revisar o conteúdo](aulas/02-finops-e-system-tables.md)

</details>

## 9. Preço de lista estimado equivale necessariamente à fatura?

- **A.** Não; contrato, descontos, escopo e outros encargos podem diferir.
- **B.** Sim; toda estimativa é um valor contratual.
- **C.** Sim; DBU é sempre real brasileiro.
- **D.** Não; porque custos não podem ser estimados.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Declare unidade, moeda e escopo do cálculo; não prometa um total faturado sem conciliação.

[Revisar o conteúdo](aulas/02-finops-e-system-tables.md)

</details>

## 10. Mesmo custo com metade dos registros aceitos produz qual efeito no custo por mil?

- **A.** Cai pela metade.
- **B.** O custo unitário dobra.
- **C.** Permanece necessariamente igual.
- **D.** Vira uma medida de watermark.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

O denominador útil mudou. Investigue rejeições, volume e repetição antes de atribuir a causa ao compute.

[Revisar o conteúdo](aulas/02-finops-e-system-tables.md)

</details>
