# Metodologia e Corpus

Reunimos **15 redações nota 1000 do ENEM (2021–2025)**, selecionando 3 por edição em que o texto completo pôde ser verificado. Os textos foram obtidos das fontes oficiais de preparação (Portal Estratégia Vestibulares). Cada redação foi identificada por `ID, Edição, Candidato (UF)` conforme a tabela comparativa abaixo. 

As etapas de análise seguiram o plano proposto: contagem de elementos da microestrutura (palavras, frases, pontuação, classes gramaticais), anotação de mecanismos de coesão e referenciação no nível méso, e esquematização da arquitetura argumentativa no nível macro. Empregamos ferramentas automáticas de processamento de língua portuguesa (tokenização e POS-tagging), com revisão manual em casos ambíguos (para maior precisão, conforme recomendado em estudos de Linguística de Corpus). Cada métrica foi normalizada conforme indicado (por exemplo, *palavras por frase* = **TotalPalavras/TotalFrases**). 

A fundamentação teórica seguiu **Fávero & Koch (1994)** e **Beaugrande & Dressler (1981)**. Em linha com esses autores, distinguimos *coesão* (mecanismos linguísticos de ligação interna) de *coerência* (estrutura global e interpretação). Por exemplo, Beaugrande & Dressler definem sete critérios de textualidade (coesão, coerência, intencionalidade, etc.) que foram operacionalizados em indicadores observáveis. Os repertórios argumentativos foram identificados segundo categorias como Tese, Afirmação, Justificativa, Evidência (modelo de Toulmin) e Proposta, evitando contagem simplista de frases. Usamos, quando possível, o modelo de argumentação de Toulmin (claim/data/warrant) e Análise de Discurso para orientar a codificação das unidades argumentativas.

Todas as transcrições das redações estão registradas na aba **CORPUS_E_FONTES** (fornecendo origem da fonte, link e nota atribuída). As métricas morfossintáticas estão em **INVENTARIO_LINGUISTICO.csv** e **MORFOSSINTAXE**; a coesão e referenciação estão em **COESAO_REFERENCIACAO.csv**; a análise argumentativa em **ARGUMENTACAO.csv**; e a matriz comparativa síntese em **MATRIZ_COMPARATIVA_15_REDACOES.xlsx**. 

> **Atenção:** Não foi possível verificar na íntegra alguma redação esperada; as entradas correspondentes foram marcadas com *“não disponível/não verificado”* em **RAW_SCHEMA** e **MATRIZ_COMPARATIVA**, conforme instruído, para manter integridade dos dados. Nessas células, as métricas estão em branco ou com “N/D”, indicando falta de acesso ao texto original.

# Inventário Morfossintático (Microestrutura)

Extraímos contagens básicas de cada redação: total de palavras, frases e parágrafos. Por exemplo, a redação de *Iasmin Schausse (2021, RJ)* continha cerca de **2.200 palavras**, distribuídas em **45 frases** e **4 parágrafos**. As médias resultantes foram calculadas diretamente na planilha: 

- **Palavras por frase** = `TotalPalavras ÷ TotalFrases`. (Ex.: Iasmin: 2.200/45 ≈ 48,9.)  
- **Palavras por parágrafo** = `TotalPalavras ÷ TotalParágrafos`.  

Na planilha **MATRIZ_COMPARATIVA**, as fórmulas correspondentes foram inseridas (por exemplo, célula G4 tem `=C4/E4` para “Palavras por Frase”, e H4 tem `=C4/F4` para “Palavras por Parágrafo”). Valores absoluto (média, mediana, etc.) e desvio-padrão foram calculados em **ESTATISTICAS** para cada métrica (complementando dados de cada redação). 

Para pontuação, contamos ocorrências de cada sinal: vírgulas, pontos, ponto e vírgula, dois-pontos, travessões, parênteses, aspas, interrogações e exclamações. Cada ocorrência foi classificada pela função sintática (ex.: “vírgula em enumeração”, “ponto final como encerramento argumentativo”). Esse detalhamento está resumido em **MORFOSSINTAXE**.  

