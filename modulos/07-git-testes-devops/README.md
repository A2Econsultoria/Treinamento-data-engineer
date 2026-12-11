# 07 — Git, testes e DevOps para engenharia de dados

O varejo muda a regra de classificação de pedidos. A equipe precisa comprovar o efeito, revisar a alteração e promover o mesmo código entre ambientes. Este módulo conecta modularização PySpark, testes, Git e implantação como configuração.

**Resultados:** criar funções reutilizáveis; testar limites, schemas e DataFrames; validar um pipeline integrado; trabalhar com Git folders e PR; distinguir CI, continuous delivery e continuous deployment; entender REST, CLI, SDK e Declarative Automation Bundles.

| Ordem | Aula | Aplicação |
|---|---|---|
| 1 | [Código modular e contratos](aulas/01-codigo-modular.md) | Separar transformações de I/O |
| 2 | [Testes unitários e integração](aulas/02-testes-unitarios-integracao.md) | Fixtures, assertDataFrameEqual e expectations |
| 3 | [Git e colaboração](aulas/03-git-e-colaboracao.md) | Clone → branch → PR → revisão |
| 4 | [CI/CD e ambientes](aulas/04-ci-cd-e-ambientes.md) | Evidências e promoção |
| 5 | [APIs, bundles e automação](aulas/05-apis-bundles-automacao.md) | YAML dev/stage/prod e CI local |

Reserve 3–4 horas. Comece pelos [laboratórios](labs/README.md), consulte solucoes/ após tentar e responda quiz.json.

## Arquivos executáveis

src/varejo_devops contém regras Python sem dependência externa e transformações PySpark. tests/unit valida regras com unittest ou pytest; tests/spark contém fixture e testes reais de DataFrame/schema, exigindo PySpark e Java ou ambiente Databricks compatível. src/pipeline.py e src/verificar_resultado.py são fontes Databricks para integração; não execute pipeline.py como script Python comum.

No terminal, a partir deste módulo:

~~~bash
PYTHONPATH=src python3 -m unittest discover -s tests/unit -v
# Opcional, em ambiente virtual que você preparar:
python3 -m pip install -r requirements-dev.txt
python3 -m pytest tests/unit -q
python3 -m pytest tests/spark -q
python3 ferramentas/validar_bundle_local.py
~~~

Os comandos de instalação são instruções ao aluno; não foram executados na preparação do curso. Não há dependência de Spark nos testes unitários Python. Os testes Spark validam valores, tipos e bordas; eles não foram considerados executados quando as dependências não estão disponíveis.

No Databricks, use a [solução de testes](solucoes/01_modularizar_e_testar.py) com `testar_spark=true` e pytest nas dependências do ambiente. Ela desativa a escrita de bytecode antes de chamar `pytest.main` e passa `-p no:cacheprovider`. Desativar somente o cache do pytest não impede a criação de `__pycache__`, incompatível com Workspace Files. Um retorno diferente de zero faz o notebook falhar. Veja também o [exemplo oficial de execução de testes](https://docs.databricks.com/aws/en/dev-tools/ci-cd/azure-devops), que desativa a escrita de bytecode no runner.

## Bundle e CI

databricks.yml e resources/varejo.yml formam um exemplo com targets dev, stage e prod. O catálogo usa placeholder SEU_CATALOGO e a entrada aponta para o volume sintético do setup. Configure catálogo, entrada, identidade e permissões antes de validar com a CLI em um workspace. Os targets usam schemas devops distintos por ambiente.

O workflow em exemplos-ci/validacao-local.yml é um exemplo inativo nesta pasta. Para adotá-lo, copie-o para .github/workflows/ na raiz do repositório e confira os caminhos. Ele executa testes e validação estrutural local; não usa secrets, não autentica no Databricks e não faz deploy.

A verificação local do YAML não substitui databricks bundle validate nem uma execução do pipeline. O [relatório de runtime](../../docs/validacao-databricks-2026-12-11.md) registra o deploy e a integração de desenvolvimento executados nesta revisão; a CI local continua sem deploy.

Fontes técnicas: [testes PySpark](https://spark.apache.org/docs/latest/api/python/getting_started/testing_pyspark.html), [recursos de bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/resources), [modos de implantação](https://docs.databricks.com/aws/en/dev-tools/bundles/deployment-modes). Consulta em 03/12/2026.

Adaptado de materiais da Databricks Academy. © 2026 Databricks, Inc. Todos os direitos reservados. Adaptação em português autorizada conforme declaração do mantenedor.
