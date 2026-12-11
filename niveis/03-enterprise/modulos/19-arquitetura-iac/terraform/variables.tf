variable "host" {
  type        = string
  description = "URL HTTPS do workspace autorizado"
  validation {
    condition     = startswith(var.host, "https://")
    error_message = "Informe um host HTTPS válido do workspace."
  }
}
variable "catalogo" {
  type        = string
  description = "Catálogo existente no qual o principal pode criar schema"
}
variable "schema" {
  type        = string
  description = "Schema exclusivo do laboratório"
  validation {
    condition     = startswith(var.schema, "de_iac_")
    error_message = "Use um schema de laboratório com prefixo de_iac_."
  }
}
