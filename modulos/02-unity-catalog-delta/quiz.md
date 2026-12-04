# Quiz — Unity Catalog e Delta Lake

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. Uma transação atômica garante o quê?

- **A.** Que a operação correspondente se conclui integralmente ou falha.
- **B.** Que toda sequência de notebooks é uma transação única.
- **C.** Que os dados satisfazem todas as regras comerciais.
- **D.** Que qualquer cliente_id é automaticamente único.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Atomicidade tem um escopo transacional. Qualidade de negócio e coordenação entre etapas exigem controles adicionais.

[Revisar o conteúdo](aulas/01-governanca-e-delta.md)

</details>

## 2. Qual escolha é adequada para uma coluna monetária com precisão e escala definidas?

- **A.** Qualquer STRING sem validação.
- **B.** DECIMAL com precisão e escala escolhidas para o domínio.
- **C.** Sempre BOOLEAN.
- **D.** FLOAT resolve todas as regras financeiras automaticamente.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

DECIMAL permite representar valores decimais com precisão/escala explícitas. Conversões e arredondamentos ainda devem ser testados.

[Revisar o conteúdo](aulas/01-governanca-e-delta.md)

</details>

## 3. Como alterar uma linha de tabela Delta governada?

- **A.** Editando manualmente um arquivo Parquet interno da tabela.
- **B.** Apagando uma entrada do transaction log no volume.
- **C.** Usando SQL ou APIs da tabela, respeitando o contrato.
- **D.** Modificando o README da tabela.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

O log e os arquivos precisam permanecer consistentes; alterações devem passar pelos mecanismos da tabela.

[Revisar o conteúdo](aulas/01-governanca-e-delta.md)

</details>

## 4. Antes de um DELETE com condição de negócio, qual verificação é recomendada?

- **A.** Executar sem WHERE e verificar depois.
- **B.** Ignorar o número de registros afetados.
- **C.** Assumir que o nome da tabela protege os dados.
- **D.** Consultar as linhas com o mesmo WHERE e conferir o escopo.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Uma verificação prévia ajuda a detectar condição incorreta. Sem WHERE, a operação pode atingir toda a tabela.

[Revisar o conteúdo](aulas/02-modificar-dados.md)

</details>

## 5. Você repete o mesmo INSERT de um pedido. O formato Delta impede automaticamente a duplicação?

- **A.** Não; a lógica de chave/idempotência precisa ser definida.
- **B.** Sim, toda coluna ID é única por convenção.
- **C.** Sim, porque INSERT funciona somente uma vez.
- **D.** Sim, sempre que o notebook tem duas células.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Transações não substituem uma regra de unicidade. Use a estratégia de ingestão/merge adequada ao contrato.

[Revisar o conteúdo](aulas/02-modificar-dados.md)

</details>

## 6. Qual comando mostra versões e operações da tabela?

- **A.** SHOW VOLUMES tabela
- **B.** DESCRIBE HISTORY tabela
- **C.** LIST HISTORY volume
- **D.** SELECT COPYRIGHT FROM tabela

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

DESCRIBE HISTORY permite localizar versões reais e metadados das operações antes de comparar estados.

[Revisar o conteúdo](aulas/03-historico-e-recuperacao.md)

</details>

## 7. Uma consulta VERSION AS OF modifica o estado atual?

- **A.** Sim, sempre apaga versões posteriores.
- **B.** Sim, é idêntica a DELETE.
- **C.** Não; ela lê o estado histórico selecionado.
- **D.** Sim, equivale a DROP TABLE.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Time travel é uma leitura histórica. RESTORE, por outro lado, altera o estado atual e gera uma nova versão.

[Revisar o conteúdo](aulas/03-historico-e-recuperacao.md)

</details>

## 8. O que acontece com o histórico ao usar RESTORE?

- **A.** O número de versão necessariamente volta para zero.
- **B.** Todas as versões futuras ficam impossíveis para sempre.
- **C.** A operação não altera nenhum dado atual.
- **D.** Uma nova versão registra a restauração; as intermediárias não são simplesmente apagadas.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

RESTORE é uma nova mudança. Avalie também seu efeito sobre consumidores incrementais.

[Revisar o conteúdo](aulas/03-historico-e-recuperacao.md)

</details>

## 9. Há uma versão no histórico, mas seus arquivos antigos foram removidos por retenção. O histórico visível garante time travel?

- **A.** Não; os arquivos e metadados necessários precisam estar disponíveis.
- **B.** Sim, o nome da versão recria os dados ausentes.
- **C.** Sim, porque histórico equivale a backup completo.
- **D.** Sim, basta aumentar o LIMIT.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Logs e arquivos têm políticas de retenção distintas. A presença de metadados não recria arquivos já removidos.

[Revisar o conteúdo](aulas/03-historico-e-recuperacao.md)

</details>

## 10. Por que não fixar a versão esperada do DELETE como3 em todo laboratório?

- **A.** Porque Delta não registra DELETE.
- **B.** Outras operações, inclusive manutenção, podem acrescentar versões.
- **C.** Porque versões são sempre letras.
- **D.** Porque SELECT aumenta a versão a cada consulta.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Localize e capture versões reais. Uma sequência didática não garante numeração invariável no ambiente.

[Revisar o conteúdo](aulas/03-historico-e-recuperacao.md)

</details>
