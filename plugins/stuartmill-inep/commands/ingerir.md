---
description: Registra um PDF oficial do Inep no KB (hash, cópia, manifesto). Exige o PDF enviado pelo aluno.
argument-hint: "[document_id] [arquivo.pdf]"
---
1. Rode `python3 <SKILL>/scripts/kb_ingest.py --kb kb --list` e mostre os `document_id` pendentes.
2. O ambiente pode não ter internet. Sem arquivo enviado pelo aluno, peça o PDF e diga qual `document_id` ele cobre. Id fora da lista: não invente; informe que o registro é `references/kb_sources.tsv`.
3. Rode: `python3 <SKILL>/scripts/kb_ingest.py --kb kb --id <document_id> --local <arquivo.pdf>`. Com internet, `--all` tenta baixar todos.
4. Rode `python3 <SKILL>/scripts/kb_ingest.py --kb kb --check`. Documento sem sha256 é rejeitado (KB-04).
5. Avise que a divisão em chunks e o índice ainda não foram feitos (`assets/enem-v2/A_RAG_KB_v2.md` §5). Atualize `references/lacunas.md` à mão se a lacuna fechar.

`<SKILL>` é `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep`. Se a variável estiver vazia, descubra com `find / -type d -name stuartmill-inep -path "*skills*" 2>/dev/null | head -1`.
