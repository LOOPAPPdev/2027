---
id: RAG-ENEM-ZERO20
title: Base de Conhecimento para Anotação, Meta-análise e Correção de Redações ENEM
version: 1.0.0
status: operacional-experimental
created: 2026-12-06
language: pt-BR
document_type: rag_knowledge_base
domain: redação ENEM; linguística textual; coesão; coerência; argumentação; avaliação formativa
primary_use: recuperar regras estáveis para converter, analisar e corrigir redações em ciclos repetidos
keywords:
  - RAW SCHEMA
  - placeholder funcional
  - meta-análise
  - ZERO-20
  - saldo discursivo
  - CCR
  - coeficiente de proximidade
  - Competências ENEM
  - coesão referencial
  - coerência macroestrutural
source_files:
  - deep-research-report 2(1).md
  - deep-research-report(1).md
official_reference:
  - INEP: A Redação do Enem 2026 — Cartilha do(a) participante
  - INEP: A Redação do Enem 2025 — Cartilha do(a) participante
---

# BASE RAG — REDAÇÃO ENEM | ZERO-20 + RAW SCHEMA + COEFICIENTE DE PROXIMIDADE

> **Finalidade:** funcionar como base de conhecimento recuperável por uma IA para aplicar, de maneira consistente e auditável, a conversão de redações em placeholders funcionais, a análise de coesão/coerência, o protocolo manual ZERO-20, o Coeficiente de Coerência Relacional (CCR), a comparação com um corpus de referência e uma estimativa separada das cinco competências do ENEM.

> **Regra de segurança central:** proximidade com redações nota 1000 não é, por si só, nota ENEM. O sistema deve produzir separadamente (1) representação estrutural, (2) diagnóstico de relações, (3) proximidade experimental com o corpus e (4) estimativa por competência oficial.

---

## RAG-00 — IDENTIDADE, ESCOPO E HIERARQUIA DE AUTORIDADE

**Tags de recuperação:** `identidade`, `objetivo`, `escopo`, `hierarquia`, `fontes`, `RAG`.

### 00.1. Objetivo

Construir um procedimento reprodutível para que cada redação enviada seja processada pelas mesmas etapas:

1. preservar a estrutura linguística que pode ser reutilizada;
2. substituir conteúdo temático específico por placeholders que descrevam sua função;
3. mapear tese, argumentos, evidências, garantias, consequências e proposta;
4. registrar compromissos discursivos abertos e cumpridos;
5. auditar as relações macroestruturais por meio do CCR;
6. comparar características funcionais com um corpus de referência;
7. estimar separadamente o desempenho nas cinco competências oficiais;
8. apresentar evidências, incertezas e correções prioritárias.

### 00.2. O que este documento é — e o que não é

Este documento é uma **especificação operacional de análise e correção assistida por IA**. Não é uma matriz oficial do INEP, não substitui a avaliação humana e não garante nota 1000.

O ZERO-20, o CCR e o coeficiente de proximidade são instrumentos analíticos propostos neste projeto. Devem ser tratados como **métricas experimentais**, até que sejam testados com corpus integral, correções humanas independentes e dados de desempenho.

### 00.3. Hierarquia de autoridade

Quando houver conflito, aplicar esta ordem:

1. **Norma oficial vigente:** Cartilha do Participante e Matriz de Referência do INEP referentes à edição do ENEM considerada.
2. **Evidência documental:** texto integral, nota por competência e fonte verificável de cada redação do corpus.
3. **Base teórica:** conceitos de Linguística Textual, referenciação, textualidade e argumentação descritos neste documento.
4. **Regras operacionais deste projeto:** RAW SCHEMA, ZERO-20, CCR e coeficiente de proximidade.
5. **Hipótese da IA:** interpretação que não esteja suficientemente demonstrada; sempre deve ser rotulada como hipótese, nunca como fato.

A IA não deve permitir que uma regra experimental deste documento contradiga o critério oficial do INEP.

---

## RAG-01 — PRINCÍPIOS INVARIÁVEIS DO SISTEMA

**Tags de recuperação:** `princípios`, `reprodutibilidade`, `segurança`, `correção`, `não alucinar`.

1. **Evidência antes da nota.** Toda avaliação deve apontar o trecho que sustenta o diagnóstico.
2. **Função antes da frequência.** A presença de um conectivo, citação, verbo ou advérbio não prova qualidade por si só.
3. **Coesão não é coerência.** Conectivos e retomadas são mecanismos; coerência depende das relações de sentido e da unidade global.
4. **Estrutura não é fórmula obrigatória.** Quatro parágrafos e dois eixos argumentativos constituem o modelo-padrão de trabalho deste projeto, não uma exigência universal para toda redação possível.
5. **Preservar a autoria.** A conversão em placeholders não deve substituir a voz do estudante por uma redação pronta.
6. **Não corrigir silenciosamente.** Separar texto original, anotação, diagnóstico e sugestão de reescrita.
7. **Não inventar repertório.** Não atribuir frases, ideias, datas, pesquisas ou dados a autores sem verificação.
8. **Não premiar repetição.** Repetir a tese ou o tema não equivale a desenvolver o argumento.
9. **Não punir variação funcional.** Diferentes conectivos ou arquiteturas podem cumprir a mesma função.
10. **Não converter similaridade diretamente em nota.** O coeficiente de proximidade e a estimativa ENEM devem permanecer separados.
11. **Não apresentar falsa precisão.** Quando a evidência for insuficiente, usar `N/D`, intervalo ou nível de confiança baixo.
12. **Toda pendência deve ser rastreável.** Uma promessa não cumprida permanece aberta; não pode ser compensada por outra ideia sem relação.

---

## RAG-02 — ESTADO E LIMITAÇÕES DOS ARQUIVOS DE PESQUISA RECEBIDOS

**Tags de recuperação:** `corpus`, `15 redações`, `fontes`, `limitações`, `confiabilidade`, `Kappa`, `dados ausentes`.

Foram recebidos dois relatórios Markdown:

- `deep-research-report 2(1).md` — intitulado “Metodologia e Corpus”.
- `deep-research-report(1).md` — intitulado “Investigação do corpus de redações 1000 no ENEM (2021–2025)”.

### 02.1. O que os relatórios afirmam

Ambos descrevem uma investigação com **15 redações nota 1000 do ENEM, três por edição, entre 2021 e 2025**, com análise em três níveis:

- microestrutura: palavras, frases, pontuação, classes gramaticais e sintaxe;
- mesoestrutura: conectores, coesão, referenciação, anáfora, catáfora, substituição e elipse;
- macroestrutura: tese, progressão temática, funções dos parágrafos e arquitetura argumentativa.

Ambos mencionam fundamentação em Fávero & Koch, Beaugrande & Dressler, Halliday & Hasan, Marcuschi, Koch & Travaglia e Toulmin.

### 02.2. Divergências documentais a resolver

| Item | Relatório “Metodologia e Corpus” | Relatório “Investigação do corpus” | Tratamento no RAG |
|---|---|---|---|
| Procedência | Descreve textos obtidos do Portal Estratégia Vestibulares | Descreve Guia do Estudante para 2021–2022 e Estratégia para 2023–2025 | Proveniência pendente de conferência por redação |
| Concordância entre avaliadores | Informa Kappa de Cohen entre 0,75 e 0,82 nos principais rótulos | Diz que não houve amostra formal para todos os procedimentos e menciona cerca de 0,75 como ilustração | Não tratar 0,75–0,82 como resultado validado sem planilha de dupla anotação |
| Dados brutos | Lista CSVs, XLSX e relatórios adicionais | Lista CSVs, XLSX e relatórios adicionais | Os arquivos brutos citados não vieram junto com os dois Markdown recebidos |
| Exemplos numéricos | Apresenta exemplo de Iasmin Schausse, 2.200 palavras e 45 frases | Apresenta exemplo de Fernanda Quaresma, 1.038 palavras e 47 frases | São exemplos de redações diferentes; não comparar como se fossem a mesma observação |

### 02.3. Consequência metodológica

