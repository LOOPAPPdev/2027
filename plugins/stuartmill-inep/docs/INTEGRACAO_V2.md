# Integração V2 — registro de decisões (09/12/2026)

## Origem de cada parte

| Parte do V2 | Origem | Observação |
|---|---|---|
| `skills/stuartmill-inep/` | A (`.skill`, build 06/12 16:42) | Base. Inclui `guia_de_uso.md`, `kb_sources.tsv`, `.claude/rules` e os scripts reescritos |
| Nota de caminhos, ponteiro ZERO-20, comandos do plugin na `SKILL.md` | B1 (plugin v1.0.1) | Reaplicados sobre A |
| `skills/enem-redacao-zero20/` | B2 (zip) | Descrição e gatilhos reduzidos (decisão 2) |
| `commands/` | B | 4 comandos reescritos para a CLI de A. 1 comando novo: `zero20` |
| `docs/fontes-originais/` | B | Movido em 09/12/2026 para `docs/fontes-originais/` na raiz do repositório (fora do plugin), com nomes sem espaço, minúsculos e com hífen |
| `README.md` | B | Reescrito para a CLI de A |
| `.claude-plugin/plugin.json` | B | Versão 2.0.0. O `plugin.json` do zip V2 anterior estava truncado e foi descartado |

## Decisões

1. **CLI de A vence a de B1.** `series.py` grava CSV (`--c 160,120,...`, áreas LC/CH/CN/MT). B1 gravava JSONL (`--c1..--c5`, áreas lin/hum/nat/mat). `kb_ingest.py` usa `kb_sources.tsv` e `--id/--local`. Os comandos de B foram reescritos.
2. **Gatilhos separados.** `stuartmill-inep` é a padrão em redação. `enem-redacao-zero20` só dispara com ZERO-20, `/zero20`, CCR, ledger, RAW schema, placeholders, parametrizar a redação, coerência macro, dashboard linguístico ou relatório A–J.
3. **Um cartão, dois níveis.** A nota sai no cartão de 5 blocos. As seções A–J do ZERO-20 ficam para `/relatorio-completo`.
4. **Decisão 5 revista em 09/12/2026.** C1 nos dois modos: (a) no total, (b) diagnóstico em `c1_b`.
5. **Removido de B:** `series.py export/import` e `registros.jsonl`. Não existem em A.

## Lacunas herdadas (não resolvidas aqui)

- `assets/zero20-coerencia-macro-3-passos.png` e `evals/ancora-nota-1000-2023/files/redacao.txt` não vieram em nenhuma fonte.
- O CSV `comparativo_stuartmill-inep_variaveis.csv` não foi enviado. As decisões acima vêm da comparação direta dos arquivos e das partes visíveis do relatório.
