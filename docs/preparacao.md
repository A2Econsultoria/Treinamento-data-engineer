# Preparar o ambiente

## O que você precisa

Para ler as aulas e fazer os quizzes, basta GitHub ou um editor de texto. Para executar o quiz no terminal e gerar novamente os dados, use Python3.10+. Para os laboratórios de Spark/SQL, use um workspace Databricks com Unity Catalog, compute compatível e acesso a um catálogo onde possa criar schemas e volumes.

Os exercícios práticos principais usam Serverless. Você pode usar uma conta de aprendizagem ou um workspace de desenvolvimento autorizado. A [Free Edition](https://www.databricks.com/learn/free-edition) é uma opção para estudos, sujeita a limites e uso permitido. Consulte [as limitações atuais](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations): há quotas de compute, concorrência e pipelines; certos conectores e funções administrativas podem não estar disponíveis. O curso não exige criar uma conta paga para começar.

## 1. Obter os arquivos

Use o botão Code→Download ZIP no GitHub e extraia a pasta, ou clone a URL do repositório. No Databricks, prefira uma Git folder contendo a árvore completa. Se importar arquivos manualmente, mantenha os diretórios e inclua `dados/lotes`, `notebooks` e `modulos`.

Um arquivo `.py` com `# Databricks notebook source` é um notebook source. Importe/abra como notebook no Databricks para interpretar suas magics. Arquivos comuns de módulos Python, fontes declarativas e testes seguem as instruções do módulo específico.

## 2. Configurar os recursos do aluno

Abra `notebooks/00_configurar.py`, selecione Serverless e preencha os widgets:

| Widget | Valor | Observação |
|---|---|---|
| `catalogo` | Um catálogo existente, como o padrão do seu workspace | `workspace` é apenas o valor inicial; troque se não existir ou não for autorizado |
| `prefixo` | `de_curso` ou `de_seunome` | Em catálogo compartilhado, cada aluno usa um prefixo próprio |

O setup cria quatro schemas: `<prefixo>_bronze`, `<prefixo>_prata`, `<prefixo>_ouro`, `<prefixo>_labs`. Ele cria o volume `entrada` no schema bronze e copia apenas os lotes00. Não cria catálogo nem instala dataset de Marketplace.

Se receber erro de permissão, use um catálogo permitido ou peça ao responsável pelo workspace os acessos necessários para estudar. A trilha não depende de privilégios de administrador de conta.

## 3. Entender os lotes

| Pasta | Inicial | Próximo lote |
|---|---|---|
| pedidos |100 pedidos em00.json|20 novos em01.json|
| clientes |10 cadastros em00.json|2 updates,1 delete,1 inclusão em01.json|
| status |190 eventos em00.json|37 eventos em01.json|
| csv |10 pedidos limpos em00.csv|3 linhas, incluindo erros intencionais em01.csv|
| eventos |10 eventos comkey/value em base64|Sem lote01|
| funcionarios |6 funcionários em00.csv|3 mudanças em01.csv|
| xml |livros.xml com2 livros|Sem lote incremental|

Datas dos dados sintéticos estão em UTC. Campos monetários representam reais. Consulte `dados/lotes/manifesto.json` para detalhes verificáveis. As colunas e contagens não dependem de dados externos.

`copiar_lote(1)` ou o notebook `01_chegada_de_dados.py` entrega o segundo lote sem sobrescrever arquivos já enviados. Isso não atualiza tabelas por si só: execute a ingestão/pipeline apropriada depois. Alguns labs usam uma pasta de origem isolada para manter00→01 mesmo se você já fez outros módulos.

## 4. Configurar uma pipeline declarativa

Abra Jobs & Pipelines e crie uma pipeline a partir das fontes do módulo04 ou05. Escolha uma variante SQL ou Python e leia seu README. Informe catálogo/schema e configurações solicitadas, como `catalogo`, `schema_bronze`, `schema_prata`, `schema_ouro` e `entrada`.

As fontes da pipeline definem tabelas; não execute `%run` de setup dentro das funções declarativas. O setup é executado antes, em notebook interativo. Datasets e checkpoints são administrados pelo mecanismo de pipeline, conforme o exemplo.

Use uma pipeline de exemplo por vez se seu ambiente tiver limite de pipelines ativos. Não configure as variantes SQL e Python para disputar os mesmos destinos.

## 5. Quizzes e ferramentas locais

```bash
python3 scripts/quiz.py --listar
python3 scripts/quiz.py 00
python3 scripts/verificar.py
python3 -m unittest discover -s tests -v
```

Esses comandos não precisam de credenciais Databricks. Os testes Spark do módulo07 precisam do ambiente/dependências documentados por ele.

## Problemas comuns

- **Dados não encontrados:** confirme que o repositório completo está no Workspace e que `dados/lotes/manifesto.json` existe. Não abra somente um notebook solto.
- **Tabela não encontrada:** confira o nome completo e execute o pré-requisito. Use os valores exibidos pelo setup.
- **Contagem já começa com120:** você já enviou o lote01. Use o procedimento de reset específico do módulo ou um prefixo novo.
- **Variável não existe:** execute novamente a configuração após reiniciar a sessão.
- **Recurso indisponível:** consulte as limitações da edição. Os labs de conectores enterprise são exercícios de arquitetura e decisão.
- **Erro proposital em um lab:** leia a instrução, registre a falha, corrija e verifique o efeito da correção.

## Limpeza

Pare triggers, Jobs e pipelines do curso. Depois use `notebooks/99_limpar_laboratorio.py`, revise catálogo/prefixo e digite a confirmação indicada. Ele remove os quatro schemas do prefixo e seus conteúdos. Jobs e pipelines são recursos separados, removidos pela interface. Em ambiente compartilhado, use somente seu prefixo.
