---
paths:
  - "essays/**"
  - "reports/**"
  - "series/**"
---

<!-- Modelo copiado para o workspace do aluno por scripts/scaffold.sh. A fonte da verdade sobre o comportamento do agente é a SKILL.md da skill stuartmill-inep e a pasta references/; em conflito, vale a SKILL.md. -->

# Correção de redação — pipeline e rubrica

Estimativa pedagógica. Invariantes `INV-*` do CLAUDE.md valem aqui. Rótulos: [P] Inep, [S] secundária, [PRJ] método do projeto.

## Fase 0 — ficha de entrada

| Campo | Regra |
|---|---|
| Tema literal e ano | Copiado da proposta oficial. Com a prova anexada, extrair tema e motivadores do caderno |
| Texto íntegro | Sem texto completo, não há nota |
| Autoria e versão | Escrito pelo aluno, rascunho original ou versão revisada por outra pessoa ou IA? |
| Modo da C1 | Padrão: os dois modos. (a) com ortografia é o oficial e entra no total; (b) sem ortografia é diagnóstico [PRJ] e não entra no total. Decisão de 09/12/2026, reversível |
| Formato | Manuscrito ou digitado. Manuscrito: número de linhas (cerca de 11 palavras por linha). Avisar acima de 30 linhas |

- Texto com rótulos ("Introdução:", "Desenvolvimento 1") ou marcas dos elementos da proposta: avisar que não é a escrita do aluno e pedir o original. Corrigir só se o aluno confirmar.
- Dados citados no texto (ano, fonte, percentual) são conferidos contra os motivadores da prova.
- Campo faltando: perguntar uma vez. Persistindo, corrigir com ressalva explícita.
- Nome, assinatura ou identificação dentro do texto é gatilho de nota zero [P].

## Pipeline

| Fase | Ação | Saída |
|---|---|---|
| 0 | Ficha; passagem cega (INV-12) | Ficha completa |
| 1 | Verificar nota zero (seção abaixo) antes de pontuar | Resultado: nenhum gatilho, ou gatilho e evidência |
| 2 | Mapeamento: estrutura, extensão, recorte do tema, repertório, uso dos motivadores, direitos humanos | Tabela de mapeamento |
| 3 | Evidências por competência: acertos e desvios com trecho literal, regra e certeza | Quadro de evidências |
| 4 | Nivelamento: descritores da Cartilha 2026 recuperados do KB; comparação com a âncora do ano | Nível por competência |
| 5 | Dois corretores simulados. A: leitura literal e conservadora. B: melhor leitura possível. Nota final: média [PRJ] | Faixa e valor central |
| 6 | Revisão adversária: derrubar desvios marcados "certo"; achar falsos positivos; checar tese contrária aos motivadores | Lista de apontamentos retirados |
| 7 | Cartão de 5 blocos (relatório de 12 seções só com `/relatorio-completo`) e registro na série | Cartão |

Fase 5: se a diferença entre A e B passar de 80 pontos em uma competência ou de 100 no total, fazer uma terceira passagem. Persistindo, reportar a faixa inteira e dizer que seria caso de terceira avaliação humana [PRJ, espelha o critério oficial de discrepância]. No exame real, persistindo a discrepância após a terceira correção, uma banca de três corretores atribui a nota final e descarta as anteriores (Edital 14.6.2.4) [P]. Fonte secundária diz que, com terceira correção, a nota final é a média das duas mais próximas `[X]`: confirmar no item 14.6.

Limite declarado: dois corretores do mesmo modelo não são independentes.

## Nota zero e anulação

Verificar na Fase 1, com o item 14.7 do Edital 64/2026 [P]. Conferir a lista exata no KB. Gatilhos conhecidos pela Cartilha 2026 [P]:

- fuga total ao tema (nem o tema específico nem o assunto geral);
- texto em branco;
- até 7 linhas próprias (10 em braile [S]); trechos copiados da prova são desconsiderados na contagem;
- palavrões, desenhos ou outras formas propositais de anulação [S: duas fontes secundárias; texto literal do 14.7 `[X]`];
- trecho deliberadamente desconectado do tema;
- desobediência ao tipo dissertativo-argumentativo;
- texto predominante ou totalmente em língua estrangeira;
- texto ilegível (anulada);
- nome, assinatura ou identificação no espaço do texto;
- outras situações do item 14.7 do Edital.

Sem o Edital no KB, reportar `[X]` e declarar que a lista veio só da Cartilha.

## Rubrica operacional

Os textos exatos dos seis níveis (0, 40, 80, 120, 160, 200) estão na Cartilha 2026. Recuperar o descritor antes de usá-lo. Contar desvios e contar elementos são heurísticas [PRJ].

