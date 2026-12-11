# CI/CD, promoção e rollback

## Objetivo

Diferenciar verificação local, teste de integração e autorização de promoção, incluindo um plano de retorno quando a release falha.

A CI principal do curso verifica arquivos, quizzes, contratos e testes Python sem acessar a nuvem. Isso deve rodar para toda proposta de mudança. Testes Spark e de integração precisam de um ambiente compatível e dados controlados; não declare que passaram somente porque Python compilou.

Um pipeline de entrega pode ter: checagens locais → deploy dev → testes de integração → deploy stage → aceite → produção. Use environments protegidos na ferramenta de CI quando a organização exigir decisão humana. Continuous deployment automatiza essa última promoção depois dos critérios; continuous delivery conserva a decisão de promovê-la.

## Autenticação sem segredo persistente

Para um runner de CI, prefira uma identidade não humana e autenticação de curta duração compatível com a plataforma. OIDC exige configurar a relação de confiança e claims corretos; adicionar `id-token: write` a um workflow não concede automaticamente acesso ao Databricks. O exemplo externo é deliberadamente separado da CI local e só deve ser ativado depois dessa configuração.

## Rollback de código e de dados

Voltar ao commit anterior e reimplantar pode corrigir a lógica futura, mas não desfaz dados já escritos pela versão defeituosa. Um rollback precisa distinguir definição de recursos, código, schemas, dados e checkpoint. Uma mudança de schema ou de estado streaming pode tornar o retorno incompatível.

No ensaio, registre duas versões da regra: a primeira aceita APP/SITE; a segunda acidentalmente rejeita SITE. O teste de contrato deve reprovar a segunda antes da promoção. Se a regra errada já publicou ouro, corrija o código e faça um backfill controlado do intervalo afetado. Não restaure todo o cadastro sem considerar outras escritas válidas ocorridas depois.

## Critérios de interrupção

Uma release não deve seguir se os totais não conciliam, se a identidade efetiva é inesperada, se o destino aponta para outro ambiente ou se faltam evidências dos testes obrigatórios. Decidir interromper é parte do mecanismo de entrega, não um detalhe de documentação.

O laboratório local produz um manifesto de release com SHA-256 do notebook e resultado de um contrato. O bundle oferece a continuação executável no workspace. O manifesto sozinho não prova que o deploy aconteceu: acrescente IDs e resultados efetivos quando executar.

**Desafio:** faça uma PR com a regra defeituosa, observe a reprovação, corrija e descreva como trataria dados caso a falha só fosse detectada depois da publicação.

Referências: [CI/CD](https://docs.databricks.com/aws/en/dev-tools/ci-cd/) e [federação de identidade para workloads](https://docs.databricks.com/aws/en/dev-tools/auth/oauth-federation-provider).
