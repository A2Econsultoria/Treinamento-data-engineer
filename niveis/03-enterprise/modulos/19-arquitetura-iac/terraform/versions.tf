terraform {
  required_version = ">= 1.6.0, < 2.0.0"
  required_providers {
    databricks = {
      source  = "databricks/databricks"
      version = ">= 1.60.0, < 2.0.0"
    }
  }
}
# O aluno resolve e revisa a versão/provider lock no seu ambiente.
# Backend e locking devem ser configurados antes do uso em equipe.
provider "databricks" {
  host = var.host
  # A autenticação vem de OAuth/perfil/ambiente autorizados, nunca de token no HCL.
}
