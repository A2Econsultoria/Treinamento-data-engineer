# Quiz — Primeiros passos no Databricks

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. Qual componente executa o código de um notebook?

- **A.** O compute selecionado para a execução.
- **B.** O nome do catálogo.
- **C.** A pasta do repositório por si só.
- **D.** O arquivo README.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Workspace organiza arquivos e assets; compute executa. Catálogos organizam e governam dados.

[Revisar o conteúdo](aulas/01-workspace-notebooks-compute.md)

</details>

## 2. Em um notebook Python no Databricks, qual magic permite uma célula SQL?

- **A.** %catalog
- **B.** %sql
- **C.** %python-sql-file
- **D.** %volume

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

A magic muda a linguagem daquela célula. O formato source preserva as magics como comentários para importação no Databricks.

[Revisar o conteúdo](aulas/01-workspace-notebooks-compute.md)

</details>

## 3. Você abriu um notebook exportado como .py com magics e quer executá-lo. Qual é o procedimento previsto nesta trilha?

- **A.** Executar todas as magics com Python local puro.
- **B.** Renomear todos os dados para .py.
- **C.** Importá-lo/abri-lo como notebook no Databricks e executar as células.
- **D.** Apagar o cabeçalho e considerar o resultado equivalente.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Notebooks source dependem do interpretador de magics e de objetos como spark/dbutils; não são scripts Python locais equivalentes.

[Revisar o conteúdo](aulas/01-workspace-notebooks-compute.md)

</details>

## 4. Qual é a hierarquia de um identificador de tabela no Unity Catalog?

- **A.** Volume → arquivo → catálogo.
- **B.** Cluster → usuário → CSV.
- **C.** Notebook → linha → coluna.
- **D.** Catálogo → schema → tabela.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

O namespace de três níveis organiza objetos governados. Caminhos de arquivos seguem outra convenção.

[Revisar o conteúdo](aulas/02-encontrando-os-dados.md)

</details>

## 5. Onde a trilha coloca os arquivos brutos que serão lidos?

- **A.** Em um volume UC, acessível por /Volumes/catalogo/schema/volume/... .
- **B.** Dentro do texto do quiz.
- **C.** Exclusivamente na memória do navegador.
- **D.** No nome da tabela ouro.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Volumes governam arquivos; tabelas oferecem uma relação consultável. O setup prepara o volume entrada.

[Revisar o conteúdo](aulas/02-encontrando-os-dados.md)

</details>

## 6. Qual diferença entre Unity Catalog e Delta Lake deve ser preservada?

- **A.** UC é um formato CSV; Delta é apenas uma tela.
- **B.** UC governa objetos e acesso; Delta é um formato de tabela com transações.
- **C.** São nomes idênticos para qualquer arquivo JSON.
- **D.** UC substitui todas as regras de negócio.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Governança e formato são conceitos complementares. Uma tabela UC não deve ser tratada automaticamente como sinônimo de Delta.

[Revisar o conteúdo](aulas/02-encontrando-os-dados.md)

</details>

## 7. O que CTAS faz?

- **A.** Apenas lista arquivos sem ler dados.
- **B.** Executa um quiz interativo.
- **C.** Cria uma tabela a partir do resultado de uma consulta.
- **D.** Cria sempre uma view temporária sem dados persistidos.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

CREATE TABLE AS SELECT cria a tabela e grava o resultado. read_files pode fornecer a origem.

[Revisar o conteúdo](aulas/03-primeira-tabela.md)

</details>

## 8. Você repete CREATE TABLE IF NOT EXISTS ... AS SELECT após mudar o arquivo. Qual comportamento merece atenção?

- **A.** Ela sempre acrescentará apenas as linhas novas.
- **B.** Ela sempre aplicará CDC por chave.
- **C.** Ela apaga automaticamente todo o catálogo.
- **D.** Se a tabela já existe, ela pode permanecer com os dados anteriores.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

IF NOT EXISTS evita recriar o objeto existente. Não é, por si só, uma estratégia de atualização incremental.

[Revisar o conteúdo](aulas/03-primeira-tabela.md)

</details>

## 9. Quando o upload manual pela interface é mais adequado?

- **A.** Em uma exploração pontual de um arquivo, após conferir opções e schema.
- **B.** Como substituto obrigatório de todo pipeline versionado.
- **C.** Para garantir automaticamente ingestão de todos os arquivos futuros.
- **D.** Para dispensar permissões no catálogo.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Upload atende conveniência pontual. Rotinas repetíveis precisam de um procedimento ou código reproduzível.

[Revisar o conteúdo](aulas/03-primeira-tabela.md)

</details>

## 10. Uma consulta falha com tabela não encontrada. Qual checagem é útil?

- **A.** Repetir o quiz sem alterar nada.
- **B.** Conferir catálogo/schema efetivos e se a etapa de criação foi executada.
- **C.** Trocar a senha do computador como primeira ação.
- **D.** Remover todos os filtros da consulta.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Nomes não qualificados dependem do contexto; a tabela também pode ainda não ter sido criada.

[Revisar o conteúdo](aulas/01-workspace-notebooks-compute.md)

</details>
