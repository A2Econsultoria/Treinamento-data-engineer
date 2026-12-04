# Quiz — Ingestão de dados com Lakeflow Connect

Responda antes de abrir o gabarito. Procure explicar o motivo da sua escolha.

## 1. Uma equipe usará pedidos recebidos em arquivos imutáveis. Antes de decidir a ferramenta, qual informação é essencial para distinguir uma retransmissão de uma atualização legítima do pedido?

- **A.** O contrato da origem: chave de negócio, significado dos registros e forma de comunicar mudanças.
- **B.** Somente a extensão dos arquivos, pois JSON distingue automaticamente os dois casos.
- **C.** O tamanho do SQL Warehouse, pois ele determina o significado de uma nova linha.
- **D.** O número de notebooks, pois um notebook por pedido elimina a ambiguidade.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

O registro repetido pode ser um reenvio ou uma nova versão. A chave e a semântica de mudança precisam vir do contrato; formato e capacidade de compute não definem esse significado.

[Revisar o conteúdo](aulas/01-fundamentos-e-estrategia.md)

</details>

## 2. COPY INTO carregou 00.json. Sem alterar o destino, a equipe repete o mesmo comando e não publicou arquivos novos. Qual resultado demonstra o comportamento incremental esperado?

- **A.** A tabela deve duplicar todos os registros para registrar uma nova execução.
- **B.** A contagem deve permanecer igual, pois o arquivo já foi acompanhado pela cópia.
- **C.** A tabela deve perder os registros antigos e ficar vazia.
- **D.** A chave pedido_id passa a ser uma chave primária obrigatória automaticamente.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

COPY INTO acompanha arquivos processados. A repetição sem novidade não deve acrescentar linhas. Isso não cria uma regra de unicidade por pedido e não substitui a deduplicação de negócio.

[Revisar o conteúdo](aulas/02-batch-ctas-copy-into.md)

</details>

## 3. Uma rotina Python usa Auto Loader para executar em notebook Serverless e terminar após consumir o disponível. Qual trecho atende ao objetivo?

- **A.** .trigger(processingTime='5 seconds') sem condição de término.
- **B.** Remover checkpointLocation a cada execução e manter o mesmo destino.
- **C.** .trigger(availableNow=True), checkpoint estável e awaitTermination antes de verificar o resultado.
- **D.** Substituir readStream por spark.read e esperar que o checkpoint seja inferido.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

AvailableNow permite uma execução finita com estado persistente. Esperar sua conclusão evita medir uma tabela ainda em processamento. Um leitor batch comum não passa a acompanhar progresso por ter o mesmo caminho.

[Revisar o conteúdo](aulas/03-incrementais-com-auto-loader.md)

</details>

## 4. A ingestão precisa explicar de qual arquivo veio um pedido e quando ele foi carregado. Qual projeção conserva essas duas informações corretamente?

- **A.** Usar somente SELECT *, porque _metadata sempre é incluída pelo asterisco.
- **B.** Usar a data da compra como data de ingestão, pois os tempos são equivalentes.
- **C.** Renomear total para arquivo_origem e inferir o nome pelo valor.
- **D.** Selecionar _metadata.file_name e acrescentar current_timestamp() com nomes distintos.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

A informação oculta de arquivo precisa ser selecionada na leitura. O instante de ingestão e o tempo de negócio têm significados diferentes e devem manter nomes que indiquem seu papel.

[Revisar o conteúdo](aulas/04-metadados-csv-e-resgate.md)

</details>

## 5. Ao ler CSV com total DOUBLE e rescuedDataColumn, uma linha contém total='$100,00'. O valor foi preservado no resgate. Qual tratamento corresponde à política do laboratório?

- **A.** Preservar o original, aplicar a normalização monetária combinada e manter total_normalizado separado.
- **B.** Apagar a linha e reduzir a contagem esperada para o teste passar.
- **C.** Trocar todos os tipos da tabela por STRING e declarar a qualidade resolvida.
- **D.** Habilitar mergeSchema e supor que ele transforma qualquer símbolo monetário em DOUBLE.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

A regra do exercício recupera um formato conhecido e conserva a prova da correção. Evolução de schema não substitui a normalização de valores; aceitar outros formatos requer novas regras explícitas.

[Revisar o conteúdo](aulas/04-metadados-csv-e-resgate.md)

</details>

## 6. Após unbase64(value), o conteúdo é um JSON do evento. Qual opção interpreta corretamente a operação e o próximo passo para obter uma STRUCT?

- **A.** unbase64 descriptografa o segredo e já valida todos os tipos internos.
- **B.** unbase64 recupera bytes; faça cast para STRING e aplique from_json com o schema do evento.
- **C.** unbase64 retorna uma tabela Delta registrada no Unity Catalog.
- **D.** Troque a extensão do arquivo para .parquet e dispense o parsing.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

Base64 é codificação. A decodificação devolve BINARY; interpretar como texto e aplicar um schema são operações separadas. Um documento pode ser JSON válido e ainda ter um campo incompatível com o contrato.