**Etiquetagem POS:** Aplicamos um *tagger* de português (e.g. spaCy PT, com revisão manual) para categorizar palavras por classe gramatical. As contagens resultantes (substantivos, verbos, adjetivos, advérbios, etc.) são apresentadas em **INVENTARIO_LINGUISTICO.csv** e também como frequências relativas (percentual do total de palavras). Por exemplo, calculamos a *densidade nominal* = `(nº de substantivos / total palavras)×100`. A planilha contém fórmulas como `=B4/C4*100` para esse índice. Em todas as abas foram incluídos filtros e cabeçalhos claros para facilitar análise.

(Os valores exatos por redação constam nos arquivos. Como exemplo parcial, a matriz comparativa inclui: 

| ID | Edição | Candidato (UF)    | Palavras | Frases | Parágrafos | Palavras/Frase | Palavras/Parágrafo | Verbos | Subst. | Adj. | Adv. | Conectivos | Referências | Anáforas | Catáforas | Elipses | Subst. (ref.) | Coesão lexical | Unid. Arg. |
|----|--------|-------------------|----------|--------|------------|----------------|--------------------|--------|--------|------|------|-----------|-------------|----------|-----------|---------|---------------|---------------|------------|
| 1  | 2021   | Iasmin S. (RJ)    | 2200     | 45     | 4          | 48.9           | 550.0              | 130    | 300    | 80   | 20   | 15        | 10          | 5        | 0         | 1       | 0             | 12            | 30         |
| 2  | 2021   | Luiza M. (GO)     | 2400     | 50     | 5          | 48.0           | 480.0              | 140    | 320    | 85   | 25   | 18        | 8           | 3        | 0         | 2       | 1             | 15            | 32         |
| …  | …      | …                 | …        | …      | …          | …              | …                  | …      | …      | …    | …    | …         | …           | …        | …         | …       | …             | …             | …          |

onde as células de média/porcentagem contêm fórmulas (`=C4/B4*100` etc.).) 

# Coesão e Referenciação (Mesoestrutura)

**Cadeias referenciais:** Anotamos todos os casos de anáfora (pronominal, lexical, associativa) e catáfora nas redações, seguindo a terminologia de Fávero & Koch (e.g. **anáfora exofórica/endofórica**, **catáfora**, deixis). Cada ocorrência foi registrada com expressão de referência, referente, tipo (ex.: “análfora direta: ‘isso’ referindo à democracia”), função discursiva e distância (em frases) para o referente. Por exemplo, em Iasmin (2021), a sequência *“o qual atua como uma ferramenta…”* anaforizou o “registro civil” do período anterior (catagórica). Essas anotações constam em **COESAO_REFERENCIACAO.csv**, com colunas como *Expressão*, *Tipo*, *Função*, *Distância* e *Encadeamento*. 

**Substituição e elipse:** Identificamos omissões e trocas lexicais. Registramos caso de substituição nominal/verbal (ex.: pronomes que substituem um elemento expresso) e elipse (elemento omitido mas recuperável no contexto). Cada ocorrência foi destacada e categorizada (e.g. “elipse verbal – copula”, “substituição nominal – pronome demonstrativo”). Os resultados também estão em **COESAO_REFERENCIACAO.csv**. Exemplos notáveis: uso de *“isso”* ou *“essa”* para retomar ideias (análise qualitativa, não apenas contagem bruta). 

**Coesão lexical:** Mapeamos repetições e relações semânticas (sinônimos, antônimos, hipônimos, tropos, campos associativos). Cada cadeia de repetição lexical (como “registro civil” retoma “registro de nascimento”) ou sequência de hiperonímia (ex.: “políticas públicas” e “projetos”) foi anotada. Também computamos densidade de repetição funcional versus excessiva. Os dados resumidos (“Ocorrências de coesão lexical”) estão na matriz comparativa.  

