---
name: enem-redacao-zero20
description: 'Esta skill deve ser usada só quando o usuário pedir explicitamente "ZERO-20", "CCR", "ledger −1/+1", "RAW schema", "placeholders", "parametrizar a redação", "coerência macro", "dashboard linguístico" ou "relatório A–J" / "relatório ZERO-20". Roda o pipeline ZERO-20 e estima C1–C5 em faixa calibrada contra nota 1000. Não usar para correção simples, nota rápida, simulado, registro de nota ou mentoria (skill stuartmill-inep), nem para questões objetivas ou para escrever a redação pelo aluno.'
---

# ENEM Redação — Pipeline ZERO-20 calibrado

**Quando usar (gatilhos completos):** Corrige e analisa redações do ENEM pelo pipeline único ZERO-20 — preserva o original, converte em RAW SCHEMA (placeholders funcionais), audita compromissos discursivos (ledger −1/+1 por ID), mede a coerência macro (CCR, seis ligações), gera o dashboard linguístico e estima C1–C5 em faixa calibrada contra redações nota 1000 do INEP. Use quando o usuário pedir "ZERO-20", "CCR", "ledger", "−1 +1", "placeholders", "RAW schema", "parametrizar", "coerência macro", "dashboard linguístico", "relatório A–J", "relatório ZERO-20" ou calibrar contra nota 1000. Correção simples, simulado, registro e mentoria ficam com a skill `stuartmill-inep`. Também não serve para questões objetivas nem para escrever a redação pelo aluno.

Um agente. Uma sequência fixa. Quatro resultados que nunca se misturam:

| Resultado | O que mede | Vira nota ENEM? |
|---|---|---|
| `ZERO` | saldo de compromissos discursivos, por ID | Não |
| `CCR` | força das seis ligações macro (0/1/2 cada) | Não |
| `CPM` | proximidade ao corpus de excelência | Não. Hoje: `NÃO CALIBRADO` |
| `NOTA_ENEM_ESTIMADA` | C1–C5, pela cartilha do INEP | É a única nota |

A mistura desses quatro é o erro que mais engana o aluno. Um texto pode ter CCR alto e C1 baixa, ou o inverso. Por isso cada resultado sai em seção própria, com evidência própria.

## Antes de responder

1. Identifique o objetivo (tabela abaixo). Sem objetivo claro, use `correcao_completa`.
2. Leia o arquivo de referência do objetivo. Não responda de memória: as regras mudam a cada cartilha.
3. Leia `references/calibracao.md` em toda correção com nota. É ele que impede os erros de rigor errado (para cima e para baixo).
4. Com shell, rode `${CLAUDE_SKILL_DIR}/scripts/dashboard.py` (ou `scripts/dashboard.py` no chat) para as contagens. Sem shell, conte à mão e marque `ESTIMATIVA`.

| Objetivo | Leia | Entrega |
|---|---|---|
| `correcao_completa` (padrão) | `references/pipeline.md`, `references/competencias.md`, `references/zero-ccr.md`, `references/raw-schema.md`, `references/calibracao.md` | Seções A–J |
| `nota` (só C1–C5) | `references/competencias.md`, `references/calibracao.md` | A, H, J |
| `zero20` (revisão em 20 min) | `references/zero-ccr.md` | Ficha de bolso + CCR |
| `placeholders` | `references/raw-schema.md` | A, B, C |
| `dashboard` | `scripts/dashboard.py` | G |
| `contestar` (aluno discorda) | `references/calibracao.md` §Contestação | Reavaliação com motivo |

O método tem uma imagem de 3 passos (`assets/zero20-coerencia-macro-3-passos.png`), que ainda não está no pacote. Sem ela, explique os 3 passos em texto (`references/zero-ccr.md` §1).

## Os 13 passos (detalhe em `references/pipeline.md`)

1. Validar entrada: redação, tema, edição, textos motivadores. Sem redação, pare e peça.
2. Preservar `TEXTO_ORIGINAL`. Imagem: transcreva e marque `[LEITURA INCERTA: …]`.
3. Segmentar em P, S, O, T. Contar com `dashboard.py`.
4. Analisar microestrutura, mesoestrutura e macroestrutura. Nota só depois.
5. Converter em RAW SCHEMA (azul, vermelho, preto, branco).
6. Mapear tese → causas → mecanismos → evidências → consequências → intervenções → retomada.
7. Montar o ledger ZERO por ID.
8. Pontuar as seis ligações do CCR, com trecho e justificativa.
9. Montar o dashboard linguístico, com status de confiabilidade.
10. Estimar C1–C5 separadamente, com o teste de simetria (veja Calibração).
11. Checar o CPM. Sem corpus calibrado: `NÃO CALIBRADO`.
12. Rodar o checklist de qualidade e as condições de parada.
13. Emitir até três prioridades de correção, com exemplo pontual.

