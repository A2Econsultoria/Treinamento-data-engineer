# Engenharia de Dados com Databricks — do zero à produção

Uma formação em português brasileiro, organizada em três níveis, para aprender a transformar arquivos em dados confiáveis, construir pipelines e operar sua execução. A trilha combina explicações, exemplos, laboratórios, desafios e quizzes comentados.

Você começa com SQL/Python e avança até projetos profissionais e enterprise, com performance, streaming, integrações, governança, segurança, observabilidade e recuperação. Os dados de base são inteiramente fictícios e vêm no repositório; as extensões com serviços externos têm seus requisitos descritos.

## Escolha o nível

| Nível | Foco | Acesso |
|---|---|---|
| **1 — Fundamentos e pipelines** | Trilha original, do início ao projeto integrado | [9 módulos e 102 questões](niveis/01-fundamentos/README.md) |
| **2 — Engenharia profissional** | Performance, streaming avançado, integrações, contratos, CDF e deploy | [6 módulos e 60 questões](niveis/02-profissional/README.md) |
| **3 — Arquitetura e operação enterprise** | Governança, identidades, rede, SLO, FinOps, recuperação e IaC | [6 módulos e 60 questões](niveis/03-enterprise/README.md) |

São **21 módulos, 60 aulas e 222 questões comentadas**. Leia a [cobertura dos três níveis](docs/cobertura-tres-niveis.md) e a [matriz de ambientes e evidências](docs/ambientes-avancados.md). A conclusão prática depende das execuções requeridas no workspace/infraestrutura; a CI local não as substitui.

Consulte a [validação no Databricks de 11/12/2026](docs/validacao-databricks-2026-12-11.md), com correções, resultados por módulo e os cenários que ainda dependem de ambiente externo.

## Comece por aqui

1. Leia [como estudar](docs/guia-de-estudo.md) e [prepare o ambiente](docs/preparacao.md).
2. Siga o módulo00 se ainda não conhece SQL/Python. Se já conhece, use seu quiz como diagnóstico.
3. Execute os laboratórios antes de abrir as soluções. Registre contagens, decisões e erros encontrados.
4. Faça o quiz de cada módulo e conclua o projeto final.

### Módulos do nível 1 — caminhos preservados

| Módulo | Conteúdo | Material |
|---|---|---|
|00| Papel do engenheiro de dados, SQL, Python e PySpark | [Estudar](modulos/00-fundamentos/README.md) · [Quiz](modulos/00-fundamentos/quiz.md) |
|01| Workspace, notebooks, compute e primeira tabela | [Estudar](modulos/01-primeiros-passos/README.md) · [Quiz](modulos/01-primeiros-passos/quiz.md) |
|02| Unity Catalog, Delta Lake, DML, histórico e time travel | [Estudar](modulos/02-unity-catalog-delta/README.md) · [Quiz](modulos/02-unity-catalog-delta/quiz.md) |
|03| Ingestão, schemas, metadados, resgate, JSON/XML e conectores | [Estudar](modulos/03-ingestao/README.md) · [Quiz](modulos/03-ingestao/quiz.md) |
|04| Medallion, streaming tables, materialized views e pipelines | [Estudar](modulos/04-pipelines-declarativos/README.md) · [Quiz](modulos/04-pipelines-declarativos/quiz.md) |
|05| Expectations, quarentena, CDC, SCD e AUTO CDC | [Estudar](modulos/05-qualidade-cdc/README.md) · [Quiz](modulos/05-qualidade-cdc/quiz.md) |
|06| Jobs, parâmetros, gatilhos, condições, loops e reparo | [Estudar](modulos/06-orquestracao-jobs/README.md) · [Quiz](modulos/06-orquestracao-jobs/quiz.md) |
|07| Modularização, testes, Git/GitHub, ambientes e CI/CD | [Estudar](modulos/07-git-testes-devops/README.md) · [Quiz](modulos/07-git-testes-devops/quiz.md) |
|08| Projeto integrador e avaliação final | [Construir](modulos/08-projeto-final/README.md) · [Avaliação](modulos/08-projeto-final/quiz.md) |

## Como o treinamento funciona

Cada módulo segue **conceito → exemplo guiado → laboratório → solução → quiz**. Os notebooks são arquivos `.py` no formato source do Databricks, adequados para importação e revisão no GitHub. Fontes declarativas SQL/Python são executadas pelo mecanismo de pipelines, conforme o README do módulo, e não como scripts Python locais.

Os quizzes também funcionam no terminal, com Python3.10 ou superior e sem instalar bibliotecas:

```bash
python3 scripts/quiz.py --listar
python3 scripts/quiz.py 00
python3 scripts/quiz.py 03 --embaralhar
python3 scripts/quiz.py --listar --nivel 2
python3 scripts/quiz.py 17 --nivel 3
```

O terminal informa acertos, explica as respostas e sugere revisão. Opcionalmente, `--salvar resultados-quiz-03.json` grava o resultado apenas no computador do aluno. Os gabaritos permanecem abertos para estudo; a atividade é uma autoavaliação, sem certificação oficial.

## Projeto de ponta a ponta

```mermaid
flowchart LR
    A[CSV e JSON fictícios] --> B[Bronze: ingestão e metadados]
    B --> P[Prata: tipos, qualidade e CDC]
    P --> O[Ouro: indicadores de vendas e operação]
    J[Lakeflow Jobs] -. coordena .-> B
    J -. coordena .-> O
    T[Testes e Git] -. verificam .-> P
```

Há uma trilha prática com arquivos locais e recursos do workspace. Conectores enterprise que exigem banco, SaaS, rede ou infraestrutura adicional são explicados com arquiteturas e exercícios de decisão. A disponibilidade depende da edição e das permissões; veja [preparação e compatibilidade](docs/preparacao.md).

## Organização

- `modulos/`: aulas, laboratórios, soluções, fontes de pipelines e bancos de questões.
- `niveis/`: índices dos três níveis, módulos avançados e regras compartilhadas dos ensaios.
- `curso.json`: catálogo de módulos/níveis usado pelo quiz e pelo verificador.
- `notebooks/`: configuração, chegada de lotes e limpeza do laboratório.
- `dados/lotes/`: arquivos fictícios versionados e manifesto de contagens/checksums.
- `scripts/`: geração de dados, execução dos quizzes e verificação do material.
- `tests/`: testes locais das ferramentas da trilha. Os exemplos de testes Spark ficam no módulo07.
- `docs/`: preparação, glossário, cobertura e manutenção.

## Origem e manutenção

A formação adapta, reorganiza e amplia a cobertura dos cinco cursos de Data Engineers fornecidos pelo mantenedor, com autorização de adaptação e redistribuição declarada por ele. As imagens da Academy não fazem parte desta edição; os diagramas são próprios. Consulte [atribuições e condições](ATRIBUICOES.md), [mapa de cobertura](docs/mapa-de-cobertura.md) e [como contribuir](CONTRIBUTING.md).

Esta é uma edição independente. As fontes oficiais e os termos da plataforma continuam sendo a referência para disponibilidade e comportamento dos recursos.
