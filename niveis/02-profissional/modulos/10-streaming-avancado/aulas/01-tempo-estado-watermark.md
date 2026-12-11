# Tempo de evento, estado e watermark

## Objetivo

Prever como atraso e duplicação afetam uma consulta com estado e verificar essa previsão por métricas, não apenas pela contagem final.

Tempo de evento é quando a operação ocorreu no domínio. Tempo de processamento é quando a pipeline a observou. Uma compra de ontem pode chegar depois de uma compra de hoje. Escolher uma janela pelo instante de ingestão pode responder uma pergunta diferente da análise por data da compra.

Agregações por janela, deduplicação temporal e joins entre streams mantêm estado entre microbatches. Sem uma regra de expiração, esse estado pode crescer continuamente. O checkpoint conserva progresso e informações necessárias à recuperação; não deve ser apagado para “resolver” crescimento de estado sem investigar a causa.

## Watermark é uma decisão de tolerância

Uma watermark é derivada do maior tempo de evento observado e do atraso configurado. Não é simplesmente “dez minutos no relógio de parede”. Em períodos sem eventos novos, o avanço e a emissão de resultados dependem da execução. Dados além do limite podem ser descartados; não use resultados de eventos excessivamente atrasados como uma garantia.

```python
com_estado = (fonte.withWatermark('instante', '10 minutes')
              .dropDuplicatesWithinWatermark(['evento_id']))
```

Essa deduplicação tem uma janela de memória. Um replay fora dessa janela precisa de outra proteção se o negócio exigir unicidade durável. No laboratório, uma gravação MERGE por chave protege o destino contra repetição do microbatch; a regra para correções da mesma chave deve ser definida separadamente.

## Janelas e joins

Uma agregação por `window(instante, '5 minutes')` define grupos temporais. O modo de saída afeta quando e com que frequência resultados são publicados. Em stream-stream join, defina a relação entre os tempos dos dois lados e watermarks adequadas; um join somente pela chave pode reter estado por muito tempo. No outer join, a ausência só pode ser concluída depois da janela relevante.

Stream-static join é diferente: o lado de referência não é outro stream com estado temporal. Um cadastro atualizado não faz automaticamente todos os pedidos históricos serem enriquecidos novamente. Decida se a necessidade é uma visão atual, uma fotografia do momento ou um join histórico com dimensão SCD2.

## Laboratório

Use uma pasta isolada de eventos e publique três lotes: normal, repetido/mais recente e atrasado. Reutilize o mesmo checkpoint para a mesma consulta. Registre `lastProgress`, watermark, linhas de entrada, estado e descartes quando disponíveis. Verifique que o destino não duplica IDs ao repetir um lote. Não afirme que um evento fora da tolerância será aceito ou rejeitado em toda configuração.

**Critério de aceite:** explicar a diferença entre checkpoint, deduplicação com estado e unicidade no destino; relacionar a watermark observada aos eventos enviados.

Referências: [watermarks](https://docs.databricks.com/aws/en/structured-streaming/watermarks) e [operações com estado](https://docs.databricks.com/aws/en/structured-streaming/stateful-streaming).
