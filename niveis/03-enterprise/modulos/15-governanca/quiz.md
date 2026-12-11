# Quiz — Governança enterprise

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. Organizar schemas por camada garante, sozinho, o controle de acesso?

- **A.** Não; é necessário definir privilégios, identidades e responsabilidades.
- **B.** Sim; o nome bronze impede consultas.
- **C.** Sim; toda ouro é pública.
- **D.** Sim; catálogo substitui grupos.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Organização e autorização são decisões complementares; nomes não concedem nem negam permissões.

[Revisar o conteúdo](aulas/01-dominios-acesso-e-tags.md)

</details>

## 2. Qual teste é necessário além de uma leitura permitida?

- **A.** Apenas repetir a mesma leitura como o mesmo usuário.
- **B.** Uma operação que deve ser negada, com a identidade efetiva registrada.
- **C.** Somente conferir o nome da função.
- **D.** Executar o quiz com outra ordem.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Testes negativos demonstram que a fronteira realmente blo queia ações fora do contrato.

[Revisar o conteúdo](aulas/01-dominios-acesso-e-tags.md)

</details>

## 3. Uma tag descritiva PII aplicada a um campo mascara automaticamente seus valores?

- **A.** Sim; toda tag é uma máscara.
- **B.** Sim; qualquer runtime interpreta tags como filtros.
- **C.** Não; a política de proteção precisa estar configurada e ser aplicável.
- **D.** Não; porque tags não podem descrever dados.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Classificação auxilia governança; a proteção depende de um mecanismo de política e seus requisitos.

[Revisar o conteúdo](aulas/01-dominios-acesso-e-tags.md)

</details>

## 4. Qual risco existe ao conceder acesso muito amplo no catálogo?

- **A.** Toda consulta fica automaticamente lenta.
- **B.** Todos os arquivos são convertidos em CSV.
- **C.** Nenhum objeto novo pode ser criado.
- **D.** A herança pode ampliar o alcance para objetos além do necessário.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Revise concessões herdadas e ownership, não apenas grants diretos na tabela.

[Revisar o conteúdo](aulas/01-dominios-acesso-e-tags.md)

</details>

## 5. Hash de email significa anonimização garantida?

- **A.** Não; correlação e contexto ainda podem permitir identificação.
- **B.** Sim; todo hash elimina qualquer risco.
- **C.** Sim; se o campo estiver na prata.
- **D.** Não; porque hash só existe em notebooks.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

A transformação técnica isolada não prova anonimização do conjunto ou seu uso permitido.

[Revisar o conteúdo](aulas/01-dominios-acesso-e-tags.md)

</details>

## 6. Quem deve ser associado a um produto de dados?

- **A.** Somente o nome genérico da plataforma.
- **B.** Dono operacional, consumidores e responsáveis pelas decisões/incidentes.
- **C.** Apenas a pessoa que fez o primeiro commit.
- **D.** Nenhum responsável depois de automatizar.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Responsabilidade clara permite agir quando qualidade, acesso ou disponibilidade falham.

[Revisar o conteúdo](aulas/01-dominios-acesso-e-tags.md)

</details>

## 7. Qual diferença entre row filter e column mask?

- **A.** Ambos apagam fisicamente todos os dados.
- **B.** Row filter altera apenas o nome da tabela.
- **C.** O primeiro restringe linhas; a segunda transforma valores apresentados da coluna.
- **D.** Column mask sempre cria um usuário.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

São controles de consulta com efeitos e requisitos distintos.

[Revisar o conteúdo](aulas/02-filtros-mascaras-e-auditoria.md)

</details>

## 8. Executar duas consultas com o mesmo usuário comprova políticas de duas identidades?

- **A.** Sim; desde que mude o nome do notebook.
- **B.** Sim; duas células representam dois usuários.
- **C.** Não; porque o UC não tem usuários.
- **D.** Não; é necessário usar identidades efetivamente distintas e verificar o contexto.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Simular um nome em uma variável não equivale a consultar como outra identidade.

[Revisar o conteúdo](aulas/02-filtros-mascaras-e-auditoria.md)

</details>

## 9. Por que acesso direto ao bucket precisa ser considerado?

- **A.** Ele pode criar um caminho fora da fronteira UC pretendida.
- **B.** Porque todo bucket é uma tabela temporária.
- **C.** Porque elimina a necessidade de rede.
- **D.** Porque nunca pode coexistir com Databricks.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Governança deve considerar caminhos alternativos, permissões e controles de armazenamento.

[Revisar o conteúdo](aulas/02-filtros-mascaras-e-auditoria.md)

</details>

## 10. Uma política causou erro numa consulta. Qual ação é adequada?

- **A.** Remover todas as máscaras imediatamente.
- **B.** Investigar requisitos e impacto antes de remover a proteção.
- **C.** Tornar a tabela pública sem análise.
- **D.** Apagar o log de auditoria.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Uma correção operacional não deve introduzir exposição não analisada.

[Revisar o conteúdo](aulas/02-filtros-mascaras-e-auditoria.md)

</details>