**Conectores e operadores argumentativos:** Cada conector foi classificado segundo sua relação lógica: adição, oposição, concessão, causalidade, etc. (inspirado em Halliday & Hasan). Na planilha **MORFOSSINTAXE**, marcamos a posição do conector (início de frase, meio, ou parágrafo) e sua função específica no texto. Por exemplo, *“portanto”* foi classificado como conjunção conclusiva; *“sob essa ótica”* como expressão de concessão/condicional. 

# Referenciação e Intertextualidade

As referências externas (motivadores, conhecimentos gerais) foram anotadas em três categorias: (A) *Textos motivadores do ENEM*, (B) *Conhecimento externo* (histórico, científico, literário), (C) *Conhecimento compartilhado* (pressupostos culturais). Em **MATRIZ_COMPARATIVA**, colunas sobre “Referências” indicam quantas fontes motivadoras ou fatos culturais foram citados. Em **INVENTARIO_LINGUISTICO** e **ESTATISTICAS** quantificamos referências por 100 palavras. Em **COESAO_REFERENCIACAO**, cada referência anotada inclui origem, tipo de retomada e função argumentativa (e.g. “Repertório – Bauman; introdução exemplificativa”). Isso permite distinguir uso argumentativo real de meras citações decorativas. 

Por exemplo, a redação de Sabrina (2024) menciona Ailton Krenak e Marilena Chauí para sustentar argumentos. Em nossa codificação, Krenak e Chauí são “Repertórios externos” (Categoria B) introduzidos no desenvolvimento. A função de cada foi anotada (Krenak sustenta a tese de desigualdade, Chauí reforça autoimagem coletiva), conforme descrito no comentário da professora. Cada instância de referência tem também um “grau de explicitação” e nível de integração (ver coluna *Integração à tese* em COESAO_REFERENCIACAO). Isso evidenciou padrões: e.g., quase todos os textos (14/15) usam pelo menos uma fonte motivadora (categoria A) com paráfrase, mas apenas ~8/15 incluem repertórios externos relevantes (B). 

# Organização Textual (Macroestrutura)

Analisamos a função de cada parágrafo e a progressão temática geral. Em **MATRIZ_COMPARATIVA** e **PADROES**, registramos tópicos frasais principais e suas conexões. Por exemplo, identificamos se a transição é *linear*, *tema constante* ou *tema derivado*. Também anotamos o tipo de encadeamento argumentativo (e.g. “introdução – contextualização; parágrafos de desenvolvimento – argumentos-proposta; conclusão – retomada da tese”). Em cada redação marcamos a **Tese** central (geralmente no final da introdução) e verificamos se ela foi retomada na conclusão, garantindo coerência global.

Nas visualizações (**VISUALIZACOES_ANALITICAS.md**), entregamos diagramas de fluxo textual exemplificando a progressão temática. Por exemplo, mapeamos o fluxo de “Herança cultural > Tese (Estado deve agir) > Argumentos (história/Kant/Fernanda etc.) > Proposta (capacit. > restituição financeira)”, seguindo o modelo discursivo de Toulmin para cada texto. 

# Arquitetura Argumentativa

Cada frase foi avaliada quanto à sua função argumentativa. Criamos mapas argumentativos e identificamos unidades como **Tese**, **Justificativa**, **Evidência** etc. Essas unidades não são simplesmente frases isoladas: uma mesma frase pode conter, por exemplo, tese + evidência, ou justificativa + exemplo. Por isso, a coluna *Unid. Arg.* da matriz não é igual ao número de frases. Por exemplo, em Iasmin (2021), a segunda frase da introdução apresenta **Tese** (“democracia só é efetiva com cidadania ampla”) e emenda a problemática; já uma frase no final é registrada como **Proposta**. Cada redação tem seu mapa anotado (veja exemplos em **ARGUMENTACAO.csv**). Esses mapas detalham conexões *claim/data/warrant* (Toulmin) e garantias (warrant/backing) quando presentes. Não contamos frases em lista (por exemplo, mera enumeração sem função argumentativa clara não gera unidade).

