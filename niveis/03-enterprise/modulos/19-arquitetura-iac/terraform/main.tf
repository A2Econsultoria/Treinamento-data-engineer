resource "databricks_schema" "laboratorio" {
  catalog_name = var.catalogo
  name         = var.schema
  comment      = "Schema do ensaio IaC da formação"
  lifecycle {
    prevent_destroy = true
  }
}
output "schema_completo" {
  value = "${var.catalogo}.${databricks_schema.laboratorio.name}"
}
