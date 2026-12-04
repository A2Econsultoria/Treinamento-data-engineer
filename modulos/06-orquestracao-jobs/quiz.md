# Quiz — Orquestração com Lakeflow Jobs

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. O que representa um run?

- **A.** Uma execução concreta do job
- **B.** O tipo de compute
- **C.** Uma branch Git
- **D.** Um catálogo

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

O job é a definição; cada execução produz um run rastreável.

[Revisar o conteúdo](aulas/01-jobs-tarefas-compute.md)

</details>

## 2. Duas tarefas sobrescrevem a mesma tabela em paralelo. Qual decisão é adequada?

- **A.** Aumentar concorrência sempre
- **B.** Separar destinos ou impor uma dependência necessária
- **C.** Criar ciclo no DAG
- **D.** Usar apenas cores no diagrama

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Paralelismo exige independência das escritas e dos resultados.

[Revisar o conteúdo](aulas/01-jobs-tarefas-compute.md)

</details>

## 3. Job e task possuem parâmetro canal com a mesma chave. Qual prevalece?

- **A.** O menor valor
- **B.** O último widget criado
- **C.** O parâmetro do job
- **D.** Sempre o parâmetro da task

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Parâmetros do job têm precedência sobre os da task com mesma chave.

[Revisar o conteúdo](aulas/02-parametros-e-valores.md)

</details>

## 4. Como passar a contagem calculada por preparar para uma condição do job?

- **A.** Copiar o DataFrame para o campo
- **B.** Referenciar uma variável Python global
- **C.** Esperar cinco minutos
- **D.** Registrar task value e usar {{tasks.preparar.values.quantidade}}

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Task values compartilham resultados pequenos durante o run.

[Revisar o conteúdo](aulas/02-parametros-e-valores.md)

</details>

## 5. A entrada de um For Each contém APP e SITE. Como a nested task recebe cada item?

- **A.** Pelo parâmetro com valor {{input}}
- **B.** Por uma aresta cíclica
- **C.** Por um timeout
- **D.** Por email

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

O container itera e injeta a entrada no parâmetro configurado.

[Revisar o conteúdo](aulas/04-condicoes-e-iteracao.md)

</details>

## 6. Qual dependência deve usar uma task posterior ao loop?

- **A.** Cada processo do cluster
- **B.** O container For Each
- **C.** O nome da função Python
- **D.** O primeiro item do array

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

A dependência downstream deve apontar para a conclusão do container.

[Revisar o conteúdo](aulas/04-condicoes-e-iteracao.md)

</details>

## 7. A task lê todos os arquivos por batch e o job usa file arrival. O que ocorre?

- **A.** A leitura vira incremental automaticamente
- **B.** O trigger elimina duplicatas de negócio
- **C.** O trigger inicia o job; a estratégia de leitura continua sendo batch
- **D.** O trigger grava a tabela ouro

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Disparo e semântica de processamento pertencem a camadas diferentes.

[Revisar o conteúdo](aulas/03-agendamentos-e-triggers.md)

</details>

## 8. Após reparar um run alterando falhar para false, o que deve ser feito para futuros runs?

- **A.** Excluir o catálogo
- **B.** Apagar o histórico
- **C.** Desativar todas as validações
- **D.** Editar também o default persistente do job

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

O override do repair não corrige a definição permanente.

[Revisar o conteúdo](aulas/05-operacao-e-producao.md)

</details>

## 9. Como evitar erro de interpretação ao analisar timeline de jobs?

- **A.** Agregar períodos por workspace/job/run e considerar o histórico dos metadados
- **B.** Assumir uma linha por job para sempre
- **C.** Somar quantidades de tasks como segundos
- **D.** Ignorar workspace_id nos joins

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Runs longos podem ocupar várias linhas e metadados podem ter versões.

[Revisar o conteúdo](aulas/05-operacao-e-producao.md)

</details>

## 10. Para produção, qual conjunto é coerente?

- **A.** Código local sem commit e identidade pessoal obrigatória
- **B.** Código versionado, parâmetros de ambiente, identidade adequada e observabilidade
- **C.** All done para publicar qualquer resultado
- **D.** Retries infinitos para erro de coluna

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Versionamento, isolamento, governança e observabilidade sustentam a operação.

[Revisar o conteúdo](aulas/05-operacao-e-producao.md)

</details>
