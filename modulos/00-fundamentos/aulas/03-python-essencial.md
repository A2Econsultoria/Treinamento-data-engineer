# Python essencial

## Objetivo

Ler listas e dicionários, escrever funções com entradas e saídas claras e separar cálculo de efeitos externos.

Uma variável associa um nome a um valor. Python diferencia números, texto, booleanos e `None`. Listas guardam sequências; dicionários associam chaves a valores:

```python
pedidos = [
    {"pedido_id": 1, "total_centavos": 10000},
    {"pedido_id": 2, "total_centavos": 5000},
]
receita_centavos = sum(p["total_centavos"] for p in pedidos)
assert receita_centavos == 15000
```

Centavos inteiros ou `decimal.Decimal` evitam erros de representação binária em cálculos monetários locais. No Spark, prefira um tipo decimal para regras financeiras. Os arquivos sintéticos deste curso usam valores decimais simples; as tabelas prata fazem a conversão explicitamente.

## Funções e contratos

```python
def aplicar_desconto(valor_centavos: int, percentual: int) -> int:
    if valor_centavos < 0:
        raise ValueError("Valor não pode ser negativo")
    if not 0 <= percentual <= 100:
        raise ValueError("Percentual deve estar entre0 e100")
    return round(valor_centavos * (100 - percentual) / 100)

assert aplicar_desconto(10000, 10) == 9000
```

Indentação define blocos. `return` devolve o resultado; `print` mostra uma mensagem e devolve `None`. Uma função que somente calcula é mais fácil de testar que uma função que também lê arquivos, escreve tabelas e envia notificações.

As anotações de tipo documentam o contrato, mas não validam tudo durante a execução. A regra para entradas inválidas continua sendo responsabilidade do código. Uma exceção clara é melhor que devolver um resultado incorreto silenciosamente.

## Condições, repetições e imports

`if` escolhe um caminho e `for` percorre elementos. Evite copiar um bloco para cada UF: use uma função que receba a UF e, quando apropriado, uma repetição. No processamento distribuído, use expressões de DataFrame para operar sobre milhões de registros; um loop Python no driver não distribui o trabalho automaticamente.

```python
from pathlib import Path
import json

arquivo = Path("dados/lotes/pedidos/00.json")
if arquivo.exists():
    linhas = [json.loads(linha) for linha in arquivo.read_text().splitlines()]
    print(len(linhas))
```

Esse exemplo lê um arquivo pequeno local. Para fontes grandes, a leitura será feita pelo Spark, não por `read_text` seguido de uma lista no driver. `import` carrega um módulo; mover funções para um módulo permite reutilizá-las e testá-las.

## Nulos e erros

`None` é a ausência em Python; `NULL` é a ausência em SQL. Ao montar um DataFrame, forneça schema se todas as amostras de uma coluna forem nulas. Não capture qualquer exceção com `except: pass`: isso transforma falhas reais em uma aparente execução bem-sucedida.

## Desafio

Escreva `classificar_pedido(total)` que devolva `SEM_VALOR` para `None`, `INVALIDO` para valores negativos, `ALTO` para valores de500 ou mais e `PADRAO` nos demais casos. Verifique `None`, -1, 0, 499.99 e500. Depois compare com a versão PySpark na próxima aula.

Referência: [Tutorial oficial de Python](https://docs.python.org/pt-br/3/tutorial/).
