# Quiz — Qualidade e CDC

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. Uma expectation sem ON VIOLATION encontra um canal desconhecido. O que faz com a linha?

- **A.** Mantém a linha e registra a violação
- **B.** Apaga a linha sem métricas
- **C.** Falha obrigatoriamente todas as pipelines
- **D.** Cria uma tabela de quarentena automaticamente

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

O comportamento de aviso mantém a linha; quarentena precisa ser definida separadamente.

[Revisar o conteúdo](aulas/01-expectations.md)

</details>

## 2. Sua regra usa DROP ROW e a equipe precisa investigar os registros rejeitados. Qual é a próxima medida?

- **A.** Presumir que o checkpoint contém os registros rejeitados
- **B.** Preservar o bruto e criar uma saída de quarentena com predicado e motivo correspondentes
- **C.** Consultar apenas a tabela de aceitos
- **D.** Mudar todos os descartes para falha sem investigar

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

DROP ROW afeta o destino; preservar o bruto permite construir uma trilha de investigação.

[Revisar o conteúdo](aulas/02-quarentena-monitoramento.md)

</details>

## 3. Um DELETE de cliente contém chave, operação e sequência; nome e email são nulos. Qual regra respeita o contrato deste curso?

- **A.** Exigir email preenchido em qualquer operação
- **B.** Descartar todo evento com qualquer nulo
- **C.** Permitir atributos nulos para DELETE, mantendo chave e sequência obrigatórias
- **D.** Transformar o DELETE em NEW

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Exclusões não precisam repetir todos os atributos, mas ainda devem identificar e ordenar a mudança.

[Revisar o conteúdo](aulas/03-cdc-scd.md)

</details>

## 4. Depois de 10 inclusões, chegam 2 alterações, 1 exclusão e 1 inclusão de cliente novo. Quantos clientes atuais SCD1 ficam?

- **A.** 14
- **B.** 13
- **C.** 11
- **D.** 10

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

As alterações substituem valores; a inclusão e a exclusão compensam-se: 10 + 1 - 1 = 10.

[Revisar o conteúdo](aulas/03-cdc-scd.md)

</details>

## 5. Qual coluna identifica uma versão ativa em uma tabela SCD2 deste curso?

- **A.** __END_AT nulo
- **B.** __START_AT nulo
- **C.** operacao sempre igual a UPDATE
- **D.** arquivo_origem vazio

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Uma versão encerrada tem fim de validade; a ativa mantém __END_AT nulo.

[Revisar o conteúdo](aulas/03-cdc-scd.md)

</details>

## 6. Um evento antigo chega em arquivo novo após uma alteração recente da mesma chave. Que sequência deve orientar AUTO CDC?

- **A.** A ordem alfabética do arquivo
- **B.** A sequência lógica do evento definida pelo contrato da origem
- **C.** A posição da linha no arquivo
- **D.** A hora em que o aluno abriu o notebook

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Chegada e validade de negócio são conceitos distintos; SEQUENCE BY representa a ordenação lógica.

[Revisar o conteúdo](aulas/03-cdc-scd.md)

</details>

## 7. Qual preparação é necessária antes de declarar o fluxo AUTO CDC?

- **A.** Apagar todos os checkpoints do workspace
- **B.** Criar uma view comum como destino
- **C.** Declarar a streaming table de destino
- **D.** Publicar uma agenda diária obrigatória

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

O fluxo AUTO CDC aplica eventos a uma tabela streaming declarada como destino.

[Revisar o conteúdo](aulas/04-auto-cdc-laboratorio.md)

</details>

## 8. Você soma violações de três regras e obtém 7, mas só existem 5 registros de entrada. Qual interpretação pode explicar isso?

- **A.** O event log está sempre errado
- **B.** SCD1 necessariamente duplicou dados
- **C.** O número de regras deveria ser igual ao de registros
- **D.** Uma linha pode violar mais de uma regra; violações não são necessariamente linhas distintas

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

A unidade da métrica deve ser preservada: contagem por regra difere de quantidade de registros rejeitados.

[Revisar o conteúdo](aulas/02-quarentena-monitoramento.md)

</details>

## 9. Quando IGNORE NULL UPDATES pode produzir um resultado incorreto?

- **A.** Quando um nulo representa apagar intencionalmente o valor existente
- **B.** Quando a chave não muda de nome
- **C.** Quando a origem é um JSON
- **D.** Quando o fluxo usa uma tabela de destino

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Ignorar o nulo preservaria o valor anterior, contrariando a intenção de removê-lo.

[Revisar o conteúdo](aulas/03-cdc-scd.md)

</details>

## 10. Qual é a diferença central entre CDC e o Change Data Feed (CDF) do Delta?

- **A.** São sempre nomes do mesmo formato de arquivo
- **B.** CDC é o conceito/padrão de mudanças; CDF é um recurso Delta que pode fornecer uma dessas origens
- **C.** CDF só existe para criar gráficos
- **D.** CDC exige que todo evento seja um INSERT

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Uma fonte de eventos JSON também pode representar CDC, sem ser o CDF de uma tabela Delta.

[Revisar o conteúdo](aulas/04-auto-cdc-laboratorio.md)

</details>
