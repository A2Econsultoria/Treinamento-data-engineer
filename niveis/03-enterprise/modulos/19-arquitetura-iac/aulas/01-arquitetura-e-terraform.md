# Arquitetura e responsabilidade dos recursos

## Objetivo

Separar recursos de plataforma e de aplicação e representar uma mudança de infraestrutura por um plano revisável.

Uma arquitetura deve declarar fronteiras de domínio, ambiente, identidade e rede. Separe requisitos de negócio de decisões de implementação. Dois workspaces podem aumentar isolamento, mas também acrescentam administração e custo. Um único workspace com catálogos distintos tem outras propriedades. Justifique a escolha pelo risco e operação, não pelo desenho mais sofisticado.

Bundles são úteis para recursos da aplicação, como Jobs e pipelines. Terraform pode administrar recursos de plataforma conforme o provider, incluindo schemas e permissões. Defina um dono por recurso: não deixe bundle e Terraform disputarem a mesma configuração sem uma estratégia de ownership.

## Template do laboratório

O exemplo Terraform administra apenas um schema de laboratório em um catálogo existente. Ele não cria conta, metastore, VPC nem usuário. Host e autenticação vêm da configuração autorizada do ambiente; não existe token no HCL.

```hcl
resource "databricks_schema" "laboratorio" {
  catalog_name = var.catalogo
  name         = var.schema
  comment      = "Schema do ensaio IaC da formação"
}
```

O provider precisa ser resolvido e inicializado para `terraform validate`. A CLI Terraform não é uma dependência dos testes Python principais. A verificação local do curso confere arquivos e placeholders; ela não comprova que o provider aceitou o plano.

## Plano antes de apply

Execute `terraform fmt -check`, `terraform init -backend=false` e `terraform validate` em uma cópia de laboratório com ferramentas e rede apropriadas. Para um plano real, configure backend, identidade, variáveis e destino autorizados. Revise o plano antes de executar apply.

Um plano pode conter valores sensíveis mesmo se a saída resumida os mascara. Proteja os arquivos de estado e plano. Não publique `terraform.tfstate`, `.tfvars` de credenciais nem caches de provider. O repositório inclui regras de ignore para esses artefatos.

## Decisões de arquitetura

Documente por ADR: contexto, alternativas, decisão, consequências, verificação e condição de revisão. Exemplos: catálogo por ambiente; política de egress; identidade Run as; estratégia de recuperação; formato Delta/Iceberg para interoperabilidade. A decisão não é imutável: estabeleça quais métricas ou requisitos justificam revisá-la.

**Entrega:** um ADR, inventário com owner e plano do schema de laboratório. Se não houver Terraform/credenciais, entregue a análise e marque validate/plan/apply como não executados. Não substitua um plano real por um arquivo de texto com “sucesso”.

Referências: [provider Terraform Databricks](https://docs.databricks.com/aws/en/dev-tools/terraform/) e [schema resource](https://registry.terraform.io/providers/databricks/databricks/latest/docs/resources/schema).
