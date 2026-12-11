# Rede e modelo de ameaças

## Objetivo

Explicar por onde um dado e uma credencial trafegam, quais dependências precisam de conectividade e como testar o caminho sem abrir acesso amplo.

Um diagrama deve separar usuário, runner, control plane, compute, armazenamento, banco e serviços externos. Identifique chamadas de entrada e saída, resolução DNS, TLS, portas e rota. Um endpoint acessível pelo navegador pode não ser acessível pelo compute; o inverso também é possível.

Serverless e compute clássico têm modelos de conectividade diferentes. Private endpoints e controles de saída dependem de cloud, região, edição e configuração. Não presuma que uma regra usada em uma VPC se aplica ao ambiente serverless sem ajustes.

## Modelo de ameaças aplicado

Para cada fluxo, registre: ativo, ator, fronteira de confiança, ameaça, controle, teste e responsável. Exemplos: roubo de credencial de CI; extração de bronze sensível; token enviado a host arbitrário de paginação; acesso direto ao bucket sem UC; notebook alterado para usar outro destino.

A mitigação precisa ser testável. “Usamos OAuth” não responde se o principal tem privilégios excessivos. “Temos rede privada” não responde se um usuário pode exportar o resultado autorizado para um destino indevido. Combine identidade, políticas de dados, rede e auditoria.

## Testes de conectividade

Comece com uma origem de teste. Verifique DNS e TLS, autenticação e uma consulta mínima. Diferencie timeout, falha de certificado, credencial inválida e falta de autorização; cada uma exige uma correção distinta. Não use desabilitação de verificação TLS como atalho permanente.

Registre somente host lógico e resultado do teste, sem senhas ou tokens. Regras de firewall e egress devem limitar o destino necessário, e não liberar toda internet para fazer o laboratório passar.

## Exercício

O runner de CI tem permissão de deploy, mas o Job não consegue ler Postgre SQL. Desenhe três hipóteses independentes: identidade de banco errada, rota do compute inexistente e driver incompatível. Defina um teste pequeno para cada uma e a evidência que as distingue.

O laboratório fornece um template de threat model e uma matriz de autorização executável localmente. A extensão de rede exige recursos reais e deve ser realizada com a equipe responsável pela infraestrutura. Não há criação automática de VPC, regras públicas ou credenciais neste curso.

**Aceite:** nenhum fluxo sem dono/controle/teste, ao menos uma negação demonstrada e um procedimento de rotação/revogação. O desenho só é considerado validado quando os testes correspondentes forem executados.

Referências: [segurança de rede](https://docs.databricks.com/aws/en/security/network/) e [conectividade serverless](https://docs.databricks.com/aws/en/security/network/serverless-network-security/).
