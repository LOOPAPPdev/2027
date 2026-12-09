# Stuartmill INEP — plugin v2.1.0

Corrige redação, gera simulados originais, registra notas e faz mentoria. Tudo roda na conversa. O plugin não envia dados para serviços externos e não usa conectores.

## 1. O que tem dentro

| Parte | Para que serve |
|---|---|
| Skill `stuartmill-inep` | Agente principal. Corrigir, simular, registrar, mentoria. Cartão de 5 blocos |
| Skill `enem-redacao-zero20` | Pipeline ZERO-20: ledger −1/+1, CCR, RAW schema, dashboard, calibração contra nota 1000 |
| `skills/stuartmill-inep/scripts/series.py` | Guarda a série (CSV) e gera o resumo do mentor |
| `skills/stuartmill-inep/scripts/check_style.py` | Confere frases de até 12 palavras e parágrafos de até 60 |
| `skills/stuartmill-inep/scripts/kb_ingest.py` | Registra PDFs oficiais no KB com sha256 (fontes em `references/kb_sources.tsv`) |
| `skills/enem-redacao-zero20/scripts/dashboard.py` | Contagens mecânicas da redação |
| `skills/stuartmill-inep/assets/enem-v2/` | Camadas A, B, C, D, `scaffold.sh`, `check_instructions.sh`. A pasta `C_project/.claude/rules` é oculta |
| `commands/` | 19 comandos: os 17 da tabela da skill (`ficha`, `corrigir`, `ancora`, `contestar`, `auditar`, `reescrever`, `serie`, `simulado`, `validar-item`, `proposta`, `registrar`, `mentor`, `plano`, `mapa`, `zero20`, `relatorio-completo`, `lacunas`) mais `iniciar` e `ingerir` |
| `docs/fontes-originais/` (na raiz do repositório) | Relatórios e pipelines de origem, com nomes sem espaço. Não são carregados sozinhos nem vão no zip do plugin |

## 2. Qual skill responde

| Pedido | Skill |
|---|---|
| "Corrija", "nota", `/corrigir`, simulado, registro, mentor (padrão) | `stuartmill-inep` |
| Só pedido explícito: "ZERO-20", "CCR", "ledger", "placeholders", "RAW schema", "dashboard linguístico", seções A–J, `/zero20` | `enem-redacao-zero20` |

Se o Claude escolher a errada, diga "use a skill ZERO-20" ou "use a Stuartmill". A nota final sempre sai no cartão da `stuartmill-inep`.

## 3. Instalar

1. claude.ai: **Customize > Plugins > Add > Upload plugin** e escolha o `.zip` da pasta `plugins/stuartmill-inep`.
2. Pergunte: "quais skills você tem dos plugins?". Devem aparecer `stuartmill-inep` e `enem-redacao-zero20`.
3. Peça: "corrija esta redação" e cole o texto.
4. Claude Code, teste local: `claude --plugin-dir plugins/stuartmill-inep` (aceita também o `.zip`).

No Cowork e no Claude Code os comandos têm o formato `/stuartmill-inep:registrar`. No chat do claude.ai os comandos viram skills: escreva o que quer ("registre minha nota").

## 4. Uso do dia a dia

Comandos completos e resultados esperados: `skills/stuartmill-inep/references/guia_de_uso.md`.

| Quero | Digito |
|---|---|
| Corrigir | `/corrigir` e cole tema, ano e texto |
| Pipeline ZERO-20 | `/zero20` |
| Discordar de um ponto | `/contestar <ponto>` |
| Gerar itens | `/simulado CH 10 H12` |
| Gravar nota | `/registrar` |
| Ver evolução e platô | `/mentor`, `/serie`, `/plano` |
| Estado das fontes | `/lacunas` |

## 5. Ambientes

| Ambiente | Como a série funciona |
|---|---|
| Com shell (Claude Code, Cowork) | `series/redacao.csv` e `series/simulado.csv` na pasta de trabalho. Os scripts rodam sozinhos |
| Chat do claude.ai | O sandbox não guarda arquivos entre conversas. Cada registro devolve uma linha `REGISTRO`. Guarde. Cole no início da próxima sessão |
| API sem arquivos | Use `skills/stuartmill-inep/assets/enem-v2/D_system_prompt_v2.md` como `system` |