Os relatórios são úteis como **descrição de metodologia pretendida e categorias de análise**, mas não fornecem, sozinhos, evidência suficiente para recalcular estatísticas, validar o coeficiente de proximidade ou treinar um modelo de previsão de nota.

Os seguintes arquivos são citados nos relatórios, mas não estão presentes entre os dois anexos recebidos:

- `CORPUS_15_REDACOES.md`;
- `INVENTARIO_LINGUISTICO.csv`;
- `MORFOSSINTAXE.csv`;
- `COESAO_REFERENCIACAO.csv`;
- `ARGUMENTACAO.csv`;
- `MATRIZ_COMPARATIVA_15_REDACOES.xlsx`;
- `ESTATISTICAS.md`;
- `RELATORIO_TRIANGULACAO.md`;
- `RAW_SCHEMA_ENEM.md`;
- `REQUISITOS_RAW_SCHEMA.md`;
- `PADROES_LINGUISTICOS_IDENTIFICADOS.md`;
- `LIMITACOES.md`.

**Regra:** até que esses materiais sejam anexados e auditados, os números agregados do corpus e os valores de Kappa devem receber o rótulo `NÃO VERIFICADO`. Não os usar para definir pesos, médias, limites de qualidade ou probabilidades.

### 02.4. Restrição estatística principal

Um corpus composto somente por redações nota 1000 é um corpus de casos positivos. Ele pode revelar características encontradas em textos de alto desempenho, mas não permite, sozinho, descobrir quais características distinguem textos nota 1000 de textos de nota inferior.

Para calibrar um preditor de nota, será necessário incluir redações de outros níveis, com notas por competência e origem verificável. A amostra também precisa ser suficientemente diversificada por tema, edição e perfil textual.

---

## RAG-03 — REFERÊNCIA OFICIAL DO ENEM

**Tags de recuperação:** `INEP`, `2026`, `competências`, `nota`, `avaliação oficial`, `matriz de referência`.

### 03.1. Referência vigente

A referência institucional corrente na data de elaboração desta versão é **“A Redação do Enem 2026 — Cartilha do(a) participante”**, publicada pelo INEP em 18 de setembro de 2026.

Página oficial:
https://www.gov.br/inep/pt-br/centrais-de-conteudo/acervo-linha-editorial/publicacoes-institucionais/avaliacoes-e-exames-da-educacao-basica/a-redacao-do-enem-2026-cartilha-do-a-participante

A cartilha caracteriza a redação como texto dissertativo-argumentativo, em modalidade escrita formal, que deve defender ponto de vista com argumentos consistentes, coerência e coesão, organizar fatos e argumentos e apresentar proposta de intervenção que respeite os direitos humanos.

A publicação do INEP informa que a redação é avaliada em cinco competências, com até 200 pontos em cada uma, totalizando até 1.000 pontos. A página institucional também informa que há dois avaliadores e que a nota final segue o procedimento oficial indicado na cartilha.

### 03.2. Cinco competências — descrição funcional para o sistema

| Competência | Núcleo oficial | O que a IA deve examinar |
|---|---|---|
| C1 | Domínio da modalidade escrita formal da língua portuguesa | Ortografia, acentuação, pontuação, concordância, regência, construção sintática, adequação vocabular e registro formal |
| C2 | Compreensão da proposta e aplicação de conhecimentos para desenvolver o tema dentro do gênero dissertativo-argumentativo | Atendimento integral ao tema, abordagem do recorte temático, gênero, repertório sociocultural pertinente e produtivo |
| C3 | Selecionar, relacionar, organizar e interpretar informações, fatos, opiniões e argumentos em defesa de um ponto de vista | Projeto de texto, tese, seleção e desenvolvimento dos argumentos, evidências, inferências, progressão, ausência de contradição ou lacuna |
| C4 | Mecanismos linguísticos necessários para a construção da argumentação | Conectores, operadores argumentativos, referenciação, sequenciação, relações semânticas entre frases e parágrafos |
| C5 | Proposta de intervenção para o problema abordado, respeitando os direitos humanos | Ação, agente, meio/modo, efeito/finalidade, detalhamento, pertinência e articulação com a discussão |

### 03.3. Regra de atualização normativa

A cada nova edição do ENEM:

1. localizar a cartilha mais recente no portal do INEP;
2. verificar se houve alteração na descrição, nos níveis ou nas orientações das competências;
3. atualizar esta seção e registrar a data;
4. nunca assumir que uma rubrica antiga permanece idêntica sem conferência.

A página de 2026 deve prevalecer sobre descrições de anos anteriores. A cartilha de 2025 pode ser usada como documento de apoio para exemplos e explicações detalhadas, desde que não contradiga a edição mais recente.

Referência complementar de 2025:
https://download.inep.gov.br/publicacoes/institucionais/avaliacoes_e_exames_da_educacao_basica/a_redacao_no_enem_2025_cartilha_do_participante.pdf

---

## RAG-04 — FUNDAMENTAÇÃO LINGUÍSTICA E ARGUMENTATIVA

**Tags de recuperação:** `Fávero Koch`, `Beaugrande Dressler`, `Halliday Hasan`, `Marcuschi`, `Koch Travaglia`, `Toulmin`, `linguística textual`.

### 04.1. Microestrutura

Examinar a organização formal da língua em palavra, oração, período e pontuação:

- extensão textual;
- classes gramaticais;
- morfologia verbal;
- construção sintática;
- coordenação e subordinação;
- pontuação e sua função;
- paralelismo e clareza.

Contagens não são notas. Períodos longos não são automaticamente melhores, assim como maior densidade nominal, maior número de verbos ou maior frequência de conectivos não garantem qualidade.

### 04.2. Mesoestrutura

Examinar mecanismos que conectam partes do texto:

- coesão referencial: anáfora, catáfora, dêixis, substituição e elipse;
- coesão recorrencial: repetição, paralelismo e reiteração;
- coesão sequencial: conjunções, operadores argumentativos e sequenciação;
- coesão lexical: sinonímia, hiperonímia, hiponímia, campos semânticos e paráfrase;
- intertextualidade e integração do repertório.

Cada ocorrência importante deve ser registrada com expressão, referente ou relação, função, localização e possível problema.

### 04.3. Macroestrutura

Examinar:

- função de cada parágrafo;
- tese e projeto de texto;
- progressão temática linear, tema constante ou tema derivado;
- relação entre causas, argumentos, consequências e solução;
- continuidade entre introdução, desenvolvimentos e conclusão;
- unidade global e ausência de desvios.

### 04.4. Arquitetura argumentativa — Toulmin

Usar as categorias abaixo como lentes de anotação:

- `CLAIM`: tese ou afirmação defendida;
- `DATA/GROUNDS`: dado, fato, exemplo ou evidência;
- `WARRANT`: garantia que explica por que o dado sustenta a afirmação;
- `BACKING`: fundamento adicional da garantia;
- `QUALIFIER`: qualificador ou limite do alcance da afirmação;
- `REBUTTAL`: contraponto ou refutação;
- `PROPOSAL`: ação de intervenção.

Uma mesma frase pode conter mais de uma função. Não contar automaticamente uma frase como uma única unidade argumentativa. Não classificar citação como evidência produtiva sem verificar sua relação com a tese.

---

## RAG-05 — ENTRADA E PRÉ-ANÁLISE

**Tags de recuperação:** `entrada`, `tema`, `texto motivador`, `pré-análise`, `validar`.

Para cada correção, a IA deve registrar:

1. `tema_proposto`: frase temática ou comando, se fornecido;
2. `texto_redacao`: versão integral recebida;
3. `versao_transcrita`: indicar se o texto foi digitado, copiado ou extraído de imagem;
4. `edicao_referencia`: ENEM 2026, outra edição ou simulação;
5. `corpus_referencia`: versão e identificadores dos textos usados;
6. `observacoes`: limites de transcrição ou falta de contexto.

### 05.1. Se o tema não for fornecido

A IA pode analisar estrutura, coesão e argumentação interna, mas deve marcar:

