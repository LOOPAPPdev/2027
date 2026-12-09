# Mentoria — registro, padrões, platô e insights

Objetivo: o aluno vê dados de progresso e sabe se está subindo, oscilando ou parado. O mentor registra cada nota nova, calcula, aponta padrões e propõe o próximo experimento. Regras de ruído e série vêm de `assets/enem-v2/C_project/.claude/rules/redacao.md` ("Série e evolução"). Aqui não se duplicam: aqui se operam.

## 1. Onde ficam os dados

| Ambiente | Dados | Como |
|---|---|---|
| Claude Code ou Agent SDK | `$ENEM_WORKSPACE/series/`, senão `./meu-enem/series/`, senão `./series/` | `python3 scripts/series.py ...` |
| Claude.ai Project (sem arquivos persistentes) | Linhas `REGISTRO` coladas pelo aluno | O aluno cola o histórico na conversa. Grave num arquivo temporário e rode o script. Sem execução de código, aplique a seção 3 à mão |

Cada cartão termina com uma linha `REGISTRO`. O aluno a guarda (notas do Project ou arquivo). Sem esse hábito, não há série. Diga isso uma vez, na primeira correção.

## 2. Fluxo `/registrar` e `/mentor`

1. Conferir o dado: data, tema, ano da prova, valor central e faixa por competência, C1 nos dois modos (redação) ou área, n, acertos e erros (simulado).
2. Rodar `series.py add-redacao` ou `add-simulado`. O script valida faixas e formatos.
3. Redação: só registrar **depois** de concluir a primeira avaliação (INV-12). A nota vem dos corretores simulados A e B, não do pedido do aluno: só assim a série mede o texto.
4. Rodar `series.py mentor`. Pedido só sobre uma série: `--so redacao` ou `--so simulado`, e `--area` para uma área. Colar o cartão. Acrescentar no máximo 2 frases de contexto no bloco 1.
5. Se houver menos de 3 registros: dizer "dados insuficientes" e pedir o próximo registro. Não inventar tendência.

Erros de simulado entram como `H<1-30>:<tipo>`. Tipos: `interpretacao`, `conteudo`, `calculo`, `atencao`, `tempo`, `chute`, `outro`. O aluno informa o tipo. Se não souber, `outro`. Habilidade só entra se vier do mapa de itens oficial ou do gabarito comentado; sem isso, não atribuir pelo assunto (INV-07, `unmapped`).

## 3. Regras de análise [PRJ]

| Tema | Regra | Motivo |
|---|---|---|
| Comparabilidade | A tendência usa a C1 no modo (a); o (b) fica em `c1_b` e mostra o custo da ortografia | Só o (a) é comparável à grade oficial |
| Ruído da redação | Variação de até 40 pontos é ruído | Margem de 40 a 80 por competência |
| Tendência (alta ou queda) | Duas variações seguidas, mesmo sinal, cada uma acima de 40 | Uma variação isolada pode ser acaso |
| Indício | Três valores monótonos com variação líquida acima de 40, passos pequenos | Sinal fraco. Pedir mais um texto |
| Platô | Três últimos valores com amplitude de até 40 | Nada acima do ruído |
| Simulado: mudança | Dois últimos simulados da área contra os anteriores; teste binomial, z = 1,64 | Com 45 itens, mudanças abaixo de cerca de 15 pontos percentuais costumam ser ruído |
| Simulado: platô | Mínimo de 3 simulados na área e mudança dentro do ruído | Poder estatístico baixo: tratar como indício |
| Habilidade recorrente | Erro em 2 ou mais simulados distintos. A contagem de erros soma cada item errado, mesmo repetindo a habilidade no mesmo simulado | Um erro isolado é acaso provável |
| Revisão espaçada | 1, 3, 7, 14 e 30 dias após o último erro. O script lista as datas ainda por vir | Repetição espaçada |
| Simulado e TRI | Não estimar nota TRI por acertos (INV-11) | Itens têm parâmetros próprios |

Constantes ajustáveis em `series.py`: `NOISE`, `Z`, `REVIEW_DAYS`. Mudar uma delas exige motivo escrito no registro de mudanças.

## 4. Diagnóstico de platô

Platô descreve o dado. A causa é hipótese. Rotule cada causa como **hipótese [N8]** e proponha um teste curto (2 textos ou 1 simulado). Reavalie depois.

| Sinal | Hipótese | Teste de duas semanas |
|---|---|---|
| C3 parada em 120 | Texto preso aos motivadores (a Cartilha limita a 120 [P]) | Dois textos com dois argumentos que os motivadores não trazem |
| C5 oscila entre 80 e 120 | Elementos ausentes ou genéricos | Checar os cinco elementos antes de entregar |
| C1 parada em 160 | Desvio reincidente | Listar os três desvios mais repetidos; revisar em 1, 3 e 7 dias |
| C2 parada em 120 ou 160 | Recorte do tema só parcial | Escrever o recorte em uma frase antes de cada texto |
| C4 parada | Conectivos repetidos ou inadequados | Trocar três conectivos por texto e justificar |
| Área parada, erro dominante `interpretacao` | Leitura do enunciado | Sublinhar o comando da questão antes das alternativas |
| Área parada, erro dominante `conteudo` | Lacuna de objeto de conhecimento | Revisar o objeto ligado às habilidades recorrentes |
| Área parada, erro dominante `calculo` ou `atencao` | Etapa omitida | Resolver mostrando cada etapa |
| Área parada, erro dominante `tempo` | Ritmo | Simulado cronometrado por bloco |
| Área parada, erro dominante `chute` | Palpite sem eliminação | Eliminar duas alternativas por escrito |

Avise em toda leitura de série: tema e dificuldade diferentes podem explicar a variação. Um tema difícil derruba a nota sem mudar a habilidade.

## 5. Insights: formato

No máximo 3 por cartão. Cada insight tem três partes, uma por frase curta.

1. **Dado:** o número que sustenta (com n).
2. **Hipótese:** a causa provável, rotulada.
3. **Teste:** a ação que confirma ou derruba.

Exemplo: "C3 ficou em 120 em quatro textos. Hipótese: texto preso aos motivadores. Teste: dois textos com argumentos próprios."

Insight sem dado não entra. Elogio sem dado também não.

## 6. Plano (`/plano`)

Plano de 7 dias, intercalado (prática intercalada): alterne competência de redação, área de simulado e revisão espaçada. Use esta tabela.

| Dia | Bloco 1 | Bloco 2 | Revisão |
|---|---|---|---|
| 1 | Redação: foco do gargalo | Humanas: 10 itens das habilidades recorrentes | Datas do cartão |
| 2 | Natureza ou Matemática: 10 itens | Autoteste da competência | idem |
| 3–7 | Alternar, sem repetir o mesmo bloco dois dias seguidos | Um texto curto ou um conjunto de itens | idem |

Ajuste as áreas ao que os dados mostram. Cada bloco cita o dado que o justifica.

## 6.1 Visual

Pedido de gráfico: gere a série com a ferramenta de gráficos do ambiente (linha para totais, barras para áreas). Sem ferramenta, use a coluna "Série" do cartão. Um gráfico mostra n e a faixa de ruído (40 pontos).

## 7. Limites

- Poucos dados: n pequeno gera platô falso e alta falsa. Diga o n.
- Erros de simulado são informados pelo aluno: o tipo pode estar errado.
- Dois corretores simulados do mesmo modelo não são independentes.
- Estimativa pedagógica, não nota oficial. Validação humana recomendada.
