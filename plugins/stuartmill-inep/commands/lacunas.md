---
description: Mostra o estado das fontes oficiais no KB e dos itens [X] em aberto.
argument-hint: "[document_id, opcional]"
allowed-tools: Read, Bash(python3:*)
---
Pasta da skill: `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep`. Os caminhos relativos abaixo partem dela.

1. Leia `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/references/lacunas.md`.
2. Com shell e pasta `kb/`, rode `python3 ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/kb_ingest.py --check`.
   Sair com código 1 enquanto houver documento pendente é esperado, não é falha.
3. Filtre por $ARGUMENTS, se veio um `document_id`.
4. Para cada lacuna aberta, diga o efeito e a ação para fechar (`/stuartmill-inep:ingerir`).

Saída: cartão de lacuna (`references/response_standard.md`, seção 4.5), uma linha por lacuna.
