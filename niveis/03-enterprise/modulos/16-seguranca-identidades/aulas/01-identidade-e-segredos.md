# Identidade de deploy, execução e consumo

## Objetivo

Desenhar uma cadeia de confiança verificável para CI, Jobs e consumidores, sem depender da conta pessoal de quem criou o projeto.

Uma pessoa pode desenvolver, um principal de CI pode implantar e outro principal pode executar o Job. Separe essas responsabilidades e os privilégios necessários. O token usado para autenticar uma ação não define sozinho que recursos a identidade pode acessar: autenticação e autorização são etapas diferentes.

OAuth M2M usa uma identidade de aplicação para automação. Federação de identidade permite trocar uma identidade externa confiável por acesso de curta duração em cenários compatíveis. Configure trust, audience, subject e políticas segundo o ambiente. Não copie um exemplo de claims sem verificar a origem do token e a fronteira de autorização.

## Segredos

Use um mecanismo autorizado de secrets para credenciais de fontes. O segredo não deve aparecer em arquivo, argumento de shell salvo, saída de notebook ou relatório de teste. Redação de saída ajuda, mas não é uma garantia absoluta contra qualquer exposição: código que transforma ou envia o valor pode contornar expectativas.

Rotacione credenciais e teste a retomada de conexões. Um processo que lê a senha apenas no início pode precisar ser reiniciado para adotar a nova credencial. Defina responsável e prazo de revogação quando uma identidade deixa de ser necessária.

## Menor privilégio

No laboratório local, uma matriz define ações sobre bronze e ouro. Um teste confirma que analista lê ouro, mas não grava bronze. Um grupo desconhecido deve ser negado. Esse modelo testa o raciocínio e o contrato da matriz; não reproduz o avaliador UC. O aceite enterprise exige repetir os casos com identidades reais autorizadas e registrar grants efetivos.

```mermaid
flowchart LR
    G[Runner CI: identidade curta] --> D[Implantar recursos]
    R[Principal Run as] --> J[Executar Job]
    J --> T[Tabelas autorizadas]
    U[Grupo consumidor] --> O[Ouro com políticas]
```

Uma identidade que implanta não deve receber acesso irrestrito a todos os dados por conveniência. Por outro lado, a definição do Job precisa de uma identidade que possa realmente executá-lo e acessar suas dependências. Teste a diferença entre “deploy funcionou” e “run funcionou”.

**Entrega:** mapa de identidades, operações, recursos, origem de autenticação, duração e processo de revogação. Prove pelo menos um caso de negação. Nunca inclua o valor de um segredo na evidência pública.

Referências: [service principals](https://docs.databricks.com/aws/en/admin/users-groups/service-principals), [OAuth](https://docs.databricks.com/aws/en/dev-tools/auth/oauth-m2m) e [secrets](https://docs.databricks.com/aws/en/security/secrets/).