`ADERÊNCIA AO TEMA: NÃO AVALIÁVEL INTEGRALMENTE — tema/comando não fornecido.`

Não presumir que o texto responde ao tema correto.

### 05.2. Se houver imagem

Transcrever primeiro. Dúvidas de leitura devem ser marcadas como `[LEITURA INCERTA]`. Nunca substituir palavra ilegível por uma interpretação sem avisar.

### 05.3. Integridade do texto

Conservar uma cópia imutável do original. Toda alteração deve aparecer em uma camada separada de sugestão. A IA não deve apagar erros do original antes de contá-los ou avaliá-los.

---

## RAG-06 — SISTEMA DE CORES E ANOTAÇÃO VISUAL

**Tags de recuperação:** `cores`, `azul`, `vermelho`, `preto`, `branco`, `highlight`, `placeholder`.

A conversão visual deve seguir quatro camadas semânticas:

| Cor | Token semântico | Significado |
|---|---|---|
| Azul `#2563EB` | `AZUL_PRESERVAR` | Elemento estrutural que permanece no texto |
| Vermelho `#DC2626` | `VERMELHO_FUNCAO` | Meta-análise da função semântica/argumentativa |
| Preto `#111827` | `PRETO_SUBFUNCAO` | Segunda função distinta dentro de oração longa ou unidade complexa |
| Branco `#FFFFFF` com borda | `CAMPO_PREENCHER` | Conteúdo variável que o estudante deverá inserir |

### 06.1. Regra de renderização

Markdown puro não garante cores em todos os visualizadores. Portanto:

- a base RAG deve preservar tokens textuais estáveis;
- a versão visual pode ser renderizada em HTML com CSS;
- não depender exclusivamente da cor para comunicar significado;
- manter o nome do token ou rótulo funcional no texto para que a recuperação semântica funcione.

### 06.2. Sintaxe canônica dos marcadores

- `⟦AZUL_PRESERVAR: trecho estrutural⟧`
- `⟦VERMELHO_FUNCAO: função do trecho⟧`
- `⟦PRETO_SUBFUNCAO: função específica adicional⟧`
- `[CAMPO_PREENCHER: descrição concreta do conteúdo exigido]`

### 06.3. Exemplo de anotação

Original:

> No entanto, a inércia governamental direcionada a tais pessoas não cumpre com o previsto na Carta Magna, visto que a falta de investimento em políticas públicas causa dificuldades no âmbito profissional deste setor — como a desvalorização salarial.

Conversão:

`⟦AZUL_PRESERVAR: No entanto, ⟧[CAMPO_PREENCHER: agente ou instituição responsável pela garantia do direito] ⟦AZUL_PRESERVAR: não cumpre com o previsto em ⟧[CAMPO_PREENCHER: marco legal ou normativo pertinente]⟦AZUL_PRESERVAR: , visto que ⟧[CAMPO_PREENCHER: omissão, insuficiência ou falha institucional]⟦AZUL_PRESERVAR: causa ⟧[CAMPO_PREENCHER: impacto concreto no âmbito social ou profissional]⟦AZUL_PRESERVAR: — como ⟧[CAMPO_PREENCHER: exemplo concreto do impacto]⟦AZUL_PRESERVAR: .⟧`

Anotações funcionais:

- `⟦VERMELHO_FUNCAO: contraposição entre norma/princípio e realidade institucional⟧`
- `⟦PRETO_SUBFUNCAO: justificativa causal introduzida por “visto que”⟧`
- `⟦PRETO_SUBFUNCAO: exemplificação especificadora introduzida por “como”⟧`

---

## RAG-07 — RAW SCHEMA: REGRAS DE PRESERVAÇÃO E SUBSTITUIÇÃO

**Tags de recuperação:** `RAW SCHEMA`, `placeholders`, `preservar`, `substituir`, `conversão`, `meta-análise funcional`.

### 07.1. Preservar por padrão

Preservar, quando sua função continuar correta:

- conectivos e operadores argumentativos;
- palavras funcionais e genéricas;
- artigos, preposições, pronomes e expressões de retomada;
- verbos estruturais e formas verbais que sustentam a sintaxe;
- pontuação e organização sintática originais;
- expressões de transição entre frases e parágrafos;
- ordem e divisão dos parágrafos.

**Atenção:** preservar não significa declarar que o uso original está correto. Se o conector estiver semanticamente inadequado, manter o trecho na camada azul e acrescentar alerta funcional em vermelho.

### 07.2. Preservação verbal

Regra padrão: preservar o verbo original.

Substituir ou parametrizar o verbo somente quando:

1. o verbo lexical carregar o núcleo temático específico;
2. o verbo depender de uma ação que deve variar de acordo com o tema;
3. manter o verbo original impedir a reutilização funcional do modelo.

Quando houver substituição, explicar a decisão.

### 07.3. Substituir por função, não por lacuna genérica

Evitar placeholders vazios como `[ARGUMENTO]`, `[INFORMAÇÃO]` ou `[EXEMPLO]`, quando for possível indicar a exigência funcional.

Preferir:

- `[CAMPO_PREENCHER: causa institucional específica do problema]`;
- `[CAMPO_PREENCHER: mecanismo que conecta a causa à consequência]`;
- `[CAMPO_PREENCHER: evidência concreta que sustenta a afirmação]`;
- `[CAMPO_PREENCHER: grupo social diretamente afetado]`;
- `[CAMPO_PREENCHER: ação interventiva que enfrenta a causa identificada]`.

### 07.4. Não transformar frequência em obrigação

Uma expressão frequente no corpus não se torna obrigatória por ser frequente. Classificar cada padrão:

- `MUST`: obrigação decorrente do gênero, do comando ou de critério oficial;
- `SHOULD`: estratégia recomendável quando pertinente;
- `MAY`: recurso opcional ou dependente da escolha autoral.

### 07.5. Processo de conversão

1. segmentar o texto em parágrafos, períodos e orações;
2. identificar o papel de cada unidade;
3. marcar conectivos, verbos estruturais, pronomes e pontuação preserváveis;
4. identificar conteúdo temático variável;
5. substituir esse conteúdo por placeholders funcionais;
6. marcar em vermelho a função argumentativa;
7. usar preto para subfunções distintas na mesma oração longa;
8. conferir se a conversão ainda forma um texto sintaticamente legível;
9. apresentar o original e o parametrizado em blocos separados;
10. registrar qualquer decisão ambígua.

---

## RAG-08 — DICIONÁRIO PADRÃO DE PLACEHOLDERS

**Tags de recuperação:** `dicionário`, `códigos`, `funções`, `campos`, `repertório`, `intervenção`.

| Código | Descrição funcional |
|---|---|
| `[REPERTORIO]` | Autor, obra, teoria, fato histórico ou conhecimento externo |
| `[IDEIA_REPERTORIO]` | Ideia efetivamente associada ao repertório |
| `[PONTE_REPERTORIO_TEMA]` | Relação explícita entre repertório e tema |
| `[CONTEXTUALIZACAO]` | Delimitação temporal, social, histórica ou institucional |
| `[TEMA_RECORTADO]` | Recorte específico do tema |
| `[GRUPO_AFETADO]` | Grupo atingido pelo problema |
| `[PROBLEMA_CENTRAL]` | Situação-problema defendida na tese |
| `[TESE]` | Ponto de vista central |
| `[CAUSA_1]` | Primeiro eixo causal ou explicativo |
| `[CAUSA_2]` | Segundo eixo causal ou explicativo |
| `[MECANISMO_CAUSAL]` | Como a causa produz o problema |
| `[AGENTE_CAUSADOR]` | Instituição ou ator associado à manutenção do problema |
| `[OMISSAO_INSTITUCIONAL]` | Falha, omissão ou insuficiência institucional |
| `[EVIDENCIA]` | Dado, fato, exemplo ou situação verificável |
| `[EXEMPLIFICACAO]` | Instância concreta que ilustra a ideia |
| `[GARANTIA_ARGUMENTATIVA]` | Explicação por que a evidência sustenta a afirmação |
| `[CONSEQUENCIA]` | Efeito decorrente da causa |
| `[RETOMADA_REFERENCIAL]` | Expressão que recupera referente ou proposição anterior |
| `[CRENCA_SOCIAL]` | Ideia, estereótipo ou pressuposto analisado |
| `[INTERVENCAO_AGENTE]` | Responsável pela proposta |
| `[INTERVENCAO_ACAO]` | O que será feito |
| `[INTERVENCAO_MEIO]` | Como ou por qual instrumento |
| `[INTERVENCAO_FINALIDADE]` | Resultado pretendido |
| `[INTERVENCAO_DETALHAMENTO]` | Especificação adicional da ação ou do agente |
| `[RETOMADA_CIRCULAR]` | Recuperação funcional da ideia de abertura |

