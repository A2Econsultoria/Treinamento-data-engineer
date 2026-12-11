# Manutenção e validação

## Verificação local

```bash
python3 scripts/gerar_dados.py
python3 scripts/quiz.py --gerar-markdown
python3 scripts/verificar.py
python3 -m unittest discover -s tests -v
```

O gerador recria os arquivos fictícios de forma determinística. O manifesto guarda contagens, tamanhos e checksums. Os quizzes Markdown são derivados dos JSONs; edite a fonte JSON e gere novamente. O verificador percorre Python, links locais, magics `%run`, dados e referências dos quizzes.

O workflow principal executa verificações locais sem credenciais e sem realizar deploy. Os testes e o workflow de exemplo do módulo07 têm seu próprio escopo documentado. Um teste de sintaxe não conhece tipos Spark, permissões ou o engine SQL.

O catálogo `curso.json` agora inclui os três níveis. `quiz.py --nivel 2 --listar` filtra os módulos profissionais. A descoberta de quizzes, a geração de Markdown e o verificador seguem esse catálogo. Testes de regressão preservam os nove caminhos do nível 1.

Os testes avançados executam sete soluções locais sem nuvem e verificam contratos, replay, tombstones, paginação, SLO, custos, autorização e manifesto de backfill. Os demais notebooks, integrações, bundles e Terraform seguem a [matriz de ambientes](ambientes-avancados.md). A execução dessas ferramentas em produção não faz parte da CI deste repositório.

## Execução no Databricks

Para uma revisão de runtime, use um catálogo de desenvolvimento e um prefixo novo. Registre versão/edição do ambiente e a identidade de execução.

Confira também as cotas do workspace. Uma requisição de atualização aceita pela API ainda pode falhar por limite de pipelines ativas. Execute e aguarde uma pipeline por vez quando houver essa restrição; uma falha de cota não comprova o comportamento de uma expectation. Prepare as fixtures antes de iniciar os Jobs de contrato.

1. Execute o setup com apenas lote00 e confira os quatro schemas e o volume.
2. Faça as soluções00–03, observando as origens isoladas e os incrementos documentados.
3. Crie a variante SQL de04 e, em seguida, a variante Python, sem gravar nos mesmos destinos simultaneamente. Confira100→120 pedidos e190→227 eventos.
4. Teste qualidade/quarentena e falha controlada de05. Confira cadastro SCD1 com10 clientes ativos e os intervalos SCD2.
5. Crie os Jobs de06, parâmetros, condições e loop; provoque/repare a falha e confirme tabelas.
6. Execute testes Spark e integração de07. Antes de um deploy de bundle, autentique em ambiente autorizado, preencha variáveis e valide os caminhos/targets.
7. Execute o projeto08, reconciliando contagens, receita e reexecução. Confira os efeitos de fontes já entregues.
8. Pare os gatilhos e remova recursos do laboratório.

Nos níveis 2 e 3, siga a [matriz de ambientes](ambientes-avancados.md). Registre separadamente as execuções Spark/SQL, os ensaios com fixtures e as integrações externas. A aprovação do backfill não comprova recuperação regional, e um teste com a identidade atual não substitui o teste com uma segunda identidade.

Use os resultados efetivos para atualizar as instruções. Não marque um recurso como testado apenas porque seu YAML foi parseado ou seu Python passou em AST.

O [relatório de 11/12/2026](validacao-databricks-2026-12-11.md) registra a execução dos três níveis no ambiente disponível, as correções e os critérios externos pendentes.

## Publicação no GitHub

Publique a pasta deste projeto como raiz do repositório. Os materiais originais da Academy ficam fora dela. Confira o escopo da autorização do mantenedor e preserve as atribuições pertinentes. Não inclua tokens, pastas de configuração Databricks ou resultados pessoais de quiz.

Escolha o nome/conta de destino, crie o repositório e configure o remoto. O nome local sugerido é `engenharia-dados-databricks`. A criação local desta edição não publica arquivos automaticamente.
