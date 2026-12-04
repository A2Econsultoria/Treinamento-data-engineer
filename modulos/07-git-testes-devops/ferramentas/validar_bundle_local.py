"""Verificação estrutural local; não substitui a CLI nem acessa Databricks."""
from pathlib import Path
import ast
import sys


def validar(raiz):
    try:
        import yaml
    except ImportError as exc:
        raise RuntimeError("Instale PyYAML no ambiente de teste para validar YAML.") from exc
    config = yaml.safe_load((raiz / "databricks.yml").read_text())
    recurso = yaml.safe_load((raiz / "resources/varejo.yml").read_text())["resources"]
    assert set(config["targets"]) == {"dev", "stage", "prod"}
    assert config["targets"]["dev"]["default"] is True
    assert config["targets"]["dev"]["mode"] == "development"
    for target in ["stage", "prod"]:
        assert config["targets"][target]["mode"] == "production"
    pipeline = recurso["pipelines"]["varejo"]
    assert pipeline["serverless"] is True
    assert "clusters" not in pipeline
    assert {"catalogo", "schema_bronze", "schema_prata", "schema_ouro", "entrada"} <= set(pipeline["configuration"])
    assert "schema" in pipeline and "target" not in pipeline
    for biblioteca in pipeline["libraries"]:
        assert (raiz / "resources" / biblioteca["file"]["path"]).is_file()
    for task in recurso["jobs"]["verificar"]["tasks"]:
        if "notebook_task" in task:
            assert (raiz / "resources" / task["notebook_task"]["notebook_path"]).is_file()
    for fonte in (raiz / "src").rglob("*.py"):
        ast.parse(fonte.read_text(), filename=str(fonte))
    print("Estrutura local válida; autenticação, schema completo da CLI e runtime não verificados.")


if __name__ == "__main__":
    try:
        validar(Path(__file__).resolve().parents[1])
    except (AssertionError, KeyError, RuntimeError) as exc:
        print(f"Falha na validação estrutural: {exc}", file=sys.stderr)
        raise SystemExit(1)
