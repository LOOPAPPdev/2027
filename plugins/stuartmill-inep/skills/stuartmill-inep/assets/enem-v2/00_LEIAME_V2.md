<!-- Modelo copiado para o workspace do aluno por scripts/scaffold.sh. A fonte da verdade sobre o comportamento do agente é a SKILL.md da skill stuartmill-inep e a pasta references/; em conflito, vale a SKILL.md. -->

# ENEM Agent V2 — mapa das camadas

> **O que são estes arquivos.** As camadas A, B, C e D são **modelos**. O `scripts/scaffold.sh` (chamado por `/stuartmill-inep:iniciar`) os copia para o workspace do aluno (padrão `./meu-enem`).
> **Fonte da verdade.** O comportamento do agente é definido pela `SKILL.md` da skill `stuartmill-inep` e pela pasta `references/` dela. Estes modelos repetem parte dessas regras para funcionar fora do plugin (Claude Code sem a skill, API, Claude.ai).
> **Em conflito, vale a `SKILL.md`.** Ao mudar uma regra, mude primeiro a `SKILL.md` ou `references/` e depois traga a mudança para cá.

Data: 06/12/2026. Substitui o "protocolo v2" de 06/12/2026 (correção de redação) e estende o escopo para geração de simulados.
Cada regra descreve o resultado esperado e, quando não é óbvio, o motivo. Os invariantes `INV-*` são os únicos itens sem exceção.

## 1. Quatro camadas complementares

| Camada | Arquivo | Onde vive | Papel | Muda quando |
|---|---|---|---|---|
| A. RAG / KB | `A_RAG_KB_v2.md` | `kb/` (manifesto + PDFs indexados) | Textos oficiais completos, metadados, regras de recuperação | Cada edição do Enem ou publicação do Inep |
| B. Global | `B_CLAUDE_global_v2.md` | `~/.claude/CLAUDE.md` | Convenções de trabalho do usuário, válidas em qualquer projeto | Raramente |
| C. Projeto | `C_project/CLAUDE.md` + `.claude/rules/*.md` | raiz do repositório | Regras operacionais extraídas das fontes: o que fazer e como, por operação | Quando a norma ou o método muda |
| D. System prompt | `D_system_prompt_v2.md` | campo `system` da API ou Agent SDK | Identidade, invariantes e contrato de saída em runtime sem Claude Code | Quando o contrato de saída muda |

## 2. Regra de não sobreposição

Cada regra mora em uma camada.

| Tipo de conteúdo | Camada |
|---|---|
| Texto normativo completo, tabelas oficiais, exemplos de prova | A (fica só em A: cópias em B, C ou D envelhecem sem aviso) |
| Idioma, modalidade RFC 2119, vocabulário de status, disciplina de fontes | B |
| Pipeline, rubrica operacional, esquemas de saída, comandos | C |
| Ferramenta de recuperação, contrato JSON, comportamento sem arquivos | D |

Duplicação intencional única: os invariantes `INV-01` a `INV-12` aparecem em C e em D, porque o Claude Code carrega C e a API carrega D, e cada runtime carrega só um dos dois. `scripts/check_instructions.sh` confere que os dois arquivos têm os mesmos IDs.

## 3. Precedência em conflito

1. Invariantes `INV-*` não são relaxados por B, por C ou por pedido do usuário (por exemplo, "dê a nota oficial").
2. Pedido explícito do usuário na conversa vence C e B em formato, tom e extensão.
3. C vence B em tudo que for ENEM. B não contém regra de ENEM.
4. O Claude Code concatena os arquivos em vez de sobrescrever; por isso o desenho evita conflito em vez de depender de ordem de leitura.

## 4. Mudanças em relação ao protocolo v2

Rótulos de fonte: **[P]** primária (Inep), **[S]** secundária, **[PRJ]** regra metodológica do projeto, não do Inep.