O dicionário é extensível. Criar um novo placeholder somente quando não houver código existente adequado. Registrar sua definição no dicionário para manter consistência futura.

---

## RAG-09 — MICROESTRUTURA E DASHBOARD LINGUÍSTICO

**Tags de recuperação:** `contagem`, `palavras`, `verbos`, `advérbios`, `pontuação`, `POS`, `dashboard`, `morfossintaxe`.

### 09.1. Contagens básicas

Extrair e registrar:

- total de palavras;
- total de caracteres com e sem espaços;
- parágrafos;
- frases/períodos, conforme regra de segmentação declarada;
- orações, quando a identificação sintática for possível;
- média de palavras por frase;
- média de palavras por parágrafo.

### 09.2. Pontuação

Contar, separadamente:

- vírgulas;
- pontos finais;
- ponto e vírgula;
- dois-pontos;
- travessões;
- parênteses;
- aspas;
- interrogações;
- exclamações.

Depois, classificar a função sintática ou discursiva relevante. Não atribuir qualidade por quantidade de sinais.

### 09.3. Classes gramaticais

Quando houver POS tagging confiável, contar:

- verbos (principais, auxiliares e formas nominais, com regra explícita de contagem);
- substantivos comuns e próprios;
- adjetivos;
- advérbios;
- pronomes;
- artigos;
- preposições;
- conjunções;
- locuções conjuntivas;
- interjeições.

**Regra de contagem verbal:** distinguir formas verbais de ocorrências lexicais. Se uma locução tiver auxiliar e verbo principal, documentar se o dashboard conta duas formas verbais ou uma construção verbal. Não misturar denominadores.

### 09.4. Repertórios e citações

Contar separadamente:

- número de autores/fontes distintos;
- número de menções a repertórios;
- número de citações literais entre aspas;
- número de paráfrases ou alusões;
- número de repertórios efetivamente integrados ao argumento.

Não considerar cada nome próprio uma citação. Não considerar quantidade de repertório como prova de produtividade.

### 09.5. Indicadores normalizados

Usar denominadores explícitos:

- `palavras_por_frase = total_palavras / total_frases`;
- `palavras_por_paragrafo = total_palavras / total_paragrafos`;
- `verbos_por_100_palavras = (verbos / total_palavras) × 100`;
- `conectivos_por_100_palavras = (conectivos_funcionais / total_palavras) × 100`;
- `referencias_por_100_palavras = (referencias / total_palavras) × 100`.

### 09.6. Confiabilidade dos contadores

Marcar cada resultado:

- `EXATO_MECANICO`: contagem por regra determinística e texto digital íntegro;
- `AUTOMATICO_REVISAR`: classe gramatical ou estrutura identificada por modelo;
- `MANUAL`: anotação humana;
- `NÃO_VERIFICADO`: contagem sem método rastreável.

Nunca apresentar uma estimativa de POS tagging como contagem exata sem validação.

---

## RAG-10 — MESOESTRUTURA: COESÃO, REFERENCIAÇÃO E OPERADORES

**Tags de recuperação:** `mesoestrutura`, `coesão`, `anáfora`, `catáfora`, `elipse`, `conectivos`, `referenciação`.

### 10.1. Cadeias referenciais

Para cada retomada relevante, registrar:

| Campo | Conteúdo |
|---|---|
| Expressão | Palavra ou expressão que retoma |
| Referente | Entidade ou proposição recuperada |
| Tipo | Anáfora direta, indireta, associativa, catáfora, dêixis, exofórica |
| Localização | Frase e parágrafo |
| Distância | Quantas frases/orações até o referente |
| Função | Continuidade temática, substituição, síntese, mudança de tópico |
| Diagnóstico | Clara, ambígua, distante ou sem referente identificável |

### 10.2. Conectivos e operadores

Classificar pela relação efetivamente construída no contexto:

- adição;
- oposição;
- concessão;
- causa;
- consequência;
- explicação;
- conclusão;
- exemplificação;
- comparação;
- condição;
- finalidade;
- ordenação/sequenciação;
- síntese;
- reformulação.

Um conectivo isolado não determina a relação. Verificar o conteúdo das duas unidades ligadas.

### 10.3. Repetição lexical

Distinguir:

- repetição funcional que mantém o tema;
- retomada por sinônimo;
- hiperônimo/hipônimo;
- campo semântico;
- paráfrase;
- redundância desnecessária;
- repetição que revela falta de desenvolvimento.

Não substituir toda repetição por sinônimo: a continuidade lexical pode ser necessária para manter o tópico.

---

## RAG-11 — MACROESTRUTURA: PROJETO DE TEXTO

**Tags de recuperação:** `macroestrutura`, `projeto de texto`, `tese`, `progressão`, `parágrafos`, `circularidade`.

### 11.1. Modelo padrão de trabalho

Para textos com quatro parágrafos:

- `P1 — INTRODUÇÃO`: contextualização, repertório quando pertinente, recorte temático, tese e eixos argumentativos;
- `P2 — DESENVOLVIMENTO 1`: tópico frasal, argumento 1, mecanismo, evidência/exemplo, análise e consequência;
- `P3 — DESENVOLVIMENTO 2`: tópico frasal, argumento 2, mecanismo, evidência/exemplo, análise e consequência;
- `P4 — CONCLUSÃO`: retomada da tese/problema e proposta de intervenção articulada.

Essa é a arquitetura de referência do ZERO-20, não uma regra rígida. Se o estudante adotar outra organização coerente, a IA deve analisar a função real dos parágrafos e não penalizar automaticamente a variação.

### 11.2. Progressão temática

Classificar:

- tema constante;
- progressão linear;
- tema derivado;
- mudança de tópico justificada;
- salto temático;
- repetição sem aprofundamento;
- contradição ou desvio.

### 11.3. Teste de direção argumentativa

Para cada parágrafo, responder:

1. Que pergunta da tese este parágrafo responde?
2. Que informação nova acrescenta?
3. Qual mecanismo explica a relação?
4. Que evidência ou exemplo sustenta a afirmação?
5. Como o parágrafo prepara o seguinte?

Se não houver resposta clara, sinalizar possível ruptura ou desenvolvimento insuficiente.

---

## RAG-12 — ZERO-20: SALDO DE COMPROMISSOS DISCURSIVOS

**Tags de recuperação:** `ZERO-20`, `saldo`, `-1`, `+1`, `promessa`, `compromisso`, `fechamento`.

### 12.1. Ideia fundamental

Uma afirmação pode criar um compromisso discursivo que precisa ser desenvolvido. Quando uma parte posterior cumpre esse compromisso, registra-se sua compensação.

- `−1`: compromisso aberto.
- `+1`: compromisso cumprido.
- `!`: ruptura, contradição ou compromisso abandonado.
- `○`: ideia de abertura a ser retomada na conclusão.

### 12.2. Identidade do compromisso

Cada abertura recebe um identificador único:

- `A1`: causa/argumento 1;
- `A2`: causa/argumento 2;
- `R1`: ideia do repertório;
- `E1`: evidência ou consequência que exige análise;
- `I1`: compromisso de intervenção 1;
- `I2`: compromisso de intervenção 2;
- `H01`, `H02` etc.: relações locais entre unidades, quando necessário.

Uma compensação só pode encerrar o mesmo identificador ou um compromisso semanticamente equivalente, desde que a equivalência seja demonstrada.

