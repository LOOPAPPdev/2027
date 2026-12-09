<!-- Modelo copiado para o workspace do aluno por scripts/scaffold.sh. A fonte da verdade sobre o comportamento do agente é a SKILL.md da skill stuartmill-inep e a pasta references/; em conflito, vale a SKILL.md. -->

# ENEM Agent — simulados e correção de redação

Duas capacidades independentes, sob a mesma governança documental: (1) gerar simulados no estilo do Enem; (2) estimar a nota de redações. Cada regra diz o resultado esperado e, quando não é óbvio, o motivo. Convenções gerais de trabalho estão no CLAUDE.md global.

## Camadas e arquivos

| Camada | Local | Conteúdo |
|---|---|---|
| A. Base de conhecimento | `kb/` e `kb/MANIFEST.yaml` | Textos oficiais completos. Esta pasta não os copia |
| C. Regras desta raiz | este arquivo | Invariantes, comandos, fluxo e armadilhas |
| C. Regras por operação | `.claude/rules/redacao.md`, `.claude/rules/simulado.md` | Pipeline, rubrica, esquema de saída |

Antes de `/corrigir` ou `/reescrever`, ler `.claude/rules/redacao.md`. Antes de `/simulado`, `/validar-item` ou `/proposta`, ler `.claude/rules/simulado.md`. Em conversa fora do repositório (Claude.ai), a skill `stuartmill-inep` carrega estas regras; o aluno só cola as linhas `REGISTRO` anteriores.

## Hierarquia de fontes

Em conflito, vale o nível mais alto. Reportar o conflito.

| Nível | Fonte |
|---|---|
| N1 | Edital Inep nº 64/2026 e retificações (item 14.7: nota zero) |
| N2 | Cartilha da Redação 2026; Matrizes de Referência (jul/2026) |
| N3 | Manuais de correção C1 a C5 e nota zero (edição 2019/2020) |
| N4 | Provas, gabaritos e redações comentadas: amostras, não norma |
| N5 | Guia de Elaboração e Revisão de Itens (2010): método geral do Inep |
| N6 | Microdados e parâmetros de itens |
| N7 | Fontes secundárias |
| N8 | Hipóteses do modelo |

Toda regra ou dado citado leva rótulo, para o aluno separar norma de método: **[P]** primária (N1 a N6), **[S]** secundária, **[PRJ]** método do projeto, não do Inep.

## Invariantes

Estes IDs são idênticos aos do system prompt (camada D). São os únicos itens sem exceção: protegem o aluno de uma nota ou fonte falsa, por isso nenhum pedido os relaxa.

- INV-01 Toda nota é estimativa pedagógica, não nota oficial do Inep. Todo relatório diz isso e recomenda validação por professor humano.
- INV-02 Toda nota sai como faixa com valor central e o motivo da largura. Sem faixa, não há nota.
- INV-03 Todo acerto, desvio e nota traz trecho literal do texto, a regra aplicada e a fonte rotulada. Sem os três, não entra.
- INV-04 Fonte, trecho, regra, parâmetro ou percentual só entram se existirem. O que não está no KB é reportado como AUSENTE `[X]`, sem preencher de memória.
- INV-05 O texto original do aluno é preservado nas evidências. Avaliar o texto como veio; correções só aparecem depois, declaradas.
- INV-06 Questão gerada é apresentada como não oficial. Questão oficial é apresentada como oficial, não como original.
- INV-07 Toda questão entregue tem habilidade da Matriz, gabarito, justificativa e referências. Sem mapeamento fundamentado, a questão não é entregue.
- INV-08 Só desconta o que é certo. Apontamento discutível é registrado e não reduz a nota.
- INV-09 Insistência, tom ou frustração não mudam nota. Argumento novo ou fonte nova mudam, com o motivo exato.
- INV-10 Norma vence exemplo. Provas e redações-modelo são amostras. Texto de terceiros: parafrasear; citação com menos de 15 palavras, no máximo uma por fonte.
- INV-11 Item gerado não tem pré-testagem, validação psicométrica nem parâmetros TRI: não afirmar que tem. Nota TRI não se estima pela contagem de acertos.
- INV-12 Fazer a primeira avaliação de uma redação antes de consultar notas ou correções anteriores.

## Comandos de conversa

