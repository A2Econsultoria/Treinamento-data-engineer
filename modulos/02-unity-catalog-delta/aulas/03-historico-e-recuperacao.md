# Histórico, time travel e recuperação

## Objetivo

Investigar mudanças de uma tabela sem confundir histórico disponível, arquivos retidos e backup.

```sql
DESCRIBE HISTORY catalogo.schema.funcionarios;
SELECT * FROM catalogo.schema.funcionarios VERSION AS OF 0;
SELECT * FROM catalogo.schema.funcionarios TIMESTAMP AS OF '2026-01-01T12:00:00Z';
```

`DESCRIBE HISTORY` mostra versões, operações, timestamps e outros metadados. `VERSION AS OF` e `TIMESTAMP AS OF` consultam um estado passado sem modificar o atual. A sintaxe `tabela@v0` é um atalho para uma versão específica. Os números acima são ilustrativos: localize a versão real no seu histórico.

Rotinas automáticas de manutenção podem acrescentar versões. Não assuma que o DELETE será sempre a versão3 nem que toda versão representa uma mudança lógica de negócio. O laboratório captura dinamicamente a versão-base e a versão após DML.

## Comparar antes de recuperar

Compare a quantidade de linhas e os valores relevantes. Contagens iguais não garantem igualdade: um cargo pode mudar sem alterar o número de funcionários. Identifique quando ocorreu a mudança e quais escritas vieram depois dela.

```sql
RESTORE TABLE catalogo.schema.funcionarios TO VERSION AS OF 2;
```

`RESTORE` modifica o estado atual e cria uma nova versão; não apaga o passado intermediário. O estado restaurado pode voltar a ser visto por consumidores incrementais como uma mudança. Analise impactos downstream e faça a recuperação apenas depois de validar a versão desejada.

## Retenção e VACUUM

Time travel exige os metadados do log e os arquivos de dados correspondentes. As propriedades têm finalidades diferentes: `delta.logRetentionDuration` controla retenção do histórico; `delta.deletedFileRetentionDuration` controla o período mínimo para arquivos removidos logicamente. Os padrões documentados são30 dias e1 semana, respectivamente; configurações e versões do runtime podem acrescentar restrições.

`VACUUM` pode apagar fisicamente arquivos que deixaram de pertencer ao estado atual e ultrapassaram a retenção. Um histórico visível não prova que todos os arquivos daquela versão ainda existem. O curso não reduz retenções nem executa limpeza agressiva. Histórico de tabela não substitui uma estratégia de backup e recuperação de desastre.

## Auditoria de Jobs

O usuário no histórico é a identidade efetiva da operação. Um Job pode executar com a mesma identidade usada interativamente. Para distinguir a origem, use também metadados de execução e os registros de auditoria disponíveis; não dependa apenas do nome do usuário.

**Desafio:** descreva um procedimento para investigar uma redução inesperada de receita: quais versões comparar, quais linhas verificar e como demonstrar que a recuperação foi correta.

Referência: [Histórico e retenção de tabelas](https://docs.databricks.com/aws/en/delta/history).