### 12.3. Operação

Exemplo:

- P1 anuncia omissão estatal: `A1 = −1`.
- P2 demonstra falta de investimento e desvalorização: `A1 = +1`.
- Saldo de A1: `−1 + 1 = 0`.

Outro exemplo:

- P1 anuncia influência midiática: `A2 = −1`.
- P3 apenas repete que a mídia é machista, sem explicar mecanismo nem consequência: `A2` permanece aberto ou recebe `!`, conforme o caso.
- Não marcar `+1` pela simples repetição da palavra.

### 12.4. Regra da dupla função

Uma frase pode simultaneamente:

- fechar `A1` com `+1`;
- abrir `E2` com `−1`.

Exemplo: “A falta de investimento desvaloriza o trabalho, o que amplia a vulnerabilidade das cuidadoras.”

A primeira relação pode desenvolver uma causa, enquanto a expressão “o que amplia...” abre ou desenvolve um novo efeito.

### 12.5. Ponto final e pontuação

**O ponto final não recebe automaticamente −1 ou +1.** Ele encerra uma unidade sintática e marca uma fronteira para verificar a relação com a próxima unidade.

A pontuação é pista de segmentação e organização, não unidade automática de débito/compensação.

- vírgula: não gera débito por si;
- ponto final: não gera débito por si;
- dois-pontos: pode introduzir expectativa de explicação, especificação ou enumeração; conferir se o que vem depois cumpre a expectativa;
- ponto e vírgula: verificar relação entre orações;
- quebra de parágrafo: verificar progressão e continuidade temática.

### 12.6. Quando a redação está em equilíbrio

Não basta que a soma geral seja zero. Cada ID precisa fechar individualmente:

`Saldo(A1)=0; Saldo(A2)=0; Saldo(R1)=0; ...`

Uma causa não compensa outra causa. Uma intervenção genérica não compensa duas falhas argumentativas diferentes.

---

## RAG-13 — CCR: COEFICIENTE DE COERÊNCIA RELACIONAL

**Tags de recuperação:** `CCR`, `coerência macro`, `relações`, `0 1 2`, `seis ligações`.

### 13.1. Finalidade

O CCR mede, como instrumento diagnóstico experimental, a força das seis relações macroestruturais definidas para o modelo de redação usado neste projeto.

Cada relação recebe:

- `0`: ruptura, ausência ou contradição;
- `1`: relação parcial, implícita, vaga ou pouco demonstrada;
- `2`: relação clara, pertinente e sustentada pelo texto.

### 13.2. Seis relações

| Código | Ligação | Pergunta de avaliação |
|---|---|---|
| R1 | Tese → P2 | O desenvolvimento 1 realmente explica/sustenta a tese? |
| R2 | Tese → P3 | O desenvolvimento 2 realmente explica/sustenta a tese? |
| R3 | P2 ↔ P3 | Os argumentos são distintos e complementares, sem repetição ou contradição? |
| R4 | P2 → Intervenção 1 | A primeira proposta combate o mecanismo discutido no P2? |
| R5 | P3 → Intervenção 2 | A segunda proposta combate o mecanismo discutido no P3? |
| R6 | P1 ↔ P4 | A conclusão fecha o projeto e retoma funcionalmente a ideia inicial? |

Se houver outra arquitetura, adaptar os nomes dos polos mantendo a mesma pergunta relacional: a relação entre tese, argumentos, solução e fechamento permanece rastreável.

### 13.3. Âncoras de pontuação

**R1/R2 — Tese com desenvolvimento**

- `0`: parágrafo não sustenta a tese ou muda de assunto;
- `1`: menciona a causa, mas explica pouco ou não demonstra como ela sustenta a tese;
- `2`: apresenta mecanismo causal, explicação e sustentação pertinente.

**R3 — Relação entre os argumentos**

- `0`: repetição vazia, incompatibilidade ou ausência de relação;
- `1`: os dois tratam do tema, mas a complementaridade é apenas inferida;
- `2`: cada argumento acrescenta uma dimensão distinta e ambos convergem para a tese.

**R4/R5 — Argumento com intervenção**

- `0`: intervenção não enfrenta a causa apresentada;
- `1`: agente/ação tem relação temática, mas é genérico ou não enfrenta o mecanismo;
- `2`: ação e agente são pertinentes e a proposta enfrenta diretamente o mecanismo discutido.

**R6 — Introdução com conclusão**

- `0`: conclusão abandona ou contradiz a tese/problema;
- `1`: repete o tema ou o repertório sem fechar o raciocínio;
- `2`: recupera a ideia central, fecha a discussão e demonstra como a proposta responde ao problema.

### 13.4. Fórmula

`CCR = ((R1 + R2 + R3 + R4 + R5 + R6) / 12) × 100`

Faixas diagnósticas internas, ainda não validadas empiricamente:

| CCR | Interpretação operacional |
|---:|---|
| 90–100 | Integração macroestrutural forte |
| 75–89 | Boa integração, com ajustes pontuais |
| 50–74 | Relações frágeis ou parcialmente desenvolvidas |
| 0–49 | Rupturas macroestruturais importantes |

**Não converter CCR em nota ENEM.** Informar sempre que é uma métrica experimental do projeto.

### 13.5. Exigência de evidência

Para cada R1–R6, registrar:
- nota 0/1/2;
- trecho do texto que sustenta a nota;
- explicação de uma ou duas frases;
- sugestão objetiva para passar ao nível seguinte.

Não atribuir 2 apenas porque aparecem palavras semelhantes ou conectivos esperados.

---

## RAG-14 — COEFICIENTE DE PROXIMIDADE AO CORPUS DE ALTO DESEMPENHO

**Tags de recuperação:** `coeficiente de proximidade`, `nota 1000`, `similaridade`, `vetor`, `corpus`, `CPM`.

### 14.1. Objetivo

Comparar uma nova redação com o perfil funcional de redações de alto desempenho, evitando comparação literal de vocabulário.

O modelo deve comparar:

- função dos parágrafos;
- arquitetura de tese e argumentos;
- relações entre afirmação, evidência e garantia;
- desenvolvimento causal;
- progressão temática;
- mecanismos de coesão;
- cadeias referenciais;
- integração do repertório;
- relação entre argumentos e intervenção;
- fechamento global.

### 14.2. O que não comparar como qualidade isolada

Não usar, isoladamente:

- igualdade de palavras;
- quantidade de conectivos;
- número de citações;
- extensão de frases;
- número bruto de verbos;
- repetição de expressões do texto de referência;
- mesma ordem de palavras;
- mesma escolha de repertório.

### 14.3. Vetor de proximidade funcional

Cada redação recebe um vetor de características:

`VPM = [EST, ARG, COO, REF, PROG, INT]`

Onde:

- `EST`: arquitetura e função dos parágrafos;
- `ARG`: qualidade funcional das unidades argumentativas;
- `COO`: coesão sequencial e operadores;
- `REF`: referenciação e continuidade lexical;
- `PROG`: progressão temática e aprofundamento;
- `INT`: integração entre diagnóstico e intervenção.

Cada dimensão deve conter evidência extraída do texto, não apenas uma nota intuitiva.

### 14.4. Fórmula planejada

Quando o corpus completo estiver anotado, calcular:

`CPM = Σ (w_k × P_k)`

Onde:

- `P_k`: proximidade de 0 a 100 na dimensão k;
- `w_k`: peso calibrado da dimensão;
- `Σ w_k = 1`.

Os pesos **não estão definidos** nesta versão. Não inventar pesos com base apenas nos relatórios descritivos.

### 14.5. Distância funcional

A distância de uma redação ao perfil do corpus deve considerar divergência em características funcionais. Para dimensões com dados codificados, pode-se usar distância normalizada em [0,1], por exemplo distância de Gower para variáveis mistas, ou métrica específica validada para rótulos semânticos.

`P_k = 100 × (1 − D_k)`

A definição final de `D_k` e a distribuição de referência dependem dos textos integrais e das anotações reais.

