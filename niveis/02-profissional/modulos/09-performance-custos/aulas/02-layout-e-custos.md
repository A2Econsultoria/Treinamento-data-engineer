# Layout de tabelas e custo por resultado

## Objetivo

Relacionar acesso físico, manutenção e custo a um padrão de consultas, sem aplicar uma “receita de otimização” a qualquer tabela.

O layout físico ajuda a evitar leituras desnecessárias. Uma consulta que filtra data e cliente pode se beneficiar de organização compatível com esses acessos, desde que haja volume suficiente. Arquivos muito pequenos elevam custos de listagem e planejamento; arquivos e partições muito grandes podem reduzir paralelismo. Particionar por uma chave de cardinalidade alta pode criar uma árvore de diretórios difícil de manter.

## Liquid clustering

Liquid clustering oferece uma alternativa de layout à partição estática e ao ZORDER, em recursos compatíveis. Não combine estratégias incompatíveis na mesma tabela. Antes de habilitar, confirme runtime, formato, tipo de tabela e limitações atuais. No exercício, criamos uma cópia de laboratório e comparamos a mesma consulta filtrada; não reorganizamos tabelas de outra equipe.

```sql
CREATE TABLE catalogo.schema.m09_clusterizada
CLUSTER BY (cliente_id)
AS SELECT * FROM catalogo.schema.m09_base;
OPTIMIZE catalogo.schema.m09_clusterizada;
```

O comando tem custo de manutenção. A aula mostra clustering explícito para tornar a decisão visível. Avalie `CLUSTER BY AUTO` e predictive optimization quando disponíveis; não agende manutenção redundante sem verificar o que a plataforma já administra. Uma tabela minúscula não comprova benefício de data skipping.

## Medir custo sem confundir unidades

Tempo menor não implica custo menor se o compute ou a frequência aumentaram. Compare custo por mil registros aceitos ou por atualização útil, incluindo reprocessamentos e manutenção. DBU é unidade de consumo, não valor em reais. Para estimar moeda, considere SKU, cloud, unidade, intervalo de vigência do preço e condições contratuais. No módulo 17 você consulta billing com correções e preços temporais.

Uma ficha útil contém: número de execuções, linhas válidas, tempo total, consumo, erros e custo unitário. Se um tratamento rejeita metade dos registros, dividir pelo total bruto pode esconder desperdício. Registre tanto throughput de entrada como throughput útil.

## Exercício de decisão

Uma tabela tem 10 mil linhas e recebe uma consulta diária. Outra tem bilhões de linhas e filtros variáveis. Explique por que uma mesma política de `OPTIMIZE`, chave de clustering e frequência de execução pode ser inadequada para ambas. Inclua custo de manutenção e latência desejada.

No laboratório, rode a extensão de clustering apenas se seu ambiente suportar o recurso. Caso contrário, entregue o plano, as métricas e a justificativa da decisão pendente. Não substitua ausência do recurso por um benchmark inventado.

**Armadilha:** reduzir arquivos com `coalesce(1)` como solução universal. Isso pode concentrar uma grande escrita em uma única tarefa e limitar a ingestão.

Referências: [liquid clustering](https://docs.databricks.com/aws/en/tables/clustering) e [predictive optimization](https://docs.databricks.com/aws/en/optimizations/predictive-optimization).
