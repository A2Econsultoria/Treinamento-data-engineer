# FinOps e consultas às system tables

## Objetivo

Atribuir consumo e estimar custo sem multiplicar registros por joins de preço ou confundir estimativa de lista com fatura.

`system.billing.usage` contém registros de consumo, com unidade, SKU, cloud, janela e outros atributos. Correções podem ser representadas por retração e republicação. Uma soma assinada precisa considerar o conjunto de registros aplicável; filtrar apenas os originais pode ignorar correções. Os dados também podem ter atraso de disponibilização.

Para estimar preço de lista, relacione `system.billing.list_prices` por SKU, cloud, unidade e vigência temporal. Uma igualdade só pelo SKU pode multiplicar um registro por vários períodos de preço. Se uma janela de consumo cruzar uma mudança de vigência, pode ser necessário segmentar o intervalo para uma alocação precisa.

A consulta de exemplo produz uma estimativa agrupada por unidade/SKU, preserva uso assinado e sinaliza ausência de preço. Não soma moedas diferentes como um total único nem afirma refletir descontos contratuais, custos externos ou impostos.

## Custo de produto

DBUs, dólares e reais não são unidades intercambiáveis. Relacione gasto a tags e recursos de produto, com uma regra de alocação. Use custo por mil registros aceitos ou por atualização útil, além do custo total. Reprocessamentos e manutenção precisam ser incluídos conforme o escopo da métrica.

Um Job rápido que roda a cada minuto sem dados novos pode custar mais que uma estratégia de gatilho adequada. Uma compactação cara pode se pagar em muitas leituras futuras ou não se pagar em uma tabela pouco consultada. A decisão combina padrão de acesso, latência e frequência.

## Acesso e retenção

System tables exigem privilégios e disponibilidade no ambiente. Use uma identidade de leitura autorizada; logs e tags podem conter informações internas. A solução local usa uma fixture pública fictícia. A consulta real é uma extensão que precisa de acesso e revisão de escopo.

## Exercício

Compare dois dias: mesmo custo, mas metade dos registros aceitos no segundo. O custo por mil dobra; investigue rejeições, repetição e queda de volume antes de comprar compute. Documente o denominador e a janela exatos.

**Aceite:** apresentar consumo por unidade, tratamento de correções, join temporal sem fan-out e custo unitário com população definida. Faça uma reconciliação com uma visão administrativa autorizada e explique diferenças por latência, contrato e escopo.

Referências: [consumo faturável](https://docs.databricks.com/aws/en/admin/system-tables/billing) e [preços de lista](https://docs.databricks.com/aws/en/admin/system-tables/pricing).