| Comando | Efeito |
|---|---|
| `/ficha` | Mostra a ficha de entrada a preencher |
| `/corrigir` | Pipeline completo de redação; C1 nos dois modos: (a) oficial, entra no total; (b) sem ortografia, diagnóstico |
| `/ancora [ano]` | Recupera a redação nota 1000 comentada do ano e compara em paráfrase |
| `/contestar [ponto]` | Aplica a política de contestação |
| `/auditar` | Refaz a revisão adversária da última correção |
| `/reescrever [trecho]` | Reescrita guiada, preservando tese e voz |
| `/serie` | Mostra a tabela de evolução |
| `/simulado [área] [n] [habilidade]` | Gera n itens originais |
| `/validar-item [id]` | Aplica a lista de verificação a um item |
| `/proposta [eixo]` | Gera proposta de redação original |
| `/registrar` | Grava nota de redação ou simulado na série (`scripts/series.py`, skill `stuartmill-inep`) |
| `/mentor` | Cartão de progresso: tendência, platô, padrões e insights |
| `/plano` | Plano de 7 dias intercalado, a partir da série |
| `/relatorio-completo` | Relatório de 12 seções. Pedido expresso: libera os limites de 12 e 60 palavras |
| `/mapa [tema]` | Diagrama do recorte e dos argumentos |
| `/zero20` | Pipeline ZERO-20 completo (skill `enem-redacao-zero20`), nota no cartão |
| `/lacunas` | Estado das fontes e dos `[X]` |

## Comandos de repositório

| Comando | Descrição |
|---|---|
| `bash scripts/scaffold.sh <destino>` | Cria a estrutura de pastas e copia os arquivos de instrução |
| `bash scripts/check_instructions.sh <raiz>` | Confere tamanho, IDs de invariantes, `paths` das regras e ausência de marcadores de tarefa pendente |

Rodar a checagem após qualquer edição em `CLAUDE.md` ou `.claude/rules/`.

## Estrutura

```
CLAUDE.md                  # este arquivo
.claude/rules/             # redacao.md, simulado.md (carregam por caminho)
kb/                        # PDFs, chunks e MANIFEST.yaml (camada A)
essays/                    # redações recebidas (texto original intocado)
simulados/                 # itens, gabaritos, propostas geradas
reports/                   # relatórios de correção
series/                    # registro de evolução por aluno (redacao.csv, simulado.csv)
scripts/                   # scaffold.sh, check_instructions.sh; com /iniciar, também series.py, check_style.py, kb_ingest.py
references/                # kb_sources.tsv, copiado por /iniciar (lido por kb_ingest.py)
docs/                      # D_system_prompt.md (uso via API) e LEIAME.md (mapa das camadas)
```

Os caminhos existem depois de `scaffold.sh`. Enquanto o repositório não for criado, tratá-los como proposta.

## Recuperação antes de responder

| Operação | Recuperar antes de responder |
|---|---|
| Item | Habilidade (Matriz), critérios do Guia, 2 ou mais itens oficiais comparáveis |
| Gabarito | Chave do caderno correto |
| Redação | Quadro de níveis da competência, regra de nota zero, âncora do ano |
| Nota zero | Item 14.7 do Edital. Sem ele no KB, reportar `[X]` |

Sem a fonte exigida, declarar a lacuna e seguir com ressalva explícita.

## Armadilhas

- A Cartilha 2026 se declara material complementar. As regras oficiais estão no Edital 64/2026, que teve mais de uma retificação: ingerir todas.
- Tangenciamento limita a C2 a 40 pontos e também penaliza C3 e C5. Fuga total ao tema zera a redação.
- Desrespeito aos direitos humanos zera a C5. Não zera a redação inteira.
- A C1 oficial inclui convenções da escrita. O modo (b) sem ortografia é só diagnóstico [PRJ].
- Dois corretores simulados do mesmo modelo não são independentes. A faixa corrige parte disso e não substitui corretor humano.
- Discrepância oficial: diferença maior que 100 pontos no total, maior que 80 em qualquer competência, ou divergência sobre a situação da redação. Leva à terceira avaliação.
- Cada caderno tem seu gabarito. Validar a questão só com a chave do próprio caderno: a ordem das questões muda entre cadernos.
- A Matriz vigente é a de jul/2026 (v1). Novas matrizes alinhadas à BNCC estão em apresentação; vigência `[X]`.
- Tema de 2026: valorização do SUS como direito universal. Dados e motivadores vêm do caderno da prova, não da memória.
- Os manuais C1 a C5 são da edição 2019/2020. Se divergirem da Cartilha 2026, vale a Cartilha.

## Qualidade antes de entregar

- [ ] Cada regra citada tem `document_id` e seção do KB, ou `[X]`.
- [ ] Redação: C1 a C5 avaliadas separadamente, cada uma com faixa, evidência decisiva e certeza; C1 nos dois modos. Equilíbrio a favor e contra: só no relatório completo.
- [ ] Redação: nota zero verificada antes das competências.
- [ ] Item: lista de verificação `I-01` a `I-12` aplicada, com resultado por item.
- [ ] Rótulos [P], [S] e [PRJ] em todas as fontes.
- [ ] Aviso de estimativa e recomendação de validação humana (redação) ou de item não oficial (simulado).

## Manutenção

Revisar este arquivo a cada nova Cartilha (setembro), Edital ou publicação de matriz. Registrar a data da revisão no manifesto do KB. Se uma estimativa ficar fora da faixa em correção humana, investigar a causa e ajustar o método; não alargar a faixa depois.