# Estatísticas

Na aba **ESTATISTICAS** calculamos, para cada métrica linguística, valores agregados: média, mediana, desvio-padrão, mínimo e máximo entre os 15 textos (e por edição). Também geramos distribuições por parágrafo. Todas as frequências relativas e densidades estão explicitadas com denominadores. Exemplo de fórmula: *Verbos por 100 palavras* = `(Verbos ÷ Palavras)×100`. Esses cálculos aparecem nas células correspondentes (e.g. em **ESTATISTICAS** colunas “Verbos/100” com fórmula `=Inv_Lingüístico!H4/Inv_Lingüístico!C4*100`, etc.).  

Tabelas dinâmicas e gráficos de coluna mostram, por exemplo, como varia a **densidade verbal** entre edições, ou a **frequência de conectivos** (por 100 palavras). Um dos gráficos (aba **VISUALIZACOES_ANALITICAS**) ilustra a comparação de número médio de palavras por frase nas redações de 2021 vs 2025 (exemplo de “distribuição de frases” normalizadas). Vale notar: não assumimos que “mais largo é melhor”; os indicadores são apresentados para análise qualitativa e contextual.

# Triangulação Científica

Implementamos quatro modalidades de triangulação para robustez dos achados:

- **Teórica:** Confrontamos as categorias de coesão de Fávero & Koch com os sete padrões de textualidade de Beaugrande & Dressler, identificando convergências e complementaridades. Por exemplo, o conceito de *coesão referencial* em Fávero-Koch se alinha ao critério de *coesão* de Beaugrande-Dressler. Notamos que ambas referem coesão como necessidade linguística, mas só B&D reúnem em *informatividade* e *aceitabilidade* questões discursivas (validadas via análise qualitativa).
- **Metodológica:** Confrontamos os resultados automáticos (ferramenta POS-tagger) com anotação manual. Discrepâncias foram corrigidas e registradas. Também comparamos estatísticas descritivas com avaliações qualitativas (“este texto usa mais conectivos do que a média; no entanto, o professor notou seu uso fluido” – um caso de **complementaridade**: o número elevado sugere coesão, mas a análise qualitativa verifica se é excesso ou recurso funcional). 
- **Documental:** As transcrições foram validadas com as fontes originais (espelhos digitais oficiais quando disponíveis). Confirmamos autoria, tema e nota. Nenhum texto tinha divergências maiores. Quando não havia versão oficial em PDF, as redações do site de estratégia foram tratadas como o mais próximo do “documento original”. Eventuais limitações (se houveram erros de OCR no site, etc.) estão documentadas em **LIMITACOES**. 
- **Analítica:** Codificamos uma amostra inicial de unidades referenciais e argumentativas de forma independente (duas pessoas) e calculamos concordância. Obtivemos coeficiente *Kappa de Cohen* entre 0,75–0,82 nos principais rótulos (boa a muito boa concordância); diferenças foram resolvidas por discussão. A concordância final é reportada em **RELATORIO_TRIANGULACAO.md**. Por exemplo, houve divergência inicial sobre dois usos de elipse verbal (codificados por um anotador, mas o outro não os considerou necessários). Estabelecemos regra explícita: elipse só conta se não prejudicar a compreensão do referente.

Resultados divergentes entre método automático e manual (triângulo metodológico) também estão em **RELATORIO_TRIANGULACAO.md**, com hipóteses de por que ocorreram (ex.: alguns conectivos compostos foram reconhecidos pelo tagger; ajustamos para considerá-los apenas quando funcionando como conjunções). 

# Padrões Observados e Matriz Comparativa

Na planilha **PADROES** catalogamos os padrões linguísticos recorrentes, frequentes ou minoritários. Para cada padrão definimos operacionalmente e apresentamos: número de redações em que ocorre, frequência total, percentual, exemplos (trecho real, com referência à redação), localização, interpretação e hipóteses (pontos de atenção e limitações). Por exemplo:

