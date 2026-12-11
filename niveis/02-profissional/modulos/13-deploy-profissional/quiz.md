# Quiz — Deploy profissional com bundles

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. Qual evidência identifica o artefato realmente promovido?

- **A.** Commit, configuração resolvida, target e IDs/resultados do deploy/run.
- **B.** Somente o nome do desenvolvedor.
- **C.** Um print local sem destino.
- **D.** O título do repositório.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Uma release reproduzível relaciona revisão, ambiente e execução efetiva.

[Revisar o conteúdo](aulas/01-release-e-bundle.md)

</details>

## 2. Um parse local de YAML comprova que o Job executa no workspace?

- **A.** Sim;YAML contém toda a infraestrutura.
- **B.** Não;validação autenticada eexecução têm escopos adicionais.
- **C.** Sim;mesmo sem tabela de entrada.
- **D.** Não;porque YAML não pode ser usado em Git.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Distinguir parse, validate, deploy e run evita declarar testes que não ocorreram.

[Revisar o conteúdo](aulas/01-release-e-bundle.md)

</details>

## 3. Quem implanta e quem executa um Job precisam ser a mesma identidade?

- **A.** Sim;sempre a conta pessoal do autor.
- **B.** Sim;Run as é apenas uma etiqueta.
- **C.** Não;responsabilidades e privilégios podem ser separados.
- **D.** Não;porque Jobs não precisam acessar dados.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Identidade de CI e Run as têm necessidades distintas que precisam ser verificadas.

[Revisar o conteúdo](aulas/01-release-e-bundle.md)

</details>

## 4. Otarget chama-se stage. Isso obriga o modo development?

- **A.** Sim;stage é uma palavra reservada para dev.
- **B.** Sim;production só aceita o nome prod.
- **C.** Não;targets não têm configuração.
- **D.** Não;nome deambiente e modo de implantação são escolhas separadas.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Stage pode usar controles de produção para ensaiar a promoção.

[Revisar o conteúdo](aulas/01-release-e-bundle.md)

</details>

## 5. id-token:write em um workflow concede acesso Databricks automaticamente?

- **A.** Não;é necessária uma relação deconfiança e políticas compatíveis.
- **B.** Sim;qualquer token OIDC é aceito.
- **C.** Sim;dispensa configurar claims.
- **D.** Não;porque OAuth só funciona emnotebooks.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Emissão de identidade e autorização no destino precisam ser configuradas e limitadas.

[Revisar o conteúdo](aulas/02-ci-cd-e-rollback.md)

</details>

## 6. Reimplantar o commit anterior desfaz necessariamente os dados já escritos pela release defeituosa?

- **A.** Sim;todas as tabelas voltam juntas.
- **B.** Não;rollback de código e correção de dados precisam de planos próprios.
- **C.** Sim;Git armazena automaticamente os dados de produção.
- **D.** Não;porque código não pode voltar deversão.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Dados, schemas, estado streaming e recursos podem exigir tratamentos diferentes.

[Revisar o conteúdo](aulas/02-ci-cd-e-rollback.md)

</details>

## 7. Qual condição deve blo quear a promoção?

- **A.** Umcomentário ter mais de uma linha.
- **B.** Uma tabela de teste ter nome curto.
- **C.** Destino inesperado ou conciliação obrigatória reprovada.
- **D.** Oquiz estar emportuguês.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Testes e configuração efetiva são critérios de promoção, não detalhes cosméticos.

[Revisar o conteúdo](aulas/02-ci-cd-e-rollback.md)

</details>

## 8. Qual diferenciação descreve continuous delivery?

- **A.** Ausência de testes.
- **B.** Deploy manual sem histórico em qualquer etapa.
- **C.** Sinônimo de Kafka contínuo.
- **D.** Preparação automatizada com decisão de promoção para produção.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Delivery pode manter uma decisão de produção;deployment automatiza a promoção depois das verificações.

[Revisar o conteúdo](aulas/02-ci-cd-e-rollback.md)

</details>

## 9. Uma regra nova rejeita SITE por engano. Qual teste deve capturar o defeito?

- **A.** Um caso válido SITE no contrato antes da promoção.
- **B.** Somente verificar que onotebook existe.
- **C.** Contar osarquivos do Git.
- **D.** Apagar a população SITE dafixture.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

O teste deve expressar a regra de domínio, independentemente da implementação nova.

[Revisar o conteúdo](aulas/02-ci-cd-e-rollback.md)

</details>

## 10. Omanifesto local contém hash econtrato aprovado, mas deploy pendente. O que ele comprova?

- **A.** Deploy bem-sucedido em todos os ambientes.
- **B.** Aidentidade do arquivo e oensaio local, não a implantação externa.
- **C.** Todas as permissões do UC.
- **D.** Failover regional testado.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

A evidência deve declarar seu escopo sem converter uma simulação emexecução real.

[Revisar o conteúdo](aulas/01-release-e-bundle.md)

</details>
