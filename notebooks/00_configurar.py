# Databricks notebook source
# MAGIC %md
# MAGIC # Configurar o laboratório
# MAGIC Execute este notebook no Databricks com compute Serverless. Use um catálogo
# MAGIC existente no qual você possa criar schemas e volumes. A pasta completa do
# MAGIC repositório deve estar no Workspace ou em uma Git folder, incluindo `dados/`.
# MAGIC As tabelas são criadas nos módulos; este setup prepara schemas e os lotes iniciais.

# COMMAND ----------
import re
import shutil
from pathlib import Path

dbutils.widgets.text("catalogo", "workspace", "Catálogo existente")
dbutils.widgets.text("prefixo", "de_curso", "Prefixo dos schemas")
my_catalog = dbutils.widgets.get("catalogo").strip()
prefixo = dbutils.widgets.get("prefixo").strip()
if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", prefixo):
    raise ValueError("Use apenas letras, números e _ no prefixo; comece com letra ou _.")
if not my_catalog:
    raise ValueError("Preencha o catálogo existente no widget catalogo.")

def qi(nome):
    """Protege um identificador SQL. Valores e identificadores são coisas diferentes."""
    return "`" + str(nome).replace("`", "``") + "`"

schema_bronze = f"{prefixo}_bronze"
schema_prata = f"{prefixo}_prata"
schema_ouro = f"{prefixo}_ouro"
schema_labs = f"{prefixo}_labs"
spark.sql(f"USE CATALOG {qi(my_catalog)}")
spark.sql("SET TIME ZONE 'UTC'")
for schema in [schema_bronze, schema_prata, schema_ouro, schema_labs]:
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {qi(my_catalog)}.{qi(schema)}")
spark.sql(f"USE SCHEMA {qi(schema_labs)}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {qi(my_catalog)}.{qi(schema_bronze)}.entrada")
volume_path = f"/Volumes/{my_catalog}/{schema_bronze}/entrada"

# COMMAND ----------
def localizar_curso():
    for origem in [Path.cwd(), *Path.cwd().parents]:
        if (origem / "dados" / "lotes" / "manifesto.json").is_file():
            return origem
    try:
        contexto = dbutils.notebook.entry_point.getDbutils().notebook().getContext()
        caminho = Path("/Workspace" + contexto.notebookPath().get()).parent
        for origem in [caminho, *caminho.parents]:
            if (origem / "dados" / "lotes" / "manifesto.json").is_file():
                return origem
    except Exception:
        pass
    raise FileNotFoundError("Clone/importe o repositório completo: dados/lotes/manifesto.json não foi encontrado.")

curso_root = localizar_curso()

def copiar_lote(numero, grupos=None):
    """Copia um lote uma única vez. Não sobrescreve arquivos já entregues."""
    if grupos is None:
        grupos = ["pedidos", "clientes", "status", "csv", "eventos", "funcionarios"]
    copiados = []
    for grupo in grupos:
        if grupo not in {"pedidos", "clientes", "status", "csv", "eventos", "funcionarios"}:
            raise ValueError(f"Grupo desconhecido: {grupo}")
        for origem in sorted((curso_root / "dados" / "lotes" / grupo).glob(f"{numero:02d}.*")):
            destino = Path(volume_path) / grupo / origem.name
            destino.parent.mkdir(parents=True, exist_ok=True)
            if not destino.exists():
                shutil.copyfile(origem, destino)
                copiados.append(str(destino))
    print(f"Lote {numero:02d}: {len(copiados)} novo(s) arquivo(s).")
    return copiados

def listar_arquivos(grupo=""):
    return dbutils.fs.ls(f"{volume_path}/{grupo}")

copiar_lote(0)
xml_destino = Path(volume_path) / "xml" / "livros.xml"
xml_destino.parent.mkdir(parents=True, exist_ok=True)
if not xml_destino.exists():
    shutil.copyfile(curso_root / "dados" / "lotes" / "xml" / "livros.xml", xml_destino)

# COMMAND ----------
print(f"Catálogo: {my_catalog}")
print(f"Schemas: {schema_bronze}, {schema_prata}, {schema_ouro}, {schema_labs}")
print(f"Entrada: {volume_path}")
print(f"Fontes locais: {curso_root}")
print("Configuração concluída. Reexecutar preserva os arquivos e tabelas existentes.")
