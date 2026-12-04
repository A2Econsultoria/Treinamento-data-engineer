# Projeto: operação de uma loja brasileira

## O problema

A loja recebe pedidos do aplicativo e do site. Um mesmo pedido passa por vários estados operacionais. O cadastro de clientes muda com o tempo. O time comercial quer acompanhar a receita por dia/canal e o time de operações quer saber quantos pedidos foram entregues ou cancelados.

Você precisa preparar uma solução reproduzível, com dados governados e evidências de qualidade. Os arquivos são fictícios e vêm em dois lotes. Não há banco, conta SaaS nem credencial externa necessários.

## Contratos

| Fonte | Uma linha representa | Chave e campos principais |
|---|---|---|
| pedidos | Um pedido novo | pedido_id; cliente_id; data_pedido; total; canal |
| clientes | Um evento de cadastro | cliente_id; operacao; timestamp; nome/email/cidade/uf |
| status | Uma ocorrência de estado de pedido | pedido_id; status; data_status |

Datas dos arquivos estão em UTC. `total` representa reais; a prata usa `DECIMAL(12,2)`. `pedidos/00.json` contém100 pedidos e `01.json` acrescenta20. Clientes começam com10 cadastros. O lote01 tem2 atualizações,1 exclusão e1 inclusão; o cadastro atual termina com10 clientes. Status tem190 eventos no lote00 e mais37 no lote01.

Os CSVs com erros servem aos exercícios de resgate. O projeto principal lê os JSONs limpos; não misture o conteúdo dos CSVs na mesma tabela e conte os mesmos pedidos novamente.

## Entregas

1. **Bronze:** preservar pedidos e eventos brutos com nome do arquivo e instante de ingestão. Usar ST/Auto Loader ou um mecanismo incremental equivalente e justificar a escolha.
2. **Prata:** converter tipos, rejeitar ou quarentenar IDs nulos, datas inválidas, totais negativos e canais fora do contrato. Distinguir uma falha de parsing de uma regra de negócio. Registrar contagens de entrada, saída e rejeição.
3. **Cadastro:** aplicar CDC por `cliente_id`, com ordenação por timestamp e tratamento de DELETE. Mostrar a diferença entre manter apenas o estado atual e preservar histórico SCD2.
4. **Ouro comercial:** receita e quantidade de pedidos por data/canal. Uma linha por combinação data/canal. A soma de pedidos deve coincidir com a prata.
5. **Ouro operacional:** quantidades de pedidos entregues e cancelados. Evitar somar receita depois de um join um-para-muitos com todos os eventos de status.
6. **Operação:** criar Job com dependências, parâmetros, trigger adequado, política de retry e notificação; provocar uma falha controlada e explicar o repair.
7. **Qualidade de código:** funções pequenas, testes de limites/nulos, teste de integração e arquivos versionados. Propor a promoção dev→stage→prod.

## Caminho sugerido

Comece pela solução batch para entender os dados. Em seguida, adapte as fontes declarativas dos módulos04/05 aos objetos do projeto, com prefixo `projeto_`. Configure catálogo, schemas e entrada pelos parâmetros da pipeline. Valide o lote00, entregue o lote01 com `copiar_lote(1)` e execute uma atualização normal. Só depois organize as etapas externas em um Job.

Use uma única variante de pipeline por vez, especialmente em ambientes com quotas. As versões SQL e Python dos exemplos são alternativas de estudo, não duas ingestões que devem gravar no mesmo destino simultaneamente.

## Perguntas para a apresentação

Que garantia impede reprocessar o mesmo arquivo? Que garantia impede pedidos duplicados? Como um evento atrasado de cadastro é ordenado? Como você descobriria qual execução alterou um indicador? O que acontece se o lote de origem desaparecer antes de um full refresh? Responda com exemplos do seu projeto e suas evidências.
