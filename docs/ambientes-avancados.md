# Ambientes dos níveis 2 e 3

A trilha tem três modos de prática. **Local** executa regras e ensaios determinísticos com Python padrão. **Workspace** executa Spark/SQL no Databricks. **Integração externa** depende de banco, broker, identidades, rede ou infraestrutura autorizados. Cada resultado deve declarar em qual modo foi obtido.

## Matriz de execução

| Módulo | Laboratório principal | Extensão e requisitos |
|---|---|---|
|09 Performance|Notebook Databricks, UC e compute|Liquid clustering depende de runtime/formato suportados; perfis/UI variam por compute|
|10 Streaming|Notebook com Structured Streaming, watermark e foreachBatch|Kafka de teste com TLS/SASL, secrets, rede e retenção configurados|
|11 Integrações|Script Python local com transporte paginado determinístico|Cliente HTTPS e notebook PostgreSQL JDBC executáveis após configurar endpoint/driver/secrets/rede|
|12 Contratos/CDF|Notebook Delta; CDF configurado antes das mudanças|Requisitos de CDF automático/legado variam por formato/runtime; join histórico é desafio de modelagem|
|13 Deploy|Script Python de manifesto de release|CLI, OAuth/perfil, schema/tabela de teste, bundle validate/deploy/run e permissões por ambiente|
|14 Projeto profissional|Ensaio Python sobre os dados do repositório|Pipeline, integração real, medidas e promoção no Databricks|
|15 Governança|Notebook UC com UDFs, row filter e column mask|Compute compatível e duas identidades/grupos de laboratório para provar concessão/negação|
|16 Segurança|Matriz de autorização em Python|OAuth, rotação e testes de conectividade/negação no ambiente autorizado|
|17 Observabilidade|Fixture Python de SLO e custo|SQL warehouse e leitura autorizada de system.billing; alerta/runbook executados pelo aluno|
|18 Recuperação|Notebook de backfill Delta delimitado|Runbook e dois ambientes para ensaio de DR regional com objetivos medidos|
|19 IaC|Inventário de destinos em Python|Terraform/provider, backend, OAuth, validate/plan e ensaio de drift num schema exclusivo|
|20 Projeto enterprise|Ensaio Python dos contratos operacionais|Políticas, identidades, SLO/alerta, infraestrutura e recuperação integrados com evidências|

## Preparar o workspace

Use [o setup comum](preparacao.md) e um prefixo exclusivo em catálogo autorizado. Os notebooks novos ficam mais profundamente na árvore e usam `%run ../../../../../notebooks/00_configurar`; preserve os diretórios ao importar. Eles criam objetos `m09_*` a `m18_*` no schema de laboratório. O bundle e o Terraform usam destinos explícitos por ambiente e não são removidos pelo notebook de limpeza do nível 1.

Nos scripts locais, não execute as magics dos notebooks com Python puro. Um script cujo cabeçalho diz “ensaio local” encontra `curso.json` para localizar os dados e helpers. Para executar um deles a partir da raiz:

```bash
python3 niveis/02-profissional/modulos/14-projeto-profissional/solucoes/01-laboratorio.py
python3 niveis/03-enterprise/modulos/20-projeto-enterprise/solucoes/01-laboratorio.py
```

O resultado lista critérios externos pendentes. Esse resultado é intencional: um contrato aprovado localmente não comprova que um serviço externo esteja configurado ou disponível.

## Compatibilidade e custos

Antes da prática, registre cloud, edição, runtime/compute, identidade e privilégios. Não assuma que a Free Edition disponibiliza conectores, administration APIs, recursos de rede ou system tables usados nas extensões. Faça o percurso local primeiro e use um ambiente de desenvolvimento autorizado para a continuação.

Performance usa volume inicial moderado e não promete um ganho fixo. Terraform e bundles são templates de laboratório, sem execução automática na CI principal. A consulta de billing estima preço de lista no escopo descrito; não representa uma fatura contratual.

Referências de compatibilidade: [Free Edition](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations), [Serverless](https://docs.databricks.com/aws/en/compute/serverless/limitations), [filtros e máscaras](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/manually-apply) e [CDF](https://docs.databricks.com/aws/en/tables/features/change-data-feed). A documentação técnica foi consultada em 11/12/2026; confirme requisitos no seu ambiente antes da execução.

## Evidências e limpeza

Para cada critério, use um dos estados: **não iniciado**, **ensaio local aprovado**, **executado no workspace**, **integração externa executada** ou **pendente por requisito de ambiente**. Inclua comando/configuração, instante, identidade efetiva e resultado, sem segredos.

Ao terminar, pare consultas streaming, Jobs e triggers. Remova somente recursos próprios. Pastas/checkpoints de streaming de teste e schemas IaC têm ciclo de limpeza específico; conserve manifesto e evidências necessários antes de remover. O Terraform usa prevent_destroy como guardrail; sua remoção não é automatizada pelo curso.