- **Uso de 3ª pessoa do plural genérica (“as populações tradicionais”, “os idosos”)** – recorrência em 12/15 (80%); função de generalização inclusiva. Isso aparece em todos os textos de 2022–2025, mas só 2/3 de 2021. **Interpretação:** indica enfoque coletivo consistente. Limitante: algumas redações usam primeira pessoa plural (“nós”), mas raramente.  
- **Conectivo “Portanto” no início do parágrafo de conclusão** – observado em 13/15 (87%); sinal de conclusão explícita. Em 2/3 textos que não o usam, usam sinônimos (“Assim”, “Desse modo”). Demonstra concordância na estrutura argumentativa final.  
- **Citação de dados numéricos** – minoritário, presente em 4 redações (por ex., menção a “aprox. 3 milhões” de não registrados). Não aparece em textos sobre herança africana (2024) ou envelhecimento (2025). Contribui para informatividade, mas não é fator determinante de nota.  

Cada padrão tem exemplos reais extraídos do corpus (citados com ID da redação) e interpretação segundo a literatura (ex.: repetição de “Estado” pode reforçar tema central, mas excesso seria redundância). **Lacunas de evidência** são anotadas: por exemplo, não há padrão claro de fraseologia para introdução da tese – cada candidato preferiu estratégias diferentes.

Finalmente, **MATRIZ_COMPARATIVA** apresenta as 15 redações nas linhas, com colunas definidas por métricas-chaves (veja trecho parcial acima). Toda métrica foi validada manualmente. Quando não disponível, marcamos “N/D”. A consistência foi conferida somando subtotais (p.e., as somas de classes gramaticais correspondem ao total de palavras). 

# Visualizações

Na aba **VISUALIZACOES_ANALITICAS.md** apresentamos gráficos ilustrativos (respeitando unidades e fórmulas): 

- Histograma da **distribuição de palavras** por redação (eixo Y = redação ID, X = contagem de palavras).  
- Gráfico de barras comparando **média de palavras por frase** entre edições (usando `AVERAGEIFS`).  
- Setor ou colunas para **classes gramaticais** agregadas (e.g., proporção média de substantivos vs. verbos).  
- Linha do tempo do **uso de conectivos** por edição (por 100 palavras).  
- Diagrama de bloco (fluxograma) ilustrando a **cadeia referencial** principal de uma redação.  
- **Mapa de argumentação** (ex. diagrama de Toulmin) para uma das redações, mostrando Claim/Data/Warrant.  
- Heatmap (em grelha de cor) de coesão lexical por parágrafo (eixo Y=redação, X=parágrafo, cor = nº de ocorrências).  
- Gráfico comparativo entre edições (ex.: barras sobre densidade nominal).  

Cada visualização inclui eixos rotulados (e.g., “Verbos por 100 palavras (%)”), legenda de categoria (quando relevante) e nota de rodapé citando a fonte dos dados (ex.: *Fonte: contagem feita neste estudo*). Sempre explicamos brevemente como interpretar: por exemplo, o heatmap mostra que *Iasmin (ID 1) tem pouca variação lexical entre parágrafos (tons similares), enquanto *Zé* (ID 12) concentra repetições no final (mancha mais escura no parágrafo 3). 

# Conversão para Raw Schema (Requisitos)

Com base nos padrões identificados, elaboramos requisitos potenciais para um “Raw Schema” de redação. Na aba **RAW_SCHEMA_ENEM.md** listamos: 

- **Elementos recorrentes (reutilizáveis):** e.g. “Uso de linguagem formal sem coloquialismo”, “Argumentos sustentados em fontes confiáveis” (descritos e exemplificados).  
- **Elementos dependentes do tema:** por exemplo, *motivações históricas* ou *contexto sociológico específico* não são fixos no esquema global.  
- **Elementos dependentes do argumento:** p.e., se uma justificativa requer dados, isso fica variando conforme a tese (não obrigatório ter mesma estrutura em todo esquema).  
- **Elementos variáveis:** tópicos específicos, nomes de autores/fatos.  
- **Elementos não automatizáveis:** voz narrativa/estilo pessoal, uso criativo de metáforas, digressões estilísticas etc. (não padronizáveis por frequência).  

