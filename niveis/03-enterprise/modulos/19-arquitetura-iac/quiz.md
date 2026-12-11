# Quiz — Arquitetura e infraestrutura como código

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. Qual problema surge quando bundle e Terraform administram o mesmo recurso sem ownership definido?

- **A.** Configurações concorrentes podem desfazer mudanças uma da outra.
- **B.** Toda leitura será sempre mais barata.
- **C.** Os dois formatos viram automaticamente um estado único.
- **D.** Nenhuma ferramenta pode mais validar texto.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Defina responsabilidades e um mecanismo de controle por recurso.

[Revisar o conteúdo](aulas/01-arquitetura-e-terraform.md)

</details>

## 2. O que o estado Terraform relaciona?

- **A.** Somente perguntas do quiz.
- **B.** Objetos declarados e recursos existentes administrados.
- **C.** A senha de todos os usuários por definição.
- **D.** Todos os dados de negócio como backup completo.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Estado é parte crítica da administração de infraestrutura; precisa de proteção e consistência.

[Revisar o conteúdo](aulas/01-arquitetura-e-terraform.md)

</details>

## 3. Um recurso foi alterado manualmente fora do código. Como investigar?

- **A.** Aplicar qualquer mudança sem olhar.
- **B.** Ignorar até produção falhar.
- **C.** Executar um plan autorizado e reconciliar o drift com decisão registrada.
- **D.** Apagar o estado para esconder a divergência.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Uma alteração emergencial deve ser integrada à gestão declarativa para evitar efeitos posteriores inesperados.

[Revisar o conteúdo](aulas/02-estado-drift-e-promocao.md)

</details>

## 4. terraform import prova que a configuração e o ownership estão corretos?

- **A.** Sim; toda importação valida o domínio.
- **B.** Sim; dispensa conhecer outros estados.
- **C.** Não; porque recursos existentes nunca podem ser importados.
- **D.** Não; definição e responsabilidade ainda precisam ser revisadas.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Importar associa recurso e estado; não resolve sozinho governança ou exatidão da configuração.

[Revisar o conteúdo](aulas/02-estado-drift-e-promocao.md)

</details>

## 5. Um plan de dev comprova o efeito do apply em prod?

- **A.** Não; destinos, recursos, políticas e permissões podem diferir.
- **B.** Sim; qualquer ambiente é idêntico.
- **C.** Sim; se os arquivos têm o mesmo nome.
- **D.** Não; porque produção nunca pode ser planejada.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Faça e revise o plano efetivo do ambiente de destino com uma revisão de código definida.

[Revisar o conteúdo](aulas/02-estado-drift-e-promocao.md)

</details>

## 6. Qual artefato exige proteção especial e não deve ser publicado indiscriminadamente?

- **A.** Um README com nomes fictícios.
- **B.** Estado/plan e variáveis que possam conter dados sensíveis.
- **C.** Um quiz sem credenciais.
- **D.** Um diagrama próprio sem dados internos.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Mascaramento na interface não torna todo arquivo de estado ou plano seguro para distribuição.

[Revisar o conteúdo](aulas/01-arquitetura-e-terraform.md)

</details>

## 7. prevent_destroy é uma proteção absoluta contra qualquer exclusão?

- **A.** Sim; blo queia todo usuário em qualquer sistema.
- **B.** Sim; mantém cópia eterna dos dados.
- **C.** Não; é um guardrail do ciclo Terraform e não substitui governança completa.
- **D.** Não; porque só funciona em arquivos CSV.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Outras configurações/operações e caminhos administrativos ainda precisam de controle.

[Revisar o conteúdo](aulas/02-estado-drift-e-promocao.md)

</details>

## 8. O teste local detecta dois ambientes no mesmo host/catálogo/schema. O que isso sugere?

- **A.** Uma otimização obrigatória.
- **B.** Uma evidência de DR regional bem-sucedido.
- **C.** Um erro que se resolve apagando os contratos.
- **D.** Uma colisão de destino que pode violar o isolamento pretendido.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Os identificadores resolvidos ajudam a detectar ambientes disputando o mesmo recurso.

[Revisar o conteúdo](aulas/01-arquitetura-e-terraform.md)

</details>

## 9. O que torna um ADR útil?

- **A.** Contexto, alternativas, decisão, consequências, verificação e condição de revisão.
- **B.** Apenas uma sigla sem descrição.
- **C.** Um desenho sem responsáveis nem hipótese.
- **D.** Uma promessa de que nada mudará.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Decisões precisam ser justificadas e revisáveis diante de mudanças de requisitos ou métricas.

[Revisar o conteúdo](aulas/01-arquitetura-e-terraform.md)

</details>

## 10. Um parser local de HCL prova que o provider e o workspace aceitarão a mudança?

- **A.** Sim; sintaxe é equivalente a apply.
- **B.** Não; init/validate/plan e execução têm escopos adicionais.
- **C.** Sim; rede e identidade são irrelevantes.
- **D.** Não; porque Terraform não usa providers.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Declare exatamente qual verificação ocorreu e quais dependências continuam pendentes.

[Revisar o conteúdo](aulas/01-arquitetura-e-terraform.md)

</details>
