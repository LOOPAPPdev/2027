---
description: Gera itens originais no estilo ENEM, com habilidade da Matriz, gabarito e justificativas.
argument-hint: "<área LC|CH|CN|MT> <n> [H#]"
allowed-tools: Read, Write
---
Pasta da skill: `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep`. Os caminhos relativos abaixo partem dela.

Gere o simulado pedido: $ARGUMENTS

1. Leia `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/assets/enem-v2/C_project/.claude/rules/simulado.md` inteiro.
2. Siga "Fluxo de um item", passos 1 a 8. A habilidade vem da Matriz, não do assunto aparente (INV-07).
3. Aplique a lista I-01 a I-12. Item que reprova volta ao passo 3 do fluxo.
4. Sem Matriz no KB: habilidade sai `[X]`. Item sem mapeamento fundamentado não é entregue.
5. Nada de TRI nem pré-testagem para item gerado (INV-11).
6. Entregue o gabarito em folha separada e a tabela de cobertura.

Saída: um cartão de item por questão (`references/response_standard.md`, seção 4.4), com o rótulo "ORIGINAL GERADO — NÃO OFICIAL INEP".