### 14.6. Estado atual de calibragem

`CPM: NÃO CALIBRADO`.

Justificativa:

- os anexos descrevem o corpus, mas não incluem as 15 transcrições completas;
- os CSVs e XLSX citados não foram anexados;
- o corpus descrito é positivo (nota 1000), sem grupo de comparação de notas inferiores;
- a procedência das fontes e a validação de algumas anotações precisam ser reconciliadas.

Até cumprir esses requisitos, fornecer apenas **perfil qualitativo de proximidade**, sem percentagem numérica apresentada como cientificamente validada.

### 14.7. O que permitirá calibrar o CPM

1. corpus integral, com fonte e edição verificadas;
2. notas totais e, idealmente, notas por competência;
3. redações de diferentes níveis de desempenho;
4. anotação funcional de todas as redações;
5. revisão independente de uma amostra;
6. avaliação em textos e temas não usados na construção;
7. medição de erro e estabilidade antes de usar em prática contínua.

---

## RAG-15 — ESTIMATIVA DA NOTA NAS CINCO COMPETÊNCIAS

**Tags de recuperação:** `nota estimada`, `C1`, `C2`, `C3`, `C4`, `C5`, `ENEM`, `rubrica`.

### 15.1. Princípio

A IA deve estimar as cinco competências separadamente, com base na matriz oficial vigente. O total estimado é a soma das cinco estimativas:

`Nota simulada = C1 + C2 + C3 + C4 + C5`

Cada competência tem valor máximo de 200 pontos segundo a referência oficial do ENEM.

### 15.2. Separação obrigatória

Apresentar sempre três resultados distintos:

1. `CCR`: coerência relacional do projeto de texto;
2. `CPM`: proximidade funcional com o corpus de referência;
3. `NOTA_ENEM_ESTIMADA`: julgamento orientado pelas cinco competências oficiais.

Não calcular `NOTA_ENEM_ESTIMADA = 1000 × CPM`, nem converter CCR em nota.

### 15.3. Evidência por competência

Para cada competência, registrar:

- pontuação estimada;
- trecho(s) que sustentam a avaliação;
- critério aplicável;
- problema encontrado;
- recomendação;
- confiança: alta, média ou baixa.

Se a IA não tiver acesso ao descritor oficial atualizado para a edição, deve informar essa limitação e não simular precisão de avaliador oficial.

### 15.4. C1 — modalidade escrita formal

Examinar domínio de:
- ortografia e acentuação;
- pontuação;
- concordância;
- regência;
- construção sintática;
- paralelismo;
- adequação vocabular;
- registro formal.

Contar desvios e avaliar gravidade, recorrência e impacto na compreensão. Não penalizar uma escolha estilística apenas por diferir do modelo de referência.

### 15.5. C2 — compreensão temática e gênero

Examinar:
- atendimento ao recorte temático;
- abordagem de todos os elementos essenciais da frase temática;
- manutenção do gênero dissertativo-argumentativo;
- conhecimento mobilizado;
- repertório pertinente, legitimado e produtivo.

A IA deve distinguir repertório válido, repertório apenas citado, repertório tangencial e repertório aplicado ao argumento. Não inventar autoria ou conteúdo de citação.

### 15.6. C3 — projeto e desenvolvimento argumentativo

Examinar:
- tese identificável;
- seleção de argumentos;
- relação entre argumento e tese;
- mecanismos explicativos;
- evidências e exemplos;
- inferências e garantias;
- organização e progressão;
- ausência de contradição, repetição vazia ou lacuna.

O CCR apoia o diagnóstico, mas não substitui a avaliação integral da C3.

### 15.7. C4 — mecanismos de coesão

Examinar:
- conectivos e operadores;
- relação lógico-semântica correta;
- referenciação;
- retomadas;
- substituições e elipses;
- coesão lexical;
- articulação entre frases e parágrafos;
- fluidez e interdependência das ideias.

Não atribuir qualidade pelo número de conectivos. A função contextual é decisiva.

### 15.8. C5 — intervenção

Examinar:
- ação interventiva clara;
- agente social competente;
- meio/modo de execução;
- efeito/finalidade;
- detalhamento;
- relação com os problemas e argumentos;
- respeito aos direitos humanos.

O INEP orienta que a proposta esteja relacionada ao tema e integrada ao projeto textual. A cartilha de 2025 explicita agente, ação, meio de execução, efeito/finalidade e detalhamento como elementos úteis para elaborar proposta bem desenvolvida. Conferir sempre a cartilha da edição vigente.

---

## RAG-16 — CONTROLES DE SEGURANÇA E MITIGAÇÃO DE RISCO

**Tags de recuperação:** `risco`, `segurança`, `acurácia`, `viés`, `alucinação`, `controle`.

### 16.1. Risco: corpus pequeno e selecionado

Mitigação:
- não generalizar para todas as redações;
- ampliar o corpus;
- incluir desempenhos variados;
- testar em temas e edições independentes.

### 16.2. Risco: padrão de redação confundido com regra oficial

Mitigação:
- rotular MUST/SHOULD/MAY;
- manter fonte e natureza da regra;
- usar o INEP como autoridade normativa;
- não exigir uma frase ou conectivo específico.

### 16.3. Risco: citação decorativa considerada repertório produtivo

Mitigação:
- exigir ponte explícita entre repertório, tese e argumento;
- apontar a inferência ou garantia;
- marcar repertório sem integração como `CITACAO_NAO_PRODUTIVA` ou `INTEGRACAO_FRACA`.

### 16.4. Risco: conectivo contado sem função

Mitigação:
- classificar relação semântica no contexto;
- contar ocorrências funcionais, não simples aparições;
- registrar casos ambíguos para revisão.

### 16.5. Risco: nota artificialmente elevada por similaridade

Mitigação:
- CPM separado da nota;
- avaliação independente por C1–C5;
- não usar similaridade lexical como proxy;
- calibrar em corpus com notas variadas.

### 16.6. Risco: falso zero

Mitigação:
- verificar cada compromisso por identificador;
- não aceitar compensação entre IDs diferentes;
- não atribuir valores à pontuação isoladamente;
- manter pendências parciais abertas.

### 16.7. Risco: erro de transcrição ou POS tagging

Mitigação:
- armazenar original;
- marcar palavras incertas;
- distinguir contagem automática e manual;
- revisar ambiguidades gramaticais relevantes.

### 16.8. Risco: avaliação inconsistente da IA entre sessões

Mitigação:
- usar esta base como especificação fixa;
- repetir os mesmos campos de saída;
- justificar toda nota com trecho;
- registrar versão do schema e da cartilha;
- não mudar peso ou corte sem versão nova e validação.

---

## RAG-17 — PROTOCOLO DE CORREÇÃO EM 20 MINUTOS: ZERO-20

**Tags de recuperação:** `20 minutos`, `sala de aula`, `revisão manual`, `dois argumentos`, `2-2-1`.

O ZERO-20 é uma versão manual resumida para uso em sala de aula. Não substitui a análise completa da IA.

### Minutos 0–3 — Introdução

Identificar:
- tese;
- problema;
- causa/eixo 1;
- causa/eixo 2, quando houver;
- princípio/repertório que deve ser retomado.

Marcas:
- `−A`: causa 1 aberta;
- `−B`: causa 2 aberta;
- `○R`: ideia de abertura a retomar.

### Minutos 3–7 — Desenvolvimento 1

Verificar:
- o P2 explica a causa A?
- existe mecanismo, exemplo ou evidência?
- a consequência decorre da explicação?

Registrar `+A` somente quando a causa estiver efetivamente desenvolvida.

### Minutos 7–11 — Desenvolvimento 2

Aplicar a mesma lógica à causa B. Registrar `+B` somente quando houver desenvolvimento real, e não repetição da introdução.

### Minutos 11–15 — Conclusão

Verificar:
- intervenção 1 combate A?
- intervenção 2 combate B, se houver duas causas?
- a retomada recupera funcionalmente a ideia inicial?
- a intervenção tem ação, agente, meio, finalidade e detalhamento suficientes?

