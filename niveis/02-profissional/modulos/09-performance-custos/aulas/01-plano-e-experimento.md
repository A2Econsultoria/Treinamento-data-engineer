# Investigar planos e desenhar um experimento

## Objetivo

Localizar o gargalo de uma consulta e medir uma intervenção sem confundir cache, layout e tamanho dos dados. O resultado é uma ficha de experimento que outra pessoa consiga repetir.

Uma consulta lenta não é automaticamente um problema de tamanho do cluster. Pode ler colunas e arquivos desnecessários, produzir um join muitos-para-muitos, concentrar registros em uma chave ou criar um shuffle grande. Comece pela pergunta de negócio e pelo resultado correto. Uma consulta rápida com faturamento multiplicado continua errada.

## Do plano lógico ao trabalho executado

`df.explain('formatted')` e `EXPLAIN FORMATTED` mostram projeções, filtros, joins e exchanges. Um exchange normalmente indica redistribuição. No perfil da consulta ou, quando disponível, na Spark UI, observe bytes lidos, registros, distribuição do tempo por tarefa, spill, shuffle e duração dos estágios. O nome de uma estratégia no plano inicial não garante que será o plano final: AQE pode adaptar a execução a estatísticas observadas.

No laboratório, uma tabela sintética concentra a maioria dos pedidos em um cliente. Um join com cadastro de chave única preserva a cardinalidade; uma agregação concentra trabalho em uma chave. Compare a versão distribuída com uma estratégia de broadcast para o cadastro realmente pequeno. Não force broadcast para uma dimensão que cresceu além da memória disponível.

```python
consulta = pedidos.join(clientes, 'cliente_id').groupBy('uf').sum('total')
consulta.explain('formatted')
# A ação deve consumir a expressão que se pretende medir:
resultado = consulta.collect()  # apenas o pequeno agregado final
```

Chamar apenas `count()` depois de uma projeção pode permitir que o otimizador elimine expressões que você queria medir. A ação e a população precisam ser equivalentes entre as variantes.

## Protocolo de comparação

Registre runtime, tipo de compute, tamanho da fonte, partições, parâmetros, plano, ação, duração e resultado. Separe aquecimento de medições; alterne a ordem das variantes e repita. Use mediana, dispersão e custo, não somente a melhor execução. Cache e serviços gerenciados podem tornar comparações frias difíceis: declare a limitação em vez de inventar um ganho.

A hipótese pode ser: “o cadastro é pequeno o bastante para broadcast; evitaremos um shuffle do lado grande”. A intervenção é limitada a esse join. Se também mudar layout, cluster e filtros ao mesmo tempo, não conseguirá atribuir o efeito.

## Prática e aceite

Execute a solução com 50 mil linhas antes de elevar o widget de volume. Confira igualdade dos agregados, registre pelo menos três medidas por estratégia e explique qual operador mudou. O aceite não exige que uma variante sempre vença: exige resultado igual e interpretação defensável. Em Serverless, use os perfis e configurações suportados, sem copiar ajustes de cluster clássico indiscriminadamente.

**Armadilha:** concluir que há skew apenas por ver uma chave frequente. Demonstre o impacto nas tarefas ou no plano; o otimizador pode já ter aplicado uma mitigação.

Referências: [AQE](https://docs.databricks.com/aws/en/optimizations/aqe), [perfil de consultas](https://docs.databricks.com/aws/en/sql/user/queries/query-profile) e [joins](https://docs.databricks.com/aws/en/transform/join).