[Revisar o conteúdo](aulas/05-json-arrays-e-xml.md)

</details>

## 7. Uma amostra tem três eventos com items: [A,B], [] e NULL. Quantas linhas uma expansão explode_outer produz, mantendo a chave de cada evento?

- **A.** Duas, porque vazio e NULL sempre desaparecem.
- **B.** Três, porque qualquer expansão conserva exatamente uma linha por evento.
- **C.** Quatro: duas para os itens e uma com elemento nulo para cada um dos outros eventos.
- **D.** Seis, porque todo array é multiplicado pela quantidade de eventos.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

A expansão muda a granularidade para elemento. A semântica outer preserva uma linha nos casos vazio e nulo. Contar eventos depois dessa expansão sem considerar a chave pode distorcer a métrica.

[Revisar o conteúdo](aulas/05-json-arrays-e-xml.md)

</details>

## 8. Um XML tem raiz <livros> e dois elementos <livro id='...'>, cada um com autor e titulo. Para obter uma linha por livro no exercício, qual configuração é adequada?

- **A.** format='csv' e sep='<', porque todas as tags funcionam como delimitadores.
- **B.** rowTag='titulo', mantendo id como coluna automática da raiz.
- **C.** rowTag='livros' e assumir que a raiz será repetida por atributo.
- **D.** format='xml', rowTag='livro' e schema com _id, autor e titulo.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

A unidade de registro é o elemento livro. O atributo id aparece como _id no contrato do leitor usado no exemplo; escolher o contêiner produz outra estrutura e outra granularidade.

[Revisar o conteúdo](aulas/05-json-arrays-e-xml.md)

</details>

## 9. O lote incremental de clientes contém apenas quatro mudanças. Qual risco existe em aplicar WHEN NOT MATCHED BY SOURCE THEN DELETE ao cadastro completo?

- **A.** Excluir clientes válidos que não aparecem no lote porque não mudaram.
- **B.** Impedir todas as inserções NEW, mesmo com cláusula INSERT correta.
- **C.** Converter o arquivo JSON para XML automaticamente.
- **D.** Obrigar todos os clientes a terem o mesmo timestamp.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: A**

Ausência em lote incremental não significa exclusão. Uma regra de exclusão por ausência exige uma fonte que represente o conjunto completo ou um recorte cuidadosamente definido.

[Revisar o conteúdo](aulas/06-enterprise-e-merge.md)

</details>

## 10. Um cliente foi excluído em t2 e depois chega uma atualização atrasada de t1. Por que a solução mantém um tombstone com timestamp em vez de apagar toda a evidência?

- **A.** Porque MERGE só permite tabelas com linhas excluídas.
- **B.** Para comparar a versão atrasada com a exclusão mais recente e impedir que o cliente seja reativado por um evento antigo.
- **C.** Para que cada repetição do lote insira outra linha para a mesma chave.
- **D.** Porque timestamps de ingestão sempre garantem a ordem do evento de origem.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: B**

A marca de exclusão conserva a ordem conhecida da chave. O MERGE compara o tempo da mudança; sem essa informação, uma chave fisicamente ausente pode parecer uma inserção inédita.

[Revisar o conteúdo](aulas/06-enterprise-e-merge.md)

</details>

## 11. Uma equipe só precisa consultar ocasionalmente um banco externo durante a exploração, antes de decidir replicar seus dados. Qual alternativa atende a esse padrão?

- **A.** Apagar o banco e recriá-lo em Delta para cada consulta.
- **B.** Executar MERGE sem nenhuma origem para simular uma conexão.
- **C.** Avaliar Lakehouse Federation, considerando acesso governado, rede, latência e carga na origem.
- **D.** Usar rescuedDataColumn como mecanismo de conexão remota.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: C**

Federação oferece acesso a fontes externas sem uma migração inicial. Ela não cria automaticamente uma réplica histórica e a consulta continua tendo implicações operacionais na origem.

[Revisar o conteúdo](aulas/06-enterprise-e-merge.md)

</details>

## 12. Ao revisar duas integrações, uma consulta uma API SaaS e outra captura CDC de banco. Qual desenho corresponde ao modelo explicado na aula, reconhecendo que os detalhes dependem do conector?

- **A.** Todo SaaS exige editar manualmente cada arquivo Parquet de destino.
- **B.** CDC elimina a necessidade de credenciais, retenção e monitoramento de atraso.
- **C.** Federar uma consulta e replicar mudanças são a mesma operação e têm o mesmo estado.
- **D.** SaaS pode usar conexão e pipeline para consultar a API; CDC de banco pode acrescentar gateway e staging antes da aplicação das mudanças.

<details>
<summary>Ver resposta e explicação</summary>

**Resposta: D**

O desenho de CDC separa a captura de mudanças e sua aplicação, enquanto SaaS consulta a interface oferecida pela aplicação. A equipe continua responsável pelo contrato, conectividade, permissões e recuperação.

[Revisar o conteúdo](aulas/06-enterprise-e-merge.md)

</details>
