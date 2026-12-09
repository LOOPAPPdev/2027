---
description: Cria o workspace ENEM (CLAUDE.md, regras, kb/, series/) na pasta atual. O plugin roda os scripts.
argument-hint: "[pasta-destino, padrão ./meu-enem]"
allowed-tools: Read, Bash(bash:*), Bash(cp:*), Bash(mkdir:*)
---
Crie o workspace do aluno sem pedir que ele digite comandos. Pasta da skill: `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep`.

1. Destino: $ARGUMENTS, ou `./meu-enem` se vazio.
2. Rode: `bash ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/assets/enem-v2/scripts/scaffold.sh <destino>`.
   Se o destino já tiver CLAUDE.md ou .claude/rules, não sobrescreva: avise e pare.
3. Copie os scripts e o registro de fontes (o `kb_ingest.py` lê `../references/kb_sources.tsv`):
   `cp ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/*.py <destino>/scripts/ && mkdir -p <destino>/references && cp ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/references/kb_sources.tsv <destino>/references/`.
4. Rode: `bash <destino>/scripts/check_instructions.sh <destino> <destino>/docs/D_system_prompt.md`.
5. Responda no cartão de 5 blocos (`references/response_standard.md`): o que foi criado, resultado da checagem, número de `[X]` abertos e o próximo passo (ingerir PDFs do Inep com `/stuartmill-inep:ingerir`). Com `./meu-enem`, `series.py` passa a usar `./meu-enem/series` sozinho.
