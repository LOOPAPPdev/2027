---
name: enem-redacao-zero20
description: 'Esta skill deve ser usada só quando o usuário pedir explicitamente "ZERO-20", "CCR", "ledger −1/+1", "RAW schema", "placeholders", "parametrizar a redação", "coerência macro", "dashboard linguístico", "relatório A–J" / "relatório ZERO-20", "revisão ZERO-20 em 20 min" ou "ficha de bolso ZERO-20". Roda o pipeline ZERO-20 e estima C1–C5 em faixa calibrada contra nota 1000. Não usar para correção simples, nota rápida, simulado, registro de nota ou mentoria (skill stuartmill-inep), nem para questões objetivas ou para escrever a redação pelo aluno.'
---

# ENEM Redação — Pipeline ZERO-20 calibrado

Corrige e analisa redações do ENEM pelo pipeline único ZERO-20: preserva o original, converte em RAW SCHEMA, audita compromissos discursivos (ledger −1/+1 por ID), mede a coerência macro (CCR, seis ligações), gera o dashboard linguístico e estima C1–C5 em faixa calibrada contra redações nota 1000 do INEP.

Um agente. Uma sequência fixa. Quatro resultados que nunca se misturam:

| Resultado | O que mede | Vira nota ENEM? |
|---|---|---|
| `ZERO` | saldo de compromissos discursivos, por ID | Não |
| `CCR` | força das seis ligações macro (0/1/2 cada) | Não |
| `CPM` | proximidade ao corpus de excelência | Não. Hoje: `NÃO CALIBRADO` |
| `NOTA_ENEM_ESTIMADA` | C1–C5, pela cartilha do INEP | É a única nota |

A mistura desses quatro é o erro que mais engana o aluno. Um texto pode ter CCR alto e C1 baixa, ou o inverso. Por isso cada resultado sai em seção própria, com evidência própria.

## Antes de responder

1. Identifique o objetivo (tabela abaixo). Pedido de "ZERO-20" ou `/zero20` sem outro objetivo é `correcao_completa`. O objetivo `zero20` (ficha de bolso) só vale para "revisão em 20 min" ou "ficha de bolso".
2. Leia o arquivo de referência do objetivo. Não responda de memória: as regras mudam a cada cartilha.
3. Leia `references/calibracao.md` em toda correção com nota. É ele que impede os erros de rigor errado (para cima e para baixo).
4. Leia `${CLAUDE_SKILL_DIR}/../stuartmill-inep/references/response_standard.md` (seção 4.1). A nota C1–C5 sempre sai nesse cartão de 5 blocos (IDEIA CENTRAL, EXPLICAÇÃO, APLICAÇÃO, VERIFICAÇÃO, CONCLUSÃO), com ZERO, CCR e CPM no bloco 2. Não invente outro formato de entrega.
5. Com shell, rode `${CLAUDE_SKILL_DIR}/scripts/dashboard.py` (ou `scripts/dashboard.py` no chat) para as contagens. Sem shell, conte à mão e marque `ESTIMATIVA`.

| Objetivo | Leia | Entrega |
|---|---|---|
| `correcao_completa` (padrão) | `references/pipeline.md`, `references/competencias.md`, `references/zero-ccr.md`, `references/raw-schema.md`, `references/calibracao.md` | Nota no cartão; A–J no relatório de `/relatorio-completo` |
| `nota` (só C1–C5) | `references/competencias.md`, `references/calibracao.md` | Nota no cartão (C1 nos dois modos); A, H, J com `/relatorio-completo` |
| `zero20` (revisão em 20 min, ficha de bolso) | `references/zero-ccr.md` | Ficha de bolso + CCR |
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

## Limites do método

- O original fica intacto; sugestões vão em camada própria. Assim o aluno vê o que escreveu e o que mudaria.
- Citação, dado, contagem, fonte ou percentual só entram se existirem. O que falta vira `[X]`, para o aluno saber o que conferir.
- Conectivo conta pela relação que constrói no contexto, não pela presença. Volume (palavras, verbos, citações) não mede qualidade.
- `+1` exige evidência de desenvolvimento, e cada ID se avalia sozinho. Pontuação comum (ponto final, vírgula) não gera `−1` automático.
- CCR e CPM descrevem o texto; não viram nota (nada de `nota = 1000 × CPM`). A nota vem só de C1–C5.
- Avaliação temática completa exige o tema. A nota é `NOTA PEDAGÓGICA ESTIMADA`, nunca oficial.

## Nota como faixa

Cada competência vai de 0 a 200, em degraus de 40 (0, 40, 80, 120, 160, 200). Entregue o valor estimado, a confiança (alta, média, baixa) e a faixa plausível. No cartão da `stuartmill-inep`, esse valor é o central e a faixa segue `response_standard.md` (mínimo ±40). A C1 sai nos dois modos: (a), com ortografia, é a oficial e entra no total; (b), sem ortografia, é diagnóstico. Não simule a média de dois corretores como se fosse a oficial. O total é a soma, com ressalva e recomendação de validação humana.

## Formato de saída

A nota C1–C5 sai sempre no cartão de 5 blocos da skill `stuartmill-inep` (`references/response_standard.md` dela), com a C1 nos dois modos. ZERO, CCR e CPM entram no bloco 2 como leitura, sem virar nota. Quando o aluno pede `/relatorio-completo`, as seções A–J se anexam ao relatório de 12 seções (só se a correção passou por esta skill), nesta ordem: A Integridade · B Original · C Parametrizado · D Mapa · E Ledger ZERO · F Matriz CCR · G Dashboard · H C1–C5 · I CPM · J Prioridades. Frases curtas, uma ideia por parágrafo, tabelas onde houver comparação. Gabarito completo em `references/pipeline.md`.

Cada afirmação traz o trecho literal e o rótulo de fonte: `[P]` primária (cartilha, matriz, prova), `[S]` secundária (portais, relatórios), `[PRJ]` regra do projeto, `[X]` não verificado. Separe observação, inferência, hipótese e recomendação.

## Ambientes

- **Com shell:** use `scripts/dashboard.py`. Salve a saída em arquivo se o relatório for longo.
- **Sem shell:** aplique as regras à mão. Diga que as contagens são `ESTIMATIVA`.
- **Foto da folha:** transcreva primeiro e peça confirmação da transcrição antes de contar desvios. Um erro de leitura vira falso desvio.
- **Texto digitado pelo aluno:** erro de digitação pode não ser erro de escrita. Marque `[TRANSCRIÇÃO?]` e pergunte uma vez.
