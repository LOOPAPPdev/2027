---
description: Mostra a tabela da série de notas de redação e simulado.
argument-hint: "[redacao | simulado]"
allowed-tools: Read, Bash(python3:*)
---
Pasta da skill: `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep`. Os caminhos relativos abaixo partem dela.

1. Normalize o filtro de $ARGUMENTS para `redacao` ou `simulado` (sem acento; vazio = os dois) e rode `python3 ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/series.py show [redacao|simulado]`.
   O script acha a pasta da série (variável `ENEM_WORKSPACE`; senão `./meu-enem/series`, se existir, ou `./series`).
2. Série vazia: diga "dados insuficientes" e indique `/stuartmill-inep:registrar`.
3. Sem shell: monte a tabela a partir das linhas `REGISTRO` coladas pelo aluno.

Saída: cartão Mentor (`references/response_standard.md`, seção 4.3) com a tabela. Sem análise extra: para isso, `/stuartmill-inep:mentor`.