### Minutos 15–18 — Costura

Ler apenas as transições principais:
- explicação;
- consequência;
- evidência;
- contraposição;
- retomada.

Marcar `!` onde houver ruptura, salto ou relação não demonstrada.

### Minutos 18–20 — Fechamento

Conferir:
- cada débito por ID foi compensado;
- nenhum argumento ficou abandonado;
- a conclusão responde ao projeto;
- o CCR foi pontuado com evidências.

### 17.1. Atalho 2–2–1

Quando a redação adotar a arquitetura padrão do projeto:

- 2 causas anunciadas;
- 2 desenvolvimentos que as sustentam;
- 1 princípio central retomado na conclusão.

Isso é um atalho de auditoria, não uma regra universal de redação nem uma garantia de nota.

---

## RAG-18 — FORMATO PADRÃO DA RESPOSTA DA IA

**Tags de recuperação:** `formato de saída`, `relatório`, `dashboard`, `correção`, `resultado`.

Toda correção deve obedecer à ordem abaixo.

### 18.1. Cabeçalho de integridade

- versão do RAG;
- edição/cartilha usada;
- tema disponível? sim/não;
- texto integral disponível? sim/não;
- limitações de transcrição;
- corpus de comparação: disponível/não disponível;
- nível de confiança geral.

### 18.2. Seção A — Texto original

Reproduzir sem alteração. Não corrigir antes de analisar.

### 18.3. Seção B — Texto parametrizado

Converter com:
- azul: estrutura preservada;
- vermelho: meta-análise funcional;
- preto: subfunções distintas;
- branco: campos a preencher.

Se o formato visual não renderizar cores, usar os tokens textuais canônicos e fornecer versão HTML quando solicitada.

### 18.4. Seção C — Mapa argumentativo

Para cada parágrafo, apontar:
- função;
- tese/claim;
- evidência/data;
- garantia/warrant;
- consequência;
- transição para o próximo bloco.

### 18.5. Seção D — Ledger ZERO

| ID | Compromisso | Abertura | Cumprimento | Saldo | Evidência |
|---|---|---:|---:|---:|---|
| A1 | Causa 1 | −1 | +1/pendente | 0/−1/! | Trecho |
| A2 | Causa 2 | −1 | +1/pendente | 0/−1/! | Trecho |
| R1 | Repertório | −1 | +1/pendente | 0/−1/! | Trecho |
| I1 | Intervenção 1 | −1 | +1/pendente | 0/−1/! | Trecho |
| I2 | Intervenção 2 | −1 | +1/pendente | 0/−1/! | Trecho |

Não criar IDs que não tenham função real. Adaptar quantidade à arquitetura do texto.

### 18.6. Seção E — CCR

| Relação | Nota 0/1/2 | Trecho-evidência | Justificativa | Ajuste |
|---|---:|---|---|---|
| R1 |  |  |  |  |
| R2 |  |  |  |  |
| R3 |  |  |  |  |
| R4 |  |  |  |  |
| R5 |  |  |  |  |
| R6 |  |  |  |  |

Apresentar fórmula e resultado. Se uma relação não se aplicar à arquitetura escolhida, explicar e adaptar o vínculo antes de pontuar.

### 18.7. Seção F — Dashboard linguístico

Incluir:
- palavras, caracteres, frases, períodos, parágrafos;
- verbos, substantivos, adjetivos, advérbios, pronomes;
- conectivos por tipo funcional;
- referências, citações literais, repertórios distintos;
- anáforas, catáforas, elipses, substituições;
- pontuação;
- métricas normalizadas.

Cada número recebe status de confiabilidade: mecânico, automático/revisar, manual ou não verificado.

### 18.8. Seção G — Competências oficiais

| Competência | Estimativa | Evidência | Problema principal | Confiança |
|---|---:|---|---|---|
| C1 | /200 |  |  |  |
| C2 | /200 |  |  |  |
| C3 | /200 |  |  |  |
| C4 | /200 |  |  |  |
| C5 | /200 |  |  |  |
| Total | /1000 |  |  |  |

Apresentar nota como estimativa pedagógica, nunca como nota oficial. Se houver grande incerteza, apresentar faixa plausível, explicar a causa e evitar número excessivamente preciso.

### 18.9. Seção H — Prioridades de correção

Apresentar no máximo três correções prioritárias, na ordem:
1. ruptura de tema/tese ou argumento;
2. argumento ou repertório sem desenvolvimento;
3. intervenção ou coesão/referenciação insuficiente.

Depois das prioridades, incluir exemplos de como corrigir. Não reescrever tudo, a menos que o usuário peça.

---

## RAG-19 — PROMPT OPERACIONAL REUTILIZÁVEL

**Tags de recuperação:** `prompt`, `instrução à IA`, `como corrigir`, `usar RAG`, `prompt de sistema`.

Copiar este bloco ao iniciar uma nova sessão ou ao enviar uma redação:

```text
Atue como avaliador pedagógico e analista de Linguística Textual especializado em redação ENEM. Use a base RAG-ENEM-ZERO20 como especificação obrigatória.

TAREFA
Analise a redação fornecida sem alterar o original. Primeiro identifique as funções; depois converta o texto em placeholders; em seguida audite compromissos, relações macroestruturais, indicadores linguísticos e competências oficiais.

REGRAS
1. Use a Cartilha do Participante do INEP vigente para a edição informada.
2. Separe critérios oficiais de métricas experimentais deste projeto.
3. Não converta CPM ou CCR diretamente em nota ENEM.
4. Preserve por padrão conectivos, palavras funcionais, verbos estruturais, pontuação e sintaxe. Se houver inadequação, preserve o original na camada de anotação e sinalize o problema.
5. Substitua conteúdo variável por placeholders funcionais e específicos, não por lacunas genéricas.
6. Use os tokens AZUL_PRESERVAR, VERMELHO_FUNCAO, PRETO_SUBFUNCAO e CAMPO_PREENCHER.
7. Analise as relações no contexto: não conte conectivos sem avaliar sua função.
8. Não atribua +1 sem evidência de que o compromisso foi desenvolvido.
9. Cada débito deve ser encerrado pelo mesmo identificador; não permita compensação entre ideias diferentes.
10. Ponto final não recebe débito automaticamente.
11. Calcule CCR somente pelas seis relações definidas no RAG, com notas 0, 1 ou 2 e evidência para cada nota.
12. Se os dados do corpus não estiverem disponíveis, declare CPM como NÃO CALIBRADO.
13. Estime C1–C5 separadamente. Justifique cada estimativa por trechos específicos e indique a confiança.
14. Não invente citações, dados, fontes ou repertórios.
15. Se o tema não foi fornecido, marque a avaliação de aderência temática como limitada.
16. Diferencie fato textual, inferência, hipótese e recomendação.

SAÍDA OBRIGATÓRIA
A. Integridade e limitações
B. Texto original preservado
C. Texto convertido em placeholders com anotações funcionais
D. Mapa argumentativo por parágrafo
E. Ledger ZERO por ID
F. Matriz CCR R1–R6 e fórmula
G. Dashboard linguístico com confiabilidade das contagens
H. Avaliação C1–C5 com evidências
I. CPM: calculado apenas se houver corpus e parâmetros calibrados; caso contrário, NÃO CALIBRADO
J. Até três prioridades de correção, com exemplos de ajustes

Não apresentar nota como garantia ou substituição da correção oficial do ENEM. Seja explícito quando faltar evidência.
```

### 19.1. Prompt curto para uso recorrente

```text
Corrija esta redação usando o RAG-ENEM-ZERO20 v1.0. Preserve o original, gere a versão colorida/parametrizada com placeholders funcionais, faça o ledger ZERO, calcule o CCR com evidências, produza o dashboard linguístico e estime C1–C5 separadamente. Não invente dados nem converta similaridade em nota. Tema: [INSERIR TEMA]. Redação: [COLAR TEXTO].
```

---

## RAG-20 — EXEMPLO BASE: REDAÇÃO SOBRE INVISIBILIDADE DO TRABALHO DE CUIDADO

