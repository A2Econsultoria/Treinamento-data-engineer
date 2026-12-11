# Estado, drift e promoção de infraestrutura

## Objetivo

Operar mudanças de configuração sem perder a correspondência entre código, estado e recurso real.

O estado Terraform relaciona objetos declarados com recursos existentes. Um backend remoto protegido, controle de acesso, versionamento e blo queio ajudam a evitar concorrência e perda. O mecanismo de locking depende do backend escolhido; não assuma que qualquer armazenamento fornece a mesma proteção.

Drift ocorre quando o recurso real diverge do que o código/estado esperam. Uma correção manual emergencial pode ser necessária, mas deve ser registrada e reconciliada. Caso contrário, o próximo apply pode desfazer a mitigação ou produzir uma mudança inesperada.

## Import e ownership

Antes de administrar um recurso existente, identifique quem já o mantém. Importar não significa que a definição declarada está correta nem transfere automaticamente responsabilidade organizacional. Evite dois estados distintos administrando o mesmo objeto.

Separar ambientes exige estado, parâmetros e permissões apropriados. Reutilizar um arquivo com nomes diferentes pode funcionar, mas a identidade ainda precisa estar limitada ao destino certo. Compare host, catálogo e schema no plano resolvido.

## Promoção

Promova uma revisão testada e faça plan por ambiente. Um plan de dev não é prova do resultado em produção, onde recursos, políticas e permissões podem ser diferentes. Aprovações devem referenciar o plano efetivo e uma versão de código definida.

Para reduzir risco de destruição acidental, o template usa `prevent_destroy` no schema de laboratório. Esse guardrail não é um controle universal: mudanças na configuração ou operações fora do Terraform ainda precisam de governança. O procedimento de limpeza do exercício deve ser deliberado e revisado; não remova a proteção automaticamente num comando de conveniência.

## Exercício de drift

Em um ambiente de teste, altere apenas o comentário do schema pela interface, execute um plan e identifique a divergência. Decida se o código deve recuperar o valor anterior ou incorporar a mudança. Mostre o diff e o motivo. Não faça esse exercício em um recurso compartilhado sem ser seu responsável.

O laboratório Python confere consistência do inventário de ambientes e detecta dois ambientes que apontam para o mesmo destino. A extensão Terraform realiza o ensaio de drift com recursos reais, seguindo o roteiro da primeira aula.

**Aceite:** recurso com owner único, estado protegido, destino distinto por ambiente, plano revisado e drift reconciliado. Um parse de HCL ou um teste de texto não satisfaz todo esse aceite.

Referências: [estado Terraform](https://developer.hashicorp.com/terraform/language/state) e [backend](https://developer.hashicorp.com/terraform/language/backend).
