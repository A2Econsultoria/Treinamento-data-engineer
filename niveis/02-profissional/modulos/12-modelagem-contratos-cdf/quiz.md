# Quiz — Modelagem, contratos e CDF

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. Qual parte do contrato evita somar receita repetida após joins?

- **A.** A definição de granularidade e cardinalidade das chaves.
- **B.** Somente a cor do diagrama.
- **C.** O número de arquivos SQL.
- **D.** A existência de um comentário README.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

O significado de uma linha e suas relações orientam agregações corretas.

[Revisar o conteúdo](aulas/01-modelagem-e-contratos.md)

</details>

## 2. Para analisar aUF válida no momento de cada pedido, qual abordagem atende melhor?

- **A.** Sempre o cadastro atual sem histórico.
- **B.** Dimensão histórica com intervalos válidos e join temporal.
- **C.** UmDISTINCT depois dequalquer join.
- **D.** O maior nome de cidade.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

SCD2 permite relacionar atributos ao instante do fato, com intervalos não sobrepostos.

[Revisar o conteúdo](aulas/01-modelagem-e-contratos.md)

</details>

## 3. Duas versões da dimensão atendem ao mesmo instante de umpedido. Qual ação é apropriada?

- **A.** Somar asduas receitas.
- **B.** Ocultar a duplicação comLIMIT.
- **C.** Investigar sobreposição/desempate e impedir fan-out incorreto.
- **D.** Tratar como duas vendas sem contrato.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Uma chave histórica precisa de intervalos e precedência coerentes.

[Revisar o conteúdo](aulas/01-modelagem-e-contratos.md)

</details>

## 4. Adicionar uma coluna opcional nunca quebra consumidor?

- **A.** Nunca;adição é sempre transparente.
- **B.** Só quebra se oarquivo forXML.
- **C.** Sempre apaga todas as tabelas.
- **D.** Pode quebrar consumidores dependentes de SELECT* ou posição.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Compatibilidade depende também do modo como os consumidores interpretam o schema.

[Revisar o conteúdo](aulas/01-modelagem-e-contratos.md)

</details>

## 5. Um campo total negativo passa no schema DOUBLE. Isso prova conformidade do contrato?

- **A.** Não;tipos e regras de negócio são verificações distintas.
- **B.** Sim;todo número é uma venda válida.
- **C.** Sim;schema substitui todo domínio.
- **D.** Não;porque DOUBLE é texto.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Schema estrutural não valida toda semântica do valor.

[Revisar o conteúdo](aulas/01-modelagem-e-contratos.md)

</details>

## 6. Um lote incremental não menciona um cliente. Isso representa DELETE?

- **A.** Sempre.
- **B.** Somente se o contrato da origem disser isso;ausência não basta.
- **C.** Sempre que houverdez clientes.
- **D.** Sim, se a ingestão for idempotente.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Snapshots completos e deltas têm semânticas diferentes de ausência.

[Revisar o conteúdo](aulas/01-modelagem-e-contratos.md)

</details>

## 7. CDF na tabelaDelta conecta automaticamente um banco operacional?

- **A.** Sim;descobre o banco pelo nome.
- **B.** Sim;dispensa ingestão.
- **C.** Não;CDF descreve mudanças da tabela do lakehouse.
- **D.** Não;porque CDF só conta arquivos.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

CDC de origem e CDF da tabela são etapas diferentes do fluxo.

[Revisar o conteúdo](aulas/02-cdf-e-evolucao.md)

</details>

## 8. Uma UPDATE produz preimage epostimage. Para manter estado atual, pode-se contar ambas como inclusões?

- **A.** Sim;ambas são clientes novos.
- **B.** Sim;desde que o IDse repita.
- **C.** Não;updates nunca têm imagem.
- **D.** Não;é necessário interpretar os tipos de mudança e exclusões.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Preimage representa ovalor anterior;aplicação de estado precisa de semântica e sequência.

[Revisar o conteúdo](aulas/02-cdf-e-evolucao.md)

</details>

## 9. Oconsumidor fica offline além da retenção disponível de CDF. Qual conclusão é segura?

- **A.** Pode ser necessária reconstrução por snapshot/log durável confiável.
- **B.** CDF é necessariamente eterno.
- **C.** Basta mudar oLIMIT para recriar dados.
- **D.** Toda versão é um backup regional.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Recuperação depende da disponibilidade do histórico e dos arquivos/recurso utilizados.

[Revisar o conteúdo](aulas/02-cdf-e-evolucao.md)

</details>

## 10. Apagar o destino e conservar umcheckpoint já avançado é umreset correto?

- **A.** Sim;destino echeckpoint nunca se relacionam.
- **B.** Não;o consumidor pode não reprocessar os dados ausentes.
- **C.** Sim;se o nome da tabela for igual.
- **D.** Não;porque checkpoints são apenas comentários.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Estado deconsumo e dados do destino devem ser recuperados coerentemente.

[Revisar o conteúdo](aulas/02-cdf-e-evolucao.md)

</details>