## 6. Comandos do plugin

No Claude Code e no Cowork, todos têm o prefixo `/stuartmill-inep:`. No chat do claude.ai, escreva o pedido em linguagem natural.

| Comando | O que faz |
|---|---|
| `/stuartmill-inep:iniciar` | Cria o workspace (`./meu-enem`) e confere os invariantes |
| `/stuartmill-inep:ingerir` | Recebe o PDF e roda `kb_ingest.py --id ... --local ...` e `--check` |
| `/stuartmill-inep:ficha` | Mostra a ficha de entrada e o que falta |
| `/stuartmill-inep:corrigir` | Corrige C1–C5 em faixa, com a C1 nos dois modos, registra e roda o mentor |
| `/stuartmill-inep:contestar` | Aplica a política de contestação a um ponto |
| `/stuartmill-inep:auditar` | Revisão adversária da última correção |
| `/stuartmill-inep:reescrever` | Reescrita guiada que preserva tese e voz |
| `/stuartmill-inep:ancora` | Compara com a redação nota 1000 do ano, em paráfrase |
| `/stuartmill-inep:relatorio-completo` | Relatório de 12 seções (libera frases de até 20 palavras) |
| `/stuartmill-inep:zero20` | Roda o pipeline ZERO-20 e entrega a nota no cartão |
| `/stuartmill-inep:mapa` | Diagrama do recorte e dos argumentos |
| `/stuartmill-inep:simulado` | Gera itens originais com habilidade, gabarito e justificativas |
| `/stuartmill-inep:validar-item` | Lista I-01 a I-12 num item |
| `/stuartmill-inep:proposta` | Proposta de redação original |
| `/stuartmill-inep:registrar` | Pede os dados e roda `series.py add-redacao` ou `add-simulado` |
| `/stuartmill-inep:mentor` | Roda `series.py mentor` e monta o cartão |
| `/stuartmill-inep:serie` | Tabela da série (`series.py show`) |
| `/stuartmill-inep:plano` | Plano de 7 dias intercalado |
| `/stuartmill-inep:lacunas` | Estado das fontes e dos `[X]` (`kb_ingest.py --check`) |

A série fica em `ENEM_WORKSPACE`, se definida. Sem ela, em `./meu-enem/series` (se existir) ou `./series`.

Notas só aceitam degraus 0, 40, 80, 120, 160, 200. Áreas do simulado: LC, CH, CN, MT.

## 7. Regras que não mudam

- Nota é estimativa pedagógica. Valide com professor humano (INV-01).
- Nota sempre em faixa (INV-02). Sem TRI por acertos (INV-11).
- Insistir não muda a nota. Argumento novo ou fonte nova mudam (INV-09).
- Fonte que falta aparece como `[X]`. O plugin não inventa.

## 8. O que ainda falta

1. Ingerir os PDFs do Inep (Cartilha 2026, Edital 64/2026 e retificações, Matrizes, Guia de Itens). Até lá, o item 14.7 e os descritores saem como `[X]` ou `[S]`.
2. Confirmar a decisão 5 (C1 no modo a como oficial). Foi assumida em 06/12/2026 e é reversível.
3. Calibrar com corretor humano em 3 a 5 redações.
4. Dois arquivos citados não vieram nos pacotes: `assets/zero20-coerencia-macro-3-passos.png` e `evals/ancora-nota-1000-2023/files/redacao.txt`. Coloque-os em `skills/enem-redacao-zero20/` e remonte o zip.
5. Rodar os testes de comportamento (próxima rodada).

## 9. Atualizar o plugin

1. Edite os arquivos.
2. Mude `version` em `.claude-plugin/plugin.json`.
3. Se mexeu em `CLAUDE.md` ou `rules/`, rode `check_instructions.sh`.
4. Gere o zip de novo, com o conteúdo na raiz, e reinstale.

Histórico da integração: `docs/INTEGRACAO_V2.md`. Fontes originais: `docs/fontes-originais/` na raiz do repositório.

## Instalar pelo marketplace

```
/plugin marketplace add LOOPAPPdev/2027
/plugin install stuartmill-inep@loop-2027
```

No Claude Code 2.1.275 ou mais novo, um passo só também funciona:

```
/plugin install stuartmill-inep --marketplace LOOPAPPdev/2027
```
