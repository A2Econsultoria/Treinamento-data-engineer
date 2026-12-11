# Backfill, correções e idempotência

## Objetivo

Reprocessar um intervalo sem perder escritas válidas e demonstrar que repetir a correção não cria duplicações.

Backfill reconstrói uma população passada; replay reapresenta eventos a um consumidor; retry repete uma operação; restore muda um estado de tabela. São mecanismos diferentes. A escolha depende de qual dado está errado, qual fonte confiável existe e quais consumidores já observaram o resultado.

Delimite uma janela `[inicio, fim)` e capture uma versão da fonte. Isso evita que o resultado varie porque a origem mudou entre tentativas. Registre motivo, commit de correção, versão, filtros, chaves afetadas e verificações. Janelas adjacentes com fim exclusivo evitam processar a fronteira duas vezes.

## Estratégia de escrita

Para agregados por data, recompute apenas os grupos afetados e substitua/mescle de forma transacional no escopo adequado. Não use `append` de um agregado já existente esperando que o consumidor adivinhe qual versão vale. Para fatos por chave, MERGE pode aplicar uma correção determinística, desde que a fonte tenha uma linha válida por chave e a precedência esteja definida.

O laboratório cria uma fonte pequena e uma ouro diária. Uma regra defeituosa altera apenas um dia. A solução captura a versão de origem, reconstrói a janela e faz MERGE do agregado. Uma segunda execução da correção deve preservar o mesmo resultado e as datas fora do intervalo.

## Fonte e checkpoint

Um consumidor streaming não deve usar o checkpoint de produção para um replay com fonte ou lógica incompatíveis. Crie uma área controlada de ensaio e confirme a estratégia de publicação. Também não basta apagar o checkpoint: se o destino permanecer, você pode duplicar resultados.

Ao recuperar uma tabela de entrada, verifique o efeito para consumidores incrementais. Restauração pode gerar mudanças que os consumidores observarão; retomada não é somente uma operação no produtor.

## Procedimento

1. Identifique o intervalo e congele o manifesto de entrada.
2. Reproduza o defeito num destino de laboratório.
3. Corrija a lógica e valide por chave, quantidade e valores.
4. Publique a população reconstruída por um mecanismo idempotente.
5. Reexecute e confirme estabilidade e preservação do restante.
6. Registre consumidores notificados e observações posteriores.

**Armadilha:** restaurar uma versão antiga inteira para corrigir um dia, apagando logicamente alterações corretas de outros dias. Use o mecanismo compatível com o escopo do defeito.

Referências: [histórico/restore](https://docs.databricks.com/aws/en/delta/history) e [MERGE](https://docs.databricks.com/aws/en/delta/merge).
