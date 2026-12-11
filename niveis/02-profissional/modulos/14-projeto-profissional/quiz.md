# Quiz — Projeto profissional

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. Após aplicar dois updates, um delete e um new sobre 10 clientes, quantos ficam ativos no projeto?

- **A.** 10.
- **B.** 14.
- **C.** 12.
- **D.** 8.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Updates mantêm entidades;uma inclusão compensa uma exclusão. Eventos eestado têm contagens diferentes.

[Revisar o conteúdo](aulas/01-enunciado-profissional.md)

</details>

## 2. Qual evidência de incremento/repetição é necessária?

- **A.** Somente um Job verde.
- **B.** Carga inicial, lote novo ereexecução semnovidade com resultados conciliados.
- **C.** Uma lista de ferramentas.
- **D.** Umtemplate sem execução.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

O comportamento de repetição precisa ser demonstrado comdados e invariantes.

[Revisar o conteúdo](aulas/01-enunciado-profissional.md)

</details>

## 3. Uma venda referencia cliente depois excluído. O que fazer no contrato deste projeto?

- **A.** Apagar a venda semregistro.
- **B.** Inventar um cliente real.
- **C.** Preservar a fato e sinalizar atributos ausentes conforme a regra.
- **D.** Duplicar todas as outras vendas.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

A exclusão do cadastro não elimina automaticamente o histórico comercial.

[Revisar o conteúdo](aulas/01-enunciado-profissional.md)

</details>

## 4. Qual estratégia impede que um evento antigo ressuscite um cliente excluído?

- **A.** Ordenar pelo nome da pessoa.
- **B.** Apagar todos os timestamps.
- **C.** Apenas verificar extensão do arquivo.
- **D.** Conservar/aplicar sequência e informação de exclusão com precedência.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

O controle por chave/tempo e exclusão precisa sobreviver ao replay.

[Revisar o conteúdo](aulas/01-enunciado-profissional.md)

</details>

## 5. Qual métrica evita avaliar apenas volume bruto quando muitas linhas são rejeitadas?

- **A.** Throughput/custo por registros aceitos, além das métricas deentrada.
- **B.** Somente número de arquivos README.
- **C.** Tamanho do nome do Job.
- **D.** Aquantidade de branches.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

A população útil revela desperdício que uma taxa bruta pode esconder.

[Revisar o conteúdo](aulas/02-aceite-e-evidencias.md)

</details>

## 6. Uma integração só foi desenhada, não executada. Como pontuá-la na rubrica?

- **A.** Contar todos ospontos automaticamente.
- **B.** Marcar ocritério externo como pendente.
- **C.** Remover ocritério do relatório semexplicar.
- **D.** Afirmar que a CI local avalidou.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Arquitetura eexecução são evidências distintas. Não invente um teste externo.

[Revisar o conteúdo](aulas/02-aceite-e-evidencias.md)

</details>

## 7. Qual teste de integração é relevante à ouro?

- **A.** Só parser de notebook.
- **B.** Apenas cor dodiagrama.
- **C.** Receita equantidade conciliadas com a mesma população prata.
- **D.** Apenas presença depasta.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Uma verificação funcional entrecamadas precisa compartilhar escopo, filtro e instante.

[Revisar o conteúdo](aulas/01-enunciado-profissional.md)

</details>

## 8. Qual mudança pode multiplicar receita sem falhar tecnicamente?

- **A.** Ordenar o pequeno resultado final.
- **B.** Documentar ocontrato.
- **C.** ExecutarSHOWGRANTS.
- **D.** Join de pedidos comtodos oseventos de status antes de somar.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Um join muitos-para-um/um-para-muitos mal modelado pode manter tipos corretos e alterar indicadores.

[Revisar o conteúdo](aulas/01-enunciado-profissional.md)

</details>

## 9. O erro de moeda já chegou àprodução. Orollback de código basta?

- **A.** Não;delimite ereconstrua os dados afetados com validação.
- **B.** Sim;o Git desfaz a receita.
- **C.** Sim;basta renomear ocampo.
- **D.** Não;é preciso apagar toda aempresa.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Correção futura e reparação do passado são trabalhos relacionados, mas distintos.

[Revisar o conteúdo](aulas/02-aceite-e-evidencias.md)

</details>

## 10. O que caracteriza aprovação prática deste nível?

- **A.** Apenas acertar o quiz.
- **B.** Evidências de contrato, incremento, integração, medidas erelease conforme rubrica.
- **C.** Ter todos ostemplates baixados.
- **D.** Apenas declarar interesse em Databricks.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Quiz é complementar;execução einterpretação demonstram as propriedades da solução.

[Revisar o conteúdo](aulas/02-aceite-e-evidencias.md)

</details>
