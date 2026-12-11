-- Execute em SQL warehouse com leitura autorizada de system.billing.*.
-- Estimativa de preço de lista, não fatura nem conversão de moeda.
-- O join só precifica intervalos completamente contidos numa vigência;
-- períodos que cruzam mudanças precisam de segmentação adicional.
WITH estimativa AS (
  SELECT u.record_id, u.sku_name, u.cloud, u.usage_unit, u.usage_quantity,
         p.currency_code,
         try_cast(p.pricing.default AS DECIMAL(20,8)) AS preco,
         CASE WHEN p.sku_name IS NULL THEN 1 ELSE 0 END AS sem_preco
  FROM system.billing.usage u
  LEFT JOIN system.billing.list_prices p
    ON u.sku_name=p.sku_name AND u.cloud=p.cloud AND u.usage_unit=p.usage_unit
   AND u.usage_start_time>=p.price_start_time
   AND (p.price_end_time IS NULL OR u.usage_end_time<=p.price_end_time)
  WHERE u.usage_date>=date_sub(current_date(),7)
  -- Não remover RETRACTION/RESTATEMENT: o sinal da quantidade participa da correção.
)
SELECT sku_name, cloud, usage_unit, currency_code,
       sum(usage_quantity) AS consumo_assinado,
       sum(usage_quantity*preco) AS estimativa_lista,
       sum(sem_preco) AS registros_sem_vigencia
FROM estimativa
GROUP BY sku_name,cloud,usage_unit,currency_code;
