# Git folders, branches e revisão

Git guarda versões do código; Unity Catalog governa os dados. Versionar um notebook não versiona automaticamente os dados que ele lê. Registre também contrato de entrada, parâmetros e evidências do teste.

Um Git folder conecta o workspace a um repositório. Configure a autenticação pelo mecanismo da organização, clone para uma pasta própria e confira a branch antes de editar. Não coloque tokens em notebook, YAML ou commit.

~~~mermaid
flowchart LR
    A[Atualizar main] --> B[Criar branch]
    B --> C[Editar e testar]
    C --> D[Commit]
    D --> E[Push]
    E --> F[Pull request]
    F --> G[Revisão e CI]
    G --> H[Merge e promoção]
~~~

## Uma mudança concreta

A equipe deseja testar um limite de ALTO diferente. Crie branch feat/faixa-pedidos, ajuste a especificação do exercício e seus testes, então implemente a alteração no helper escalar e na expressão Spark. Examine o diff: ele deve mostrar regra e evidência, sem resultados enormes de notebook.

Commit registra mudanças na cópia local. Push envia commits ao remoto. Pull busca e integra alterações remotas. Clone cria a cópia inicial. Branch oferece uma linha de trabalho; PR propõe integrar commits e concentra discussão, revisão e checks.

~~~bash
git status
git switch -c feat/faixa-pedidos
git diff
git add src/varejo_devops tests
git commit -m "Testa e ajusta faixas de pedidos"
git push -u origin feat/faixa-pedidos
~~~

Esses comandos são um roteiro para o aluno, não ações executadas pelo curso. Antes de criar a branch, atualize sua branch base pelo fluxo adotado pela equipe; resolva alterações locais pendentes conscientemente. Não use reset --hard como método rotineiro de atualização.

## O que revisar no PR

O revisor confere comportamento antes/depois, limites, nulos, schema, reexecução, dependências e isolamento de ambiente. O autor fornece como testou e limitações. Code review detecta decisões de domínio que uma suíte automática pode não capturar.

Conflito ocorre quando Git não consegue combinar versões. Leia ambos os lados, produza uma versão consistente e rode os testes novamente. Resolver o marcador textual não comprova a regra correta. Pull não substitui conversa sobre duas mudanças de domínio incompatíveis.

Em produção, jobs devem usar código comprometido e uma referência deliberada no provedor Git ou o artefato implantado pelo bundle. Trocar a branch de uma pasta pessoal não deve definir silenciosamente qual código o consumidor recebeu.

**Exercício:** descreva no PR por que o pedido exatamente no limite muda de classe e inclua um teste que falharia na versão anterior.