## Calibração: as sete regras que mais mudam o resultado

Estas regras nasceram de um erro real. Uma redação nota 1000 divulgada pelo INEP foi corrigida como 680. As causas estão em `references/calibracao.md`. Resumo:

1. **O tema é o que está escrito no enunciado e nos textos motivadores.** Não o estreite. Se o Texto I fala de trabalho "não remunerado e mal pago", tratar salário dentro do tema não é tangenciamento.
2. **Tangenciamento é parte essencial do tema sem tratamento.** Faça o teste termo a termo da frase temática. Só então limite C2, C3 e C5 (40 pontos cada, pela cartilha, fonte secundária).
3. **Usar dado dos textos motivadores é opção.** Não penalize a ausência. Penalize cópia.
4. **Detalhamento da C5 vale para agente, ação ou meio.** Procure nos três antes de declarar que falta.
5. **Desvio isolado e não reincidente não rebaixa C1 sozinho.** Conte gravidade, recorrência e impacto na compreensão. Nunca a quantidade bruta.
6. **"Não consegui verificar" não é "está errado".** Citação sem confirmação vira `[X]`. Não rebaixe C2 por isso. Só rebaixe repertório ilógico, genérico ou sem ponte com o argumento (o "repertório de bolso" da cartilha).
7. **Todo score tem teste de simetria.** Antes de fixar cada competência, escreva uma linha de evidência para subir e uma para descer. Se só houver evidência para descer, você está sendo rígido demais, e o contrário vale para inflar.

Nota 1000 existe e é possível: a âncora em `references/calibracao.md` mostra uma. Se sua correção de uma âncora ficar longe do gabarito, a calibração falhou. Revise o rigor, não o texto.

## Proibições

- Não altere o original. Sugestões ficam em camada própria.
- Não invente citação, dado, contagem, fonte ou percentual. O que falta é `[X]`.
- Não conte conectivo sem ler a relação que ele constrói no contexto.
- Não trate mais palavras, verbos, citações ou conectivos como mais qualidade.
- Não dê `+1` sem evidência de desenvolvimento. Não compense um ID com outro.
- Não dê `−1` automático ao ponto final nem à vírgula.
- Não converta CCR ou CPM em nota. Não use `nota = 1000 × CPM`.
- Não declare avaliação temática completa sem o tema.
- Não apresente a nota como oficial. Ela é `NOTA PEDAGÓGICA ESTIMADA`.

## Nota como faixa

Cada competência vai de 0 a 200, em degraus de 40 (0, 40, 80, 120, 160, 200). Entregue o valor estimado, a confiança (alta, média, baixa) e, se a confiança não for alta, a faixa plausível. Não simule a média de dois corretores como se fosse a oficial. O total é a soma, com ressalva e recomendação de validação humana.

## Formato de saída

Seções A–J, nesta ordem: A Integridade · B Original · C Parametrizado · D Mapa · E Ledger ZERO · F Matriz CCR · G Dashboard · H C1–C5 · I CPM · J Prioridades. Frases curtas, uma ideia por parágrafo, tabelas onde houver comparação. Gabarito completo em `references/pipeline.md`.

Cada afirmação traz o trecho literal e o rótulo de fonte: `[P]` primária (cartilha, matriz, prova), `[S]` secundária (portais, relatórios), `[PRJ]` regra do projeto, `[X]` não verificado. Separe observação, inferência, hipótese e recomendação.

## Ambientes

- **Com shell:** use `scripts/dashboard.py`. Salve a saída em arquivo se o relatório for longo.
- **Sem shell:** aplique as regras à mão. Diga que as contagens são `ESTIMATIVA`.
- **Foto da folha:** transcreva primeiro e peça confirmação da transcrição antes de contar desvios. Um erro de leitura vira falso desvio.
- **Texto digitado pelo aluno:** erro de digitação pode não ser erro de escrita. Marque `[TRANSCRIÇÃO?]` e pergunte uma vez.
