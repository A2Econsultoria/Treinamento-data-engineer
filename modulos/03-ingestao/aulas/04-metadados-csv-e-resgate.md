# Aula 04 — Metadados, CSV e dados resgatados

## Objetivos

- Definir um schema explícito para CSV com cabeçalho.
- Acrescentar informações de origem e ingestão à Bronze.
- Distinguir erro de parsing de regra de negócio.
- Recuperar um preço conhecido e separar registros que precisam de revisão.

## A amostra boa não representa todos os lotes

O lote 00 de pedidos chega corretamente. No lote 01, um total foi exportado como `"$100,00"` e um `pedido_id` contém `ERRO`. O pipeline precisa continuar rastreável: o preço pode ser recuperado por uma regra acordada, mas não existe base para inventar o identificador correto.

CSV não carrega um schema tipado junto aos valores. Delimitador, aspas, cabeçalho e representação decimal precisam ser combinados. No dado sintético, a vírgula delimita campos e também aparece no preço problemático, que está entre aspas. Um parser CSV reconhece esse caso; dividir a linha com `split(',')` quebraria a estrutura.

## Leia com contrato e preserve o desvio

```python
consulta = f"""
SELECT *,
       _metadata.file_name AS arquivo_origem,
       _metadata.file_modification_time AS arquivo_modificado_em,
       current_timestamp() AS ingerido_em
FROM read_files(
  '{volume_path}/csv',
  format => 'csv', header => true, sep => ',',
  schema => 'pedido_id BIGINT, cliente_id BIGINT, data_pedido STRING, total DOUBLE, canal STRING',
  rescuedDataColumn => '_rescued_data'
)
"""
display(spark.sql(consulta))
```

O resgate preserva o campo incompatível em uma string JSON. Uma linha pode conservar `cliente_id`, data e canal, mas ter `total = NULL` e `_rescued_data` contendo o valor original de total. O mesmo mecanismo pode registrar coluna inesperada ou incompatibilidade de maiúsculas/minúsculas, conforme a configuração do leitor. Consulte [schema e rescued data](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema).

Isso é diferente de afirmar que a linha inteira foi descartada. Também é diferente de validar regras do negócio: um total negativo pode ser um DOUBLE perfeitamente válido para o parser, embora seja proibido para certos tipos de pedido.

## Metadados como evidência

`arquivo_origem` permite encontrar o arquivo que gerou uma linha. `arquivo_modificado_em` descreve o arquivo e não deve ser confundido com o momento da compra. `ingerido_em` indica o início da execução que criou a linha de saída; ele não é o tempo do evento.

A coluna `_metadata` é oculta e precisa ser selecionada na leitura. Prefira campos específicos à cópia de toda a struct, para manter claro o contrato de destino. Veja a [referência de metadados de arquivos](https://docs.databricks.com/aws/en/ingestion/file-metadata-column).

```mermaid
flowchart LR
    A[CSV recebido] --> B[Leitura com schema]
    B --> C[Bronze: valores e resgate]
    C --> D[Normalização documentada]
    D --> E[Registros aceitos]
    D --> F[Pendências com motivo e origem]
```

Uma tabela de pendências é mais útil quando mantém os campos originais, o valor resgatado, o motivo e a referência à origem. Assim, a pessoa responsável pode corrigir a causa e o time consegue reprocessar a entrada correta.

## Recuperar apenas o que a regra permite

Para o exercício, a regra é deliberadamente pequena: quando o campo total foi resgatado, remover o símbolo `$`, remover espaços e converter vírgula decimal em ponto. Não aceitamos essa regra como um normalizador universal de moedas; `1.234,56`, moeda estrangeira e separadores inconsistentes exigem tratamento próprio.

```sql
WITH dados AS (
  SELECT *,
    try_cast(
      replace(replace(trim(_rescued_data:total), '$', ''), ',', '.')
      AS DOUBLE
    ) AS total_recuperado
  FROM sua_tabela_bronze
)
SELECT *,
       coalesce(total, total_recuperado) AS total_normalizado
FROM dados;
```

`try_cast` transforma uma conversão impossível em NULL para que sua regra possa encaminhar a pendência. Um CAST comum pode interromper a consulta em modo ANSI. Mas transformar erro em NULL não encerra a validação: você precisa contar esses resultados e explicar seu destino.

Se `pedido_id` é NULL porque `ERRO` foi resgatado, a linha permanece pendente mesmo que seu total seja recuperável. A regra não adivinha o identificador. Conservar `_rescued_data` na tabela normalizada também permite comprovar qual correção foi aplicada.

## Uma classificação explícita

No [laboratório 02](../laboratorios/02_csv_e_resgate.py), cada linha recebe um motivo quando falta uma chave obrigatória, quando o total permanece ausente ou quando ele é negativo. Registros com outros campos resgatados inesperados também são encaminhados para revisão. O objetivo é tornar o sucesso parcial visível.

Uma política inicial pode ser:

| Condição | Ação do exercício | Justificativa |
|---|---|---|
| Total válido e chave válida | Aceitar | O contrato básico foi atendido |
| Total em `$100,00`, recuperado para 100 | Aceitar com evidência | Há uma regra documentada |
| `pedido_id=ERRO` | Pendência | Não existe uma chave confiável |
| Total ainda inválido ou negativo | Pendência | A linha exige decisão do negócio |
| Campo resgatado diferente do preço esperado | Pendência | A normalização não cobre o desvio |

Em produção, acrescente a política para duplicidades, dados pessoais e resolução das pendências conforme o domínio. O esquema do curso separa o material de laboratório, mas um processo real precisa de responsáveis e prazo de correção.

## Armadilha: limpar e perder a prova

Se você substituir o valor e remover `_rescued_data`, ficará difícil distinguir uma entrada já correta de uma entrada recuperada. Preserve o original na Bronze e publique a coluna normalizada com outro nome. A camada Prata pode depois adotar um contrato mais estrito, apoiada na rastreabilidade da Bronze.

Também não confunda `NULL` legítimo com `NULL` causado por parsing. O resgate ajuda a distinguir os casos, mas a obrigatoriedade de cada campo vem do contrato.

## Evidências que devem fechar a prática

Verifique que o total de aceitos mais o total de pendentes corresponde ao total lido. Procure a linha com preço monetário e confirme que `total_normalizado=100`, preservando o valor original resgatado. Localize a chave `ERRO` no resgate e confirme que a linha ficou pendente. Agrupe por `arquivo_origem` para explicar a contribuição de cada lote.

Não basta obter essas contagens uma vez. Ao mudar a regra de normalização, repita as verificações e confira se nenhuma linha sumiu por causa de um filtro intermediário.
