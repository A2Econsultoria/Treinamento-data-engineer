# CI/CD e ambientes

DevOps aproxima desenvolvimento e operação por responsabilidade compartilhada e retorno rápido. Um ciclo útil inclui planejar, programar, construir, testar, liberar, implantar, operar e observar. A observação realimenta o planejamento.

CI integra mudanças frequentemente e roda verificações repetíveis. Continuous delivery mantém uma versão pronta para implantação, com uma decisão de liberação. Continuous deployment promove automaticamente quando os critérios são satisfeitos. Não use os termos como sinônimos.

~~~mermaid
flowchart LR
    A[Commit] --> B[Unidade e lint]
    B --> C[Integração dev]
    C --> D[Validação stage]
    D --> E{Liberação}
    E --> F[Produção]
    F --> G[Monitorar e corrigir]
~~~

## Separar ambientes

| Ambiente | Finalidade | Dados |
|---|---|---|
| dev | Editar e testar rapidamente | Amostra sintética pequena |
| stage | Validar integração e permissões | Cenário representativo |
| prod | Operar contrato publicado | Dados e governança aprovados |

Use catálogos ou schemas diferentes; nomes diferentes de job não isolam tabelas se o código ainda aponta ao mesmo destino. O exemplo usa schemas de ambiente separados e tabelas devops_*. A entrada é comum e sintética para tornar o exercício reproduzível. Em implantação real, promova código mantendo parâmetros e dados específicos de cada ambiente.

Mascaramento de dados pessoais reduz exposição em testes; não coloque dados reais de clientes num repositório para reproduzir um bug. Uma amostra maior em stage melhora cobertura de volume, mas ainda exige cenários de fronteira e falha.

## Critérios de promoção

Testes unitários aprovados, configuração revisada, integração conciliada, permissões verificadas e plano de recuperação tornam uma versão avaliável. Guarde commit, target, parâmetros, resultados e observações. A identidade de implantação pode diferir da identidade de execução; ambas precisam de acesso adequado.

Uma alteração de regra e uma alteração de volume não deveriam ser avaliadas ao mesmo tempo sem saber o efeito de cada uma. Compare cenários controlados. Em produção, valide invariantes e métricas esperadas; uma contagem fixa de 100 só faz sentido para o fixture de teste.

## CI deste repositório

O exemplo GitHub Actions roda testes Python e validações estruturais sem conexão externa ao Databricks. Ele não comprova execução Spark, permissões ou schema de API da CLI. Um pipeline corporativo pode acrescentar essas etapas com autenticação gerenciada e ambientes protegidos, depois de definir sua política de implantação.

**Discussão:** qual aprovação humana agrega valor para uma alteração de nome de coluna usada pelo dashboard? Como detectar o impacto antes de liberar?