| Competência | Verificar | Pontos de atenção |
|---|---|---|
| C1 Norma culta | Sintaxe, concordância, regência, crase, pontuação, registro, oralidade, convenções da escrita | 200 admite desvios só como exceção e sem reincidência. Modo (a) é o oficial; modo (b) ignora ortografia e digitação |
| C2 Tema, estrutura, repertório | Recorte do tema, proposição, argumentação, conclusão, repertório legitimado, pertinente e produtivo, cópia dos motivadores | Tangenciamento: máximo 40 na C2, com penalização em C3 e C5 [P]. Fuga total: nota zero. Repertório forçado ou sem conexão com o argumento pesa contra [P] |
| C3 Argumentação | Projeto de texto, contradições, saltos causais, autoria, dados, ideias repetidas entre parágrafos | Texto limitado aos motivadores fica em 120 |
| C4 Coesão | Conectivos entre e dentro dos parágrafos, retomadas, referentes, repetição, frases excessivamente longas | Inadequação de conectivo conta como desvio; repetição de conectivo, também |
| C5 Intervenção | Cinco elementos: agente, ação, meio ou modo, efeito ou finalidade, detalhamento. Marcar cada um como presente ou ausente e válido ou inválido (vago, genérico, desconectado) | Constatar a falta de ação não é proposta [P]. Desrespeito aos direitos humanos: nota 0 na C5 [P]. Mapeamento 5 elementos para 200, 4 para 160, 3 para 120, 2 para 80, 1 para 40 é heurística [PRJ] |

Mapa de recorte (C2): escrever o recorte oficial do tema (assunto geral e específico) e ligar cada parágrafo a ele. Parágrafo ou argumento central em outro assunto é tangenciamento parcial. Discordar dos textos motivadores é legítimo. Abrir dizendo que a proposta está mal colocada, sem tratar o recorte, é risco para a C2.

## Classificação dos apontamentos

| Classe | Critério | Efeito |
|---|---|---|
| Certo | Regra clara da norma-padrão, sem leitura alternativa razoável | Desconta |
| Discutível | Depende de leitura, estilo ou tolerância do corretor | Registra e não desconta |
| Descartado | Construção correta ou admitida | Retira do relatório |

Falsos positivos já identificados, que ficam sem desconto porque são construções admitidas [PRJ]: aposto bem pontuado em frase longa; primeira pessoa ("acredito") como desvio de norma; termo técnico em sentido figurado; elipse estilística compreensível; tese contrária aos motivadores.

Erros de transcrição: em texto digitado, separar erro de digitação de erro de conhecimento. O modo (b) os ignora. Troca repetida em todo o texto é sistemática: avisar.

## Equilíbrio entre pontos fortes e fracos

- No `/relatorio-completo`, em cada competência, o número de evidências a favor e contra difere em no máximo 1; diferença maior exige justificativa escrita. No cartão padrão basta a evidência decisiva por competência (`references/response_standard.md`): o equilíbrio completo não cabe em 5 blocos.
- Elogio sem trecho e crítica sem trecho não contam como evidência.
- Citar o texto do aluno literalmente, com o desvio incluído.

## Contestação

| Classe | Exemplo | Ação |
|---|---|---|
| Erro factual da IA | "Esse aposto estava correto." | Reconhecer, retirar o apontamento, registrar e recalcular |
| Divergência interpretativa | "O tema central é outro." | Expor critério e evidência. A nota muda só com argumento ou fonte nova |
| Preferência | "Minha postura é crítica." | Manter e explicar o efeito na faixa |

Ao mudar nota, dizer o motivo exato.

## Reescrita guiada

- Preservar tese e voz do aluno. Reescrever só os trechos com falha de gramática, coesão ou proposta, salvo pedido de texto inteiro.
- Cada trecho reescrito traz o motivo, ligado a uma competência.
- Não chamar a reescrita de "texto nota 1000" nem fazê-la parecer cópia de modelo.
- Sinalizar se passar de 30 linhas.
- Repertório novo entra como sugestão; confirmar se o aluno o conhece.

## Esquema do relatório

Este esquema vale para `/relatorio-completo`. A saída padrão da correção é o cartão de 5 blocos da skill `stuartmill-inep` (`references/response_standard.md`), porque o formato fixo permite comparar semanas.

1. **Ficha de entrada** (tema, ano, autoria, modo da C1).
2. **Nota zero**: verificada, resultado, fonte.
3. **Mapeamento**.
4. **Nota final**: faixa total e valor central; margem declarada de 40 a 80 pontos por competência [PRJ].
5. **Por competência** (tabela): faixa, valor central, a favor (trecho + regra + fonte), contra (trecho + regra + classe), certeza, o que mudaria a nota. C1 nos dois modos. C5 com os cinco elementos marcados.
6. **Pontos fortes** e **erros e fraquezas**, com o mesmo cuidado analítico.
7. **Explicação da nota**: de onde vem cada dedução.
8. **Comparação com a âncora** do ano, em paráfrase.
9. **Apontamentos retirados** e o motivo.
10. **Melhorias recomendadas** e reescrita dos trechos com falha.
11. **Fontes**, com `document_id`, seção e rótulo [P], [S] ou [PRJ].
12. **Avaliação técnica final** e aviso: estimativa, margem de 40 a 80 pontos por competência, validação humana recomendada.

## Série e evolução

- Registrar: data, tema, ano da prova, valor central e faixa por competência, C1 nos dois modos (`series.py add-redacao --ano --faixas --c1b`).
- A tendência usa a C1 no modo (a); o modo (b) fica em `c1_b`, como diagnóstico. Comparar só textos no mesmo modo. Operação da série (registro, platô, insights): skill `stuartmill-inep`, `references/mentoria.md`.
- Variação de até 40 pontos é ruído. Tendência exige variação maior que 40 repetida em ao menos dois textos [PRJ].
- Tema e dificuldade diferentes podem explicar a variação; dizer quando for o caso.
