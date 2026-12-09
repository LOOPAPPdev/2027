---
description: Gera um diagrama do recorte do tema e dos argumentos de uma redação.
argument-hint: "<tema>"
allowed-tools: Read, Write
---
Pasta da skill: `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep`. Os caminhos relativos abaixo partem dela.

Monte o mapa conceitual do tema: $ARGUMENTS

1. Leia `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/assets/enem-v2/C_project/.claude/rules/redacao.md`, parágrafo "Mapa de recorte (C2)".
2. Escreva o assunto geral e o específico. Ligue tese, argumentos e proposta ao recorte.
3. Havendo redação na conversa, ligue cada parágrafo ao recorte e marque desvio de tema.
4. Gere o diagrama em Mermaid (ou SVG, se pedido). Ver `references/response_standard.md`, seção 6.

Saída: diagrama e até 3 frases de leitura. Sem cartão.