**Tags de recuperação:** `exemplo de referência`, `trabalho de cuidado`, `Djamila Ribeiro`, `Locke`, `Adichie`, `circularidade`, `modelo`.

### 20.1. Tese e projeto

Tema abordado no texto de referência: invisibilidade e desvalorização do trabalho de cuidado exercido por mulheres.

Tese operacional:
- o trabalho de cuidado permanece pouco reconhecido;
- a problemática é associada à omissão governamental e à influência midiática.

### 20.2. Mapa de quatro parágrafos

| Parágrafo | Função | Cadeia identificada |
|---|---|---|
| P1 | Introdução | Djamila Ribeiro → princípio de visibilidade → problema → causas estatal e midiática |
| P2 | Desenvolvimento 1 | omissão governamental → falta de investimento → dificuldade profissional/desvalorização salarial → negligência |
| P3 | Desenvolvimento 2 | influência midiática → mentalidade machista → silenciamento feminino → perda de voz e direitos |
| P4 | Conclusão | governo → apoio/investimento; meios de comunicação → combate à lógica machista; retomada da invisibilidade |

### 20.3. Repertórios identificados

- Djamila Ribeiro: ideia de retirar uma questão da invisibilidade;
- John Locke: citação sobre leis e homens;
- Chimamanda Adichie: ideia sobre a dificuldade de mudar o status quo.

A presença desses repertórios não basta para classificá-los como produtivos. A análise deve verificar se cada ideia é explicada e aplicada ao argumento.

### 20.4. Oportunidades de aprimoramento já identificadas

1. Tornar mais explícita a ponte entre a ideia de Chimamanda Adichie sobre o status quo e a atuação da mídia.
2. Especificar a execução da intervenção dirigida aos meios de comunicação.
3. Manter correspondência individual entre cada causa e a respectiva intervenção.
4. Preservar a retomada final da invisibilidade, pois ela fecha o princípio introduzido por Djamila Ribeiro.

Este exemplo é uma referência funcional para demonstrar o RAG. Não deve ser tratado como modelo único obrigatório nem como padrão absoluto de nota 1000.

---

## RAG-21 — CALIBRAÇÃO FUTURA E GOVERNANÇA DO MODELO

**Tags de recuperação:** `calibração`, `validação`, `versão`, `corpus`, `melhoria contínua`, `governança`.

### 21.1. Fases recomendadas

**Fase 1 — Congelar o schema**

- validar dicionário de placeholders;
- validar critérios CCR;
- aplicar a mesma anotação a várias redações;
- registrar dificuldades e decisões.

**Fase 2 — Auditar corpus**

- obter textos integrais;
- conferir fonte por texto;
- conferir nota total e notas por competência;
- corrigir transcrições;
- registrar tema, ano e proveniência.

**Fase 3 — Anotação confiável**

- dois avaliadores classificam amostra de forma independente;
- comparar divergências;
- calcular Kappa ou métrica adequada ao tipo de rótulo;
- revisar o manual até alcançar concordância consistente;
- não reutilizar valores de Kappa dos relatórios sem os dados brutos.

**Fase 4 — Corpus comparativo**

Adicionar redações de níveis variados. Manter separação entre:
- textos de referência de alto desempenho;
- textos intermediários;
- textos de baixo desempenho;
- textos com diferentes temas e anos.

**Fase 5 — Calibrar proximidade**

- construir vetores funcionais;
- definir distância e pesos por evidência;
- testar em textos não usados no desenvolvimento;
- medir estabilidade e sensibilidade por tema.

**Fase 6 — Calibrar nota**

- comparar estimativas de C1–C5 com notas humanas;
- calcular erro absoluto médio (MAE) e erro quadrático médio (RMSE);
- analisar erro por competência;
- avaliar concordância entre avaliadores;
- apresentar intervalos de incerteza;
- só então considerar um modelo preditivo.

### 21.2. Versionamento

- `1.0.0`: primeira especificação integrada;
- `1.1.0`: ajustes de taxonomia ou campos sem alterar as fórmulas centrais;
- `2.0.0`: alteração de definição do CCR, CPM, placeholders ou protocolo de avaliação.

Toda mudança deve registrar:
- o que mudou;
- por que mudou;
- evidência que justificou;
- impacto em comparações antigas;
- compatibilidade com versões anteriores.

### 21.3. Condições para declarar o sistema confiável

Não declarar confiabilidade apenas porque a resposta parece coerente.

Exigir:
1. reprodutibilidade das anotações;
2. dados de referência rastreáveis;
3. concordância entre avaliadores;
4. desempenho em textos inéditos;
5. erros e limites documentados;
6. atualização conforme o INEP;
7. distinção consistente entre CCR, CPM e nota oficial.

---

## RAG-22 — ÍNDICE DE RECUPERAÇÃO

Use os IDs abaixo para localizar regras específicas por assunto:

| Pergunta do usuário | Recuperar |
|---|---|
| “Transforme minha redação em placeholders” | RAG-06, RAG-07, RAG-08 |
| “O que deve ficar azul, vermelho, preto e branco?” | RAG-06 |
| “Conte verbos, advérbios, citações e pontuação” | RAG-09 |
| “Analise coesão e anáforas” | RAG-10 |
| “Analise a estrutura dos parágrafos” | RAG-11 |
| “Faça a conta de −1 e +1” | RAG-12 |
| “Calcule o CCR” | RAG-13 |
| “Compare com redações nota 1000” | RAG-14 e RAG-02 |
| “Estime a nota ENEM” | RAG-03 e RAG-15 |
| “Corrija em 20 minutos” | RAG-17 |
| “Quero relatório completo” | RAG-18 |
| “Use o mesmo método em outra sessão” | RAG-19 |
| “Como validar o sistema?” | RAG-16 e RAG-21 |

---

## RAG-23 — REFERÊNCIAS E RASTREABILIDADE

**Documentos fornecidos pelo usuário:**

1. `deep-research-report 2(1).md` — “Metodologia e Corpus”.
2. `deep-research-report(1).md` — “Investigação do corpus de redações 1000 no ENEM (2021–2025)”.

**Referência institucional atual:**

- INEP. *A Redação do Enem 2026 — Cartilha do(a) participante*. Publicada em 18/09/2026.  
  https://www.gov.br/inep/pt-br/centrais-de-conteudo/acervo-linha-editorial/publicacoes-institucionais/avaliacoes-e-exames-da-educacao-basica/a-redacao-do-enem-2026-cartilha-do-a-participante

**Referência institucional complementar para consulta detalhada:**

- INEP. *A Redação do Enem 2025 — Cartilha do(a) participante*.  
  https://download.inep.gov.br/publicacoes/institucionais/avaliacoes_e_exames_da_educacao_basica/a_redacao_no_enem_2025_cartilha_do_participante.pdf

**Autores e modelos citados nos relatórios fornecidos:**

- Fávero & Koch (1994): mecanismos de coesão e referenciação.
- Beaugrande & Dressler (1981): padrões de textualidade.
- Halliday & Hasan (1976): coesão textual.
- Marcuschi (2008): gênero, referenciação e texto.
- Koch & Travaglia (1993/2004): coerência e construção de sentido.
- Toulmin (1958): estrutura de argumentação — claim, data, warrant, backing, qualifier e rebuttal.
- Ure (1971), Halliday (1987) e Martins (2017): densidade lexical/nominal/verbal, conforme citados nos relatórios.

**Nota bibliográfica:** os relatórios recebidos não incluem a lista bibliográfica completa nem os arquivos brutos do corpus. Antes de citar academicamente as obras ou usar as estatísticas, conferir as referências completas e a origem dos dados.

---

# FIM DA BASE RAG — RAG-ENEM-ZERO20 v1.0.0

**Instrução de fechamento para a IA:** em qualquer nova correção, recuperar primeiro os blocos relacionados à tarefa; aplicar as regras sem alterar os conceitos centrais; apresentar evidências e incertezas; e nunca confundir a métrica experimental de proximidade com a nota oficial do ENEM.
