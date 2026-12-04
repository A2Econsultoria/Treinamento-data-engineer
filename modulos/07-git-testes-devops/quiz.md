# Quiz — Git, testes e DevOps

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. O que deve fazer um helper de transformação de DataFrame?

- **A.** Enviar email e gravar tabelas
- **B.** Retornar DataFrame sem I/O externo
- **C.** Criar credenciais
- **D.** Alterar uma branch

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Separar transformação de I/O permite testes pequenos e reutilização.

[Revisar o conteúdo](aulas/01-codigo-modular.md)

</details>

## 2. Pela regra do módulo, total exatamente 500 pertence a qual faixa?

- **A.** BAIXO
- **B.** MEDIO
- **C.** ALTO
- **D.** INVALIDO

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

ALTO inclui 500; MEDIO é menor que 500.

[Revisar o conteúdo](aulas/01-codigo-modular.md)

</details>

## 3. Qual cenário é essencial para testar fronteiras?

- **A.** Somente o maior lote
- **B.** Somente um valor comum
- **C.** Somente a existência da tabela
- **D.** Valores ao redor dos limites, nulos e entradas inválidas

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

As fronteiras e valores inválidos revelam regressões não cobertas por casos comuns.

[Revisar o conteúdo](aulas/02-testes-unitarios-integracao.md)

</details>

## 4. Qual a função da fixture de Spark nos testes?

- **A.** Compartilhar sessão de teste e controlar seu ciclo de vida
- **B.** Promover o pipeline
- **C.** Eliminar necessidade de asserts
- **D.** Substituir o schema por inferência

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

A fixture prepara a dependência e preserva sessões externas quando apropriado.

[Revisar o conteúdo](aulas/02-testes-unitarios-integracao.md)

</details>

## 5. O que assertSchemaEqual e assertDataFrameEqual verificam respectivamente?

- **A.** Preço e compute
- **B.** Contrato de schema e resultados do DataFrame
- **C.** Apenas tempo de execução
- **D.** Autenticação e permissão

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

São verificações complementares de tipos/nomes e conteúdo.

[Revisar o conteúdo](aulas/02-testes-unitarios-integracao.md)

</details>

## 6. O notebook chama pytest e imprime um código de erro sem falhar. Qual é o problema?

- **A.** O código cria outra branch
- **B.** Todo teste precisa de produção
- **C.** O job pode aparentar sucesso mesmo com testes falhando
- **D.** pytest nunca retorna código

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

O retorno de pytest precisa interromper a task se diferente de zero.

[Revisar o conteúdo](aulas/02-testes-unitarios-integracao.md)

</details>

## 7. Qual a diferença entre commit e push?

- **A.** Nenhuma
- **B.** Push cria apenas uma cópia local
- **C.** Commit sempre faz deploy
- **D.** Commit registra localmente; push envia commits ao remoto

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

As ações têm alcances distintos e não implantam dados automaticamente.

[Revisar o conteúdo](aulas/03-git-e-colaboracao.md)

</details>

## 8. Continuous delivery significa o quê neste módulo?

- **A.** Versão pronta para implantação com uma decisão de liberação
- **B.** Toda alteração é implantada automaticamente
- **C.** Somente executar cron
- **D.** Atualizar arquivos manualmente sem testes

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Implantação automática após checks é continuous deployment.

[Revisar o conteúdo](aulas/04-ci-cd-e-ambientes.md)

</details>

## 9. Por que stage e prod usam schemas distintos?

- **A.** Para substituir revisão
- **B.** Para isolar destinos e evitar que testes alterem resultados operacionais
- **C.** Porque Git não suporta branches
- **D.** Para executar sempre sem permissões

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Nomes de job diferentes não isolam dados se apontarem ao mesmo destino.

[Revisar o conteúdo](aulas/04-ci-cd-e-ambientes.md)

</details>

## 10. O CI local deste módulo passou. O que isso demonstra?

- **A.** Que houve deploy em produção
- **B.** Que permissões Databricks estão corretas
- **C.** Que testes locais e checks estruturais previstos passaram; runtime remoto exige outra evidência
- **D.** Que Spark rodou obrigatoriamente

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Validação local, validação da CLI e integração real são camadas separadas.

[Revisar o conteúdo](aulas/05-apis-bundles-automacao.md)

</details>