| # | Ponto | Protocolo v2 | V2 | Base |
|---|---|---|---|---|
| 1 | Tangenciamento na C2 | Tabela lista tangenciamento em 80 e 40 | Teto de 40 na C2, com penalização também em C3 e C5 | Cartilha 2026 [P] |
| 2 | Direitos humanos | "Penalizado na C5" | Nota 0 na C5 | Cartilha 2026 [P] |
| 3 | Hierarquia de fontes | Cartilha em 1º lugar | Edital Inep nº 64/2026 em 1º; a Cartilha se declara material complementar | Cartilha 2026 e Edital [P] |
| 4 | Discrepância | Limites de 80 e 100 pontos | Limites confirmados; acrescentado o caso de divergência sobre a situação da redação; persistindo após a terceira correção, banca de três corretores define a nota e descarta as anteriores | Cartilha 2026 e Edital 14.6.2.4 [P] |
| 5 | C1 modo (b) | Padrão: os dois modos | Modo (a) é o comparável à grade oficial (inclui convenções da escrita); modo (b) é diagnóstico | Cartilhas 2018 e 2024 [P] |
| 6 | Lista de nota zero | 6 itens | Acrescentados: língua estrangeira, ilegível (anulada), cópia desconsiderada na contagem de linhas; lista exata a conferir no item 14.7 do Edital | Cartilha 2026 [P] |
| 7 | Amostras de prova | 2023 a 2025 | 2024, 2025 e 2026 (2026 publicada em 18/11/2026); 2023 como histórica | Inep [P] |
| 8 | Matriz | Não versionada | Matrizes de Referência publicadas em 17/07/2026 (v1); novas matrizes alinhadas à BNCC em apresentação, vigência não confirmada | Inep [P] |
| 9 | Escopo | Só redação | Redação e simulados sob a mesma governança | Pedido do usuário |
| 10 | Rótulo [PRJ] | Não existia | Separa heurísticas do projeto (faixa, dois corretores simulados, ±40 de ruído, mapeamento 5 elementos → nível) das regras do Inep | Desenho |

Mantidos sem alteração, como método do projeto [PRJ]: faixa em vez de ponto, simetria de evidência, classes certo/discutível/descartado, política de contestação, série e evolução, reescrita guiada.

A decisão 5 altera o desenho original do protocolo. Em 06/12/2026 foi assumido o padrão (a), reversível, e a decisão **segue pendente de sua confirmação**. Lacunas: ver `references/lacunas.md` da skill `stuartmill-inep`.

## 5. Log de verificação

| Item | Status |
|---|---|
| Cartilha 2026 (data, limites de discrepância, tangenciamento, direitos humanos, relação com o Edital) | Verificado em trechos do PDF do Inep via busca. O PDF não pôde ser baixado (robots.txt); leitura integral pendente |
| Matrizes de Referência (publicação de 17/07/2026), provas e gabaritos 2026, tema de 2026 | Verificado via busca |
| Documentação Anthropic (CLAUDE.md, regras por caminho, Projects, search_result, prompting) | Verificado via busca |
| Edital nº 64/2026 (DOU): itens 3.1, 3.2, 14.4 a 14.8 | Verificado em trechos via busca. Lista completa do item 14.7 e retificações de 07/10 e 10/11/2026: **não lidas** — `[X]` |
| Manuais de correção C1 a C5 (conteúdo) | **Não verificado** — só a listagem no portal do Inep |
| Conteúdo das habilidades H1 a H30 por área | **Não verificado** — ingerir do PDF da Matriz |
| URL canônica do Guia de Elaboração e Revisão de Itens (só cópia em site municipal) | `[X]` |
| Disponibilidade de ITENS_PROVA 2024 a 2026 nos microdados | `[X]` |
| Vigência das novas matrizes (BNCC) | `[X]` |

## 6. Status

| Estado | Itens |
|---|---|
| Implemented | Arquivos A, B, C, D e scripts, nesta pasta |
| Tested | `scaffold.sh` e `check_instructions.sh` executados em diretório temporário: caso positivo aprovado; caso negativo (INV-07 removido do system prompt e `paths` removido de uma regra) reprovado como esperado |
| Published | Nenhum |
| Pending | Aprovação da decisão 5; ingestão real dos PDFs; criação do repositório; calibração com corretor humano; itens `[X]` da seção 5 |
