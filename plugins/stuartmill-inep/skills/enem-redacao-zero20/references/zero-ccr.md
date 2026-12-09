# ZERO (ledger) e CCR (coerência macro)

ZERO e CCR são métricas experimentais do projeto `[PRJ]`. Elas diagnosticam a coerência. Não são nota ENEM.

Conteúdo: 1 Em três passos · 2 Regras do ledger · 3 CCR · 4 Protocolo de 20 minutos · 5 Exemplo resolvido (âncora)

## 1. Coerência macro em três passos

Imagem do projeto: `assets/zero20-coerencia-macro-3-passos.png` (ainda não incluída no pacote; o texto abaixo descreve os 3 passos).

**Passo 1. Abra as promessas (introdução).**
Identifique a tese e as duas causas que o texto vai provar. Cada `−1` é uma obrigação de explicar.
Exemplo: tese = invisibilidade do trabalho de cuidado · `A: omissão governamental (−1)` · `B: influência midiática (−1)`.

**Passo 2. Pague as promessas (desenvolvimentos).**
P2 desenvolve A e fecha `+1 A`. P3 desenvolve B e fecha `+1 B`.
Uma frase pode fechar uma ideia (`+1`) e abrir outra (`−1`). Não compense causas diferentes.

**Passo 3. Conecte e feche (conclusão).**
Governo combate a omissão. Mídia combate os estereótipos. A retomada recupera a ideia de abertura.
`A: −1 +1 = 0` · `B: −1 +1 = 0` · `RETOMADA: −1 +1 = 0`.

**Na prova:** 2 causas, 2 provas, 2 soluções correspondentes, 1 ideia retomada (atalho 2–2–1). O ponto final fecha a frase. Ele não recebe `−1` automaticamente.

Isso é técnica de revisão, não obrigação oficial do ENEM `[PRJ]`.

## 2. Regras do ledger

Símbolos: `−1` abre compromisso · `+1` cumpre · `!` ruptura, abandono, contradição ou compensação indevida · `○` ideia de abertura a retomar.

IDs: `A1`, `A2` (causas) · `R1` (repertório de moldura) · `E1` (evidência ou consequência que exige análise) · `I1`, `I2` (intervenções) · `H01…` (relações locais, se precisar). Crie só os IDs com função real.

Regras:

1. Um compromisso fecha com o **mesmo ID** ou com unidade **demonstravelmente equivalente**. Mostre a equivalência.
2. `+1` exige desenvolvimento: explicação, mecanismo, evidência ou consequência. Repetir a palavra não fecha.
3. Uma causa não compensa outra. Uma intervenção genérica não compensa duas falhas diferentes.
4. Dupla função: registre os dois eventos (`+1(A1)` e `−1(E2)`).
5. Ponto final e vírgula não geram saldo. Dois-pontos pode criar expectativa: confira no contexto. Quebra de parágrafo: verifique a progressão.
6. Calcule o saldo **por ID**: `Saldo(ID) = soma(+1) − soma(−1)`. Soma geral zero não prova coerência.
7. Status: `0` equilibrado · `−1` aberto · `!` falha qualitativa · `N/A` não se aplica à arquitetura.
8. Variação terminológica (por exemplo, "influência midiática" na tese e "meios digitais" no desenvolvimento) não é ruptura se o texto demonstra a equivalência. Registre como ajuste de coesão.

## 3. CCR — Coeficiente de Coerência Relacional

Seis ligações (modelo padrão: introdução, dois desenvolvimentos, conclusão com duas intervenções):

| ID | Ligação | Pergunta |
|---|---|---|
| R1 | Tese → P2 | O desenvolvimento 1 explica e sustenta a tese? |
| R2 | Tese → P3 | O desenvolvimento 2 explica e sustenta a tese? |
| R3 | P2 ↔ P3 | Os argumentos são distintos e complementares? |
| R4 | P2 → intervenção 1 | A proposta 1 enfrenta o mecanismo de P2? |
| R5 | P3 → intervenção 2 | A proposta 2 enfrenta o mecanismo de P3? |
| R6 | P1 ↔ P4 | A conclusão fecha o projeto e retoma a ideia inicial? |

Escala: `0` ruptura, ausência ou contradição · `1` parcial, vaga, implícita · `2` clara, pertinente, sustentada.

