# Guia de uso — skill stuartmill-inep

## 1. O que ela faz

Corrige redação. Gera simulados. Registra suas notas. Mostra se você evolui ou está em platô. Toda resposta sai em cartão fixo de cinco blocos.

```mermaid
flowchart LR
  A[Você envia texto ou resultado] --> B[Skill avalia]
  B --> C[Cartão de cinco blocos]
  C --> D[Linha REGISTRO]
  D --> E[Série de notas]
  E --> F[Cartão mentor: tendência, platô, insights]
  F --> A
```

## 2. Instalar

| Onde | Passo |
|---|---|
| Claude Code | Copie a pasta `stuartmill-inep` para `~/.claude/skills/`. Reinicie a sessão |
| Claude.ai | Envie `stuartmill-inep.skill` na área de Skills. Depende do plano |
| Projects | Ative a skill na conta. Nas instruções do Project, escreva: "Use stuartmill-inep para Enem" |
| Sem skills no plano | Use `assets/enem-v2/D_system_prompt_v2.md` como instruções do Project. Sem scripts: o mentor aplica as regras à mão |

Para criar a pasta do projeto no Claude Code: `/stuartmill-inep:iniciar` (roda `${CLAUDE_SKILL_DIR}/assets/enem-v2/scripts/scaffold.sh meu-enem` e copia os scripts).

## 3. Primeiro uso em três passos

1. Envie: `/corrigir` + tema + texto. Resultado esperado: cartão de correção com faixa, evidências e linha REGISTRO.
2. Guarde a linha REGISTRO. Em Project, cole no arquivo de notas. Em Claude Code, a skill grava em `series/`.
3. Após o terceiro registro, envie `/mentor`. Resultado esperado: tendência, platô e insights.

## 4. Comandos e resultados esperados

| Comando | Exemplo | Resultado esperado |
|---|---|---|
| `/corrigir` | `/corrigir Tema: ... [texto]` | Cartão: faixa total, 5 competências, 5 evidências, ações, autoteste |
| `/ficha` | `/ficha` | Campos de entrada que faltam |
| `/contestar` | `/contestar C3 nível 160` | Reanálise com argumento novo. Insistência não muda nota |
| `/auditar` | `/auditar` | Revisão adversária. Lista apontamentos retirados |
| `/reescrever` | `/reescrever 2º parágrafo` | Reescrita guiada que preserva sua tese e voz |
| `/ancora` | `/ancora 2025` | Comparação em paráfrase com a redação nota 1000 do ano |
| `/simulado` | `/simulado CH 10 H12` | 10 itens originais com habilidade, justificativa e gabarito separado |
| `/validar-item` | `/validar-item 03` | Tabela I-01 a I-12 com passa ou reprova |
| `/proposta` | `/proposta saúde` | Proposta original com motivadores |
| `/registrar` | `Fiz S4 de Humanas: 29/45. Errei H12:interpretação` | Registro validado e cartão de simulado |
| `/mentor` | `/mentor` | Tabelas com série, status e habilidades recorrentes |
| `/mentor` por escopo | `/mentor só Humanas` | Cartão só de Humanas |
| `/serie` | `/serie` | Todos os registros, em tabela |
| `/plano` | `/plano` | Plano de 7 dias intercalado, com datas de revisão |
| `/mapa` | `/mapa SUS` | Diagrama do recorte e dos argumentos |
| `/relatorio-completo` | `/relatorio-completo` | Relatório de 12 seções. Libera frases de até 20 palavras |
| `/zero20` | `/zero20 Tema: ... [texto]` | Pipeline ZERO-20; nota no cartão; A–J só com `/relatorio-completo` |
| `/lacunas` | `/lacunas` | Estado das fontes e dos itens `[X]` |

Você também pode escrever em linguagem natural. "Corrija minha redação" e "acertei 28 de 45" funcionam.

## 5. Rotina semanal

| Dia | Ação |
|---|---|
| 1 | Escreva uma redação. Envie com `/corrigir` |
| 2 | Faça 1 simulado de área. Informe acertos e erros |
| 3 | Revise as habilidades indicadas no cartão |
| 7 | Envie `/mentor`. Leia o platô e o plano |

## 6. Como ler o cartão mentor

| Status | Significado | O que fazer |
|---|---|---|
| alta | Duas subidas seguidas acima do ruído | Mantenha a rotina |
| queda | Duas quedas seguidas acima do ruído | Verifique tema, sono e mudança de método |
| platô | Três últimos valores dentro do ruído | Execute o teste de duas semanas do cartão |
| oscilação | Sobe e desce sem padrão | Colete mais textos no mesmo modo |
| dados insuficientes | Menos de 3 registros | Registre o próximo |

Ruído da redação: 40 pontos. Ruído do simulado: cerca de 15 pontos percentuais com 45 itens. Dados pequenos geram falsos platôs. Leia o n de cada linha.

## 7. Fechar as lacunas de fonte

1. `python3 ${CLAUDE_SKILL_DIR}/scripts/kb_ingest.py --list`
2. `... --all` baixa os PDFs. Download recusado: baixe no navegador e use `--id <document_id> --local <arquivo>`.
3. `... --check` deve mostrar "Pendentes: 0".
4. Peça: "confira o descritor da C3 nível 160 no KB". O texto literal substitui os resumos [S].

Status atual de cada lacuna: `references/lacunas.md`.

## 8. Limites

- Nota é estimativa pedagógica, não oficial. Busque revisão humana.
- Sem o KB, descritores vêm de resumos [S]. O cartão avisa.
- Simulado não gera nota TRI: itens gerados não têm parâmetros calibrados.
- A C1 sai nos dois modos: (a) oficial, entra no total; (b) diagnóstico. Para mudar, edite a linha "Modo da C1" em `redacao.md`.
- Memória entre conversas: só pelas linhas REGISTRO que você guarda.
