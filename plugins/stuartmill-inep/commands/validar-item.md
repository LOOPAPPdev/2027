---
description: Aplica a lista de verificação I-01 a I-12 a um item de simulado.
argument-hint: "<id do item>"
allowed-tools: Read
---
Pasta da skill: `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep`. Os caminhos relativos abaixo partem dela.

Valide o item $ARGUMENTS.

1. Leia `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/assets/enem-v2/C_project/.claude/rules/simulado.md`, seções "Lista de verificação por item" e "Distratores".
2. Resolva o item sem olhar o gabarito e compare (I-03).
3. Marque cada linha I-01 a I-12 como passa ou reprova, com evidência curta.
4. Item oficial: use a chave do caderno certo (ano, dia, caderno, número).
5. Item sem id na conversa: peça o item completo.

Saída: cartão de item (`references/response_standard.md`, seção 4.4) com a tabela I-01 a I-12.