Âncoras de decisão:
- R1/R2: `2` exige mecanismo causal explicado e ligado à tese. Repetição vale no máximo `1`.
- R3: `2` exige complementaridade real. A mesma causa em palavras diferentes não basta.
- R4/R5: `2` exige ação e agente pertinentes que enfrentam o mecanismo discutido, não só o tema geral. Ação genérica, sem execução própria, vale `1`.
- R6: `2` exige recuperar o princípio ou problema e concluir a trajetória. Repetir palavras sem função de fechamento não basta.

`CCR = ((R1+R2+R3+R4+R5+R6) / 12) × 100`

Faixas internas (não validadas): 90–100 integração forte · 75–89 boa, com ajustes · 50–74 frágil · 0–49 rupturas.

Para cada relação registre nota, trecho, justificativa de uma ou duas frases e o ajuste para subir ao nível seguinte.

**Comparabilidade.** Se o texto não tem dois desenvolvimentos ou duas intervenções, ou se as seis relações não puderem ser mapeadas com honestidade, **não force** o modelo. Adapte os polos às funções reais e escreva `CCR NÃO COMPARÁVEL AO MODELO DE SEIS RELAÇÕES`, com as relações `N/A`.

Não atribua `2` porque aparecem palavras parecidas ou conectivos esperados.

## 4. Protocolo de 20 minutos (modo `zero20`)

| Minutos | Etapa | Faça |
|---|---|---|
| 0–3 | Introdução | Marque tese, `−A`, `−B`, `○R`. |
| 3–7 | P2 | A é explicada? Há mecanismo, exemplo ou evidência? `+A` só com desenvolvimento real. |
| 7–11 | P3 | Mesma lógica para B. |
| 11–15 | P4 | Intervenção 1 combate A? Intervenção 2 combate B? A retomada recupera `○R`? Há agente, ação, meio, finalidade e detalhamento? |
| 15–18 | Costura | Leia só as transições. Marque `!` em salto ou ruptura. |
| 18–20 | Fechamento | Confira o saldo por ID. Preencha o CCR. |

Entrega do modo `zero20`: ficha de bolso com ledger, CCR e as três prioridades. Sem seções A–J completas.

## 5. Exemplo resolvido — redação âncora (ENEM 2023, nota 1000 divulgada)

Texto e tema em `evals/ancora-nota-1000-2023/files/`. Proveniência em `calibracao.md`.

**Ledger**

| ID | Compromisso | Abertura | Cumprimento | Saldo |
|---|---|---|---|---|
| R1 | Princípio de Djamila: tirar o tema da invisibilidade | P1 "tirá-la da invisibilidade" | P4 "será retirada do cenário de invisibilidade, como propõe Djamila" | 0 |
| A1 | Omissão governamental | P1 "omissão governamental" | P2 "falta de investimento em políticas públicas causa dificuldades… desvalorização salarial" | 0 |
| A2 | Influência midiática | P1 "influência midiática" | P3 "auxilia no fortalecimento de uma mentalidade social machista… silenciamento" | 0 |
| I1 | Resposta à omissão | P2 (problema) | P4 "o governo… deve prover apoio psicológico e financeiro" | 0 |
| I2 | Resposta à mídia | P3 (problema) | P4 "os meios de comunicação precisam combater a lógica de inferioridade e a concepção machista" | 0 |

Ajuste de coesão: "influência midiática" (P1) vs. "meios digitais" (P3) é variação terminológica. O texto demonstra a equivalência em "o papel que a mídia possui".

**CCR**

| Rel. | Nota | Justificativa |
|---|---:|---|
| R1 | 2 | Omissão → falta de investimento → desvalorização → necessidades negligenciadas: mecanismo explicado. |
| R2 | 2 | Mídia → mentalidade machista → silenciamento → perda de voz na busca por direitos. |
| R3 | 2 | Dimensão institucional (Estado) e dimensão simbólica (mídia). Convergem para a invisibilidade. |
| R4 | 2 | Investimento e exercício das leis enfrentam a falta de investimento e o descumprimento da Carta Magna. |
| R5 | 1 | A ação nomeia o mecanismo (lógica machista), mas a execução é genérica: sem meio próprio. |
| R6 | 2 | Djamila abre e fecha. A conclusão retoma a invisibilidade. |

`CCR = 11/12 × 100 ≈ 91,7` → integração forte. Observe: o CCR não é 100, e a C5 ainda pode ser 200. As métricas são separadas. A C5 avalia o conjunto das duas propostas, que cobre agente, ação, meio ("por meio de investimentos e pelo exercício das leis"), finalidade e detalhamento. O CCR avalia a ligação de cada proposta com sua causa.
