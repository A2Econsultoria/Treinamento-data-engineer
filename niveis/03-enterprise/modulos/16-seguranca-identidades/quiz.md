# Quiz — Segurança, identidades e rede

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. Qual diferença há entre autenticação e autorização?

- **A.** Uma identifica o ator; a outra determina as ações/recursos permitidos.
- **B.** São sinônimos de rede privada.
- **C.** Autenticação concede todos os privilégios.
- **D.** Autorização substitui TLS.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Uma credencial válida não significa acesso irrestrito aos dados.

[Revisar o conteúdo](aulas/01-identidade-e-segredos.md)

</details>

## 2. Qual desenho é apropriado para uma equipe de produção?

- **A.** Todos usam indefinidamente o token pessoal do autor.
- **B.** Identidades de deploy e execução com privilégios específicos e verificáveis.
- **C.** Run as é sempre ignorado.
- **D.** Identidades não humanas dispensam revisão.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Separar responsabilidades reduz dependência de uma conta pessoal e limita o alcance de cada identidade.

[Revisar o conteúdo](aulas/01-identidade-e-segredos.md)

</details>

## 3. Qual informação não deve ser publicada na evidência de laboratório?

- **A.** O número de casos de teste.
- **B.** A regra de contrato sem dados pessoais.
- **C.** O valor de token, senha ou cabeçalho Authorization.
- **D.** Um diagrama com nomes fictícios.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Evidências podem demonstrar resultado sem expor credenciais.

[Revisar o conteúdo](aulas/01-identidade-e-segredos.md)

</details>

## 4. A redação automática de saída garante que qualquer transformação/envio de um segredo será impedido?

- **A.** Sim; é um limite absoluto contra qualquer uso.
- **B.** Sim; inclusive se o código enviar o segredo a outro host.
- **C.** Não; porque secrets nunca podem ser usados.
- **D.** Não; o código e os destinos também precisam de controles.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Mascaramento de saída não substitui controle do código, privilégios e egress.

[Revisar o conteúdo](aulas/01-identidade-e-segredos.md)

</details>

## 5. Após rotacionar a senha de uma origem, o que deve ser testado?

- **A.** Se os consumidores retomam com a nova credencial e a antiga foi revogada.
- **B.** Somente se o nome da tabela mudou.
- **C.** Nada; toda conexão atualiza a senha automaticamente.
- **D.** Apenas o número de branches.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Processos/conexões podem precisar de renovação ou reinício para adotar a credencial nova.

[Revisar o conteúdo](aulas/01-identidade-e-segredos.md)

</details>

## 6. Um grupo desconhecido solicita uma ação não prevista. Qual comportamento do modelo didático é adequado?

- **A.** Conceder escrita em bronze.
- **B.** Negar por padrão.
- **C.** Assumir que é administrador.
- **D.** Permitir se a palavra ouro aparecer no nome.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

O modelo usa permissões explícitas; ausência de regra não deve se tornar concessão.

[Revisar o conteúdo](aulas/01-identidade-e-segredos.md)

</details>

## 7. O navegador acessa uma API. Isso prova que o compute consegue acessá-la?

- **A.** Sim; todo tráfego segue a mesma rede.
- **B.** Sim; o browser configura o cluster automaticamente.
- **C.** Não; identidade, DNS, rota e controles podem ser diferentes.
- **D.** Não; porque API s só aceitam SQL.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Teste o caminho a partir do ambiente que realmente executará a integração.

[Revisar o conteúdo](aulas/02-rede-e-modelo-de-ameacas.md)

</details>

## 8. Como distinguir uma falha de rede de uma falta de autorização?

- **A.** Aumentar sempre o timeout até funcionar.
- **B.** Desabilitar TLS permanentemente.
- **C.** Tornar todas as portas públicas.
- **D.** Usar testes separados de DNS/TLS/conectividade e de autenticação/privilégios.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

Falhas em camadas diferentes pedem correções diferentes; o diagnóstico deve preservar os controles.

[Revisar o conteúdo](aulas/02-rede-e-modelo-de-ameacas.md)

</details>

## 9. Qual campo torna uma ameaça operacionalmente tratável?

- **A.** Controle, teste verificável e responsável.
- **B.** Somente uma descrição genérica sem dono.
- **C.** A quantidade de cores no desenho.
- **D.** Um link sem relação com o recurso.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Um modelo de ameaças útil conecta risco a uma ação verificável e a um owner.

[Revisar o conteúdo](aulas/02-rede-e-modelo-de-ameacas.md)

</details>

## 10. Rede privada resolve sozinha todos os riscos de acesso a dados?

- **A.** Sim; qualquer usuário interno deve ver tudo.
- **B.** Não; combine identidade, políticas, egress, auditoria e controles de uso.
- **C.** Sim; dispensa permissões de tabela.
- **D.** Sim; protege qualquer token publicado.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Conectividade é uma camada de proteção, não uma autorização universal.

[Revisar o conteúdo](aulas/02-rede-e-modelo-de-ameacas.md)

</details>