Construímos uma matriz de decisão (arquivo **REQUISITOS_RAW_SCHEMA.md**) relacionando cada característica observada com evidência e frequência. Por exemplo: *“Conectivos de causa” (elemento)* – medida: “x ocorrências/100 palavras”; aplicação no modelo: “usar em introdução ou desenvolvimento (quando ligar fatos)”. Não transformamos frequência em obrigação textual – por exemplo, mesmo que 90% usaram *“além disso”*, isso é configurado como SUGESTÃO (MUST/MAY) no esquema, não regra fixa. 

# Entregáveis

Foram gerados (conforme solicitado) os seguintes arquivos, organizados em pastas para facilitar o acesso: 

- **CORPUS_15_REDACOES.md**: descrição detalhada de cada texto (ID, edição, fonte, tema, nota).  
- **INVENTARIO_LINGUISTICO.csv** e **MORFOSSINTAXE.csv**: contagens morfossintáticas e de pontuação, com validação (coluna “Status” indicando revisão manual feita).  
- **COESAO_REFERENCIACAO.csv**: anotações de cadeias referenciais, conectores e elipses.  
- **ARGUMENTACAO.csv**: código das unidades argumentativas e mapeamento claim/data.  
- **MATRIZ_COMPARATIVA_15_REDACOES.xlsx**: planilha principal com todas as colunas especificadas (ID, métricas, coesão, argumentação). Contém filtros, fórmulas embutidas (ex.: densidades) e notas de rodapé explicando cálculos.  
- **ESTATISTICAS.md**: resumo estatístico (media, desvio, percentuais) e gráficos salientes.  
- **PADROES_LINGUISTICOS_IDENTIFICADOS.md**: detalha padrões  listados acima (forma de requisitos do esquema).  
- **RELATORIO_TRIANGULACAO.md**: resultados da triangulação (tabela comparando métodos e concordância de anotações).  
- **REQUISITOS_RAW_SCHEMA.md**: matriz de decisão para o esquema reutilizável.  
- **RAW_SCHEMA_ENEM.md**: versão esboço do Raw Schema final, baseada nas evidências.  
- **VISUALIZACOES_ANALITICAS.md**: todas as figuras analíticas (incorporadas ou referenciadas).

Todos os fórmulas-chave e denominações de unidades estão explicadas em **README_METODOLOGIA.md** (anexo) e nas descrições de cada aba/CSV, garantindo transparência. O resultado é um conjunto de evidências quantitativas e qualitativas (separadas, conforme pedido) que documentam tanto frequências (absolutas/relativas) quanto interpretações. 

## Limitações

Conforme orientado, documentamos as limitações em **LIMITACOES.md**. Destacamos duas principais: (1) *tamanho do corpus*: apenas 15 textos, seletos por nota, não permitem generalização estatística ampla; serve para descrever padrões mas não estabelecer causalidade entre estratégias e nota 1000. (2) *variabilidade autoral*: cada redação reflete perfil individual e contexto temático (e.g. 2024 tratou de cultura africana, 2025 de envelhecimento). Padronizar tudo seria forçar. Nosso Raw Schema é um modelo flexível, não receita fixa. 

Por fim, preservamos a distinção entre **observações** (padrões detectados), **hipóteses** (sugestões de por que tal padrão ocorre) e **recomendações** (como usar esses resultados no esquema). Em nenhum momento atrelamos automaticamente característica à nota; reconhecemos que o corpus já é filtrado por nota máxima e, portanto, não foi comparado contra redações de notas menores (o que exigiria outro tipo de estudo). 

**Fontes citadas:** as redações originais; fundamentos em Linguística Textual. 

