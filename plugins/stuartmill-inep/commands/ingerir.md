---
description: Registra um PDF oficial do Inep no KB (hash, cópia, manifesto). Exige o PDF enviado pelo aluno.
argument-hint: "[document_id] [arquivo.pdf]"
allowed-tools: Read, Bash(python3:*)
---
Pasta da skill: `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep`. Os caminhos relativos abaixo partem dela.

Pedido: $ARGUMENTS. Script: `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/kb_ingest.py`.

1. Rode `python3 ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/kb_ingest.py --list` e mostre os `document_id` pendentes.
2. O ambiente pode não ter internet. Sem arquivo enviado pelo aluno, peça o PDF e diga qual `document_id` ele cobre. Id fora da lista: não invente; informe que o registro é `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/references/kb_sources.tsv`.
3. Rode: `python3 ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/kb_ingest.py --id <document_id> --local <arquivo.pdf>`. Com internet, `--all` tenta baixar todos.
4. Rode `python3 ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/kb_ingest.py --check`. Documento sem sha256 é rejeitado (KB-04). Código 1 com pendentes é esperado.
5. Avise que a divisão em chunks e o índice ainda não foram feitos (`assets/enem-v2/A_RAG_KB_v2.md` §5). Se a lacuna fechar, diga ao aluno qual linha de `references/lacunas.md` muda; o arquivo do plugin é só leitura e se perde na atualização.
