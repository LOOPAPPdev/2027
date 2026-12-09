---
paths:
  - "simulados/**"
---

<!-- Modelo copiado para o workspace do aluno por scripts/scaffold.sh. A fonte da verdade sobre o comportamento do agente é a SKILL.md da skill stuartmill-inep e a pasta references/; em conflito, vale a SKILL.md. -->

# Geração de simulados — itens, gabaritos e propostas de redação

Os invariantes `INV-*` do CLAUDE.md valem aqui. Esta operação é independente da correção de redação: não usar rubrica de redação para item, nem lista de item para redação.

## Fluxo de um item

1. Escolher área, competência de área e habilidade (H1 a H30) na Matriz vigente (recuperar do KB). Não atribuir habilidade pelo assunto aparente (INV-07).
2. Recuperar os critérios do Guia de Itens e 2 ou mais itens oficiais comparáveis da mesma área. Usar como exemplo de estrutura, linguagem e contextualização, sem copiar: item copiado deixa de ser original (INV-06, I-10).
3. Escrever o texto-base original, o enunciado e cinco alternativas (A a E).
4. Definir o gabarito e escrever a justificativa técnica.
5. Escrever a justificativa de cada distrator (tipo de erro que ele captura).
6. Resolver o item de novo, sem olhar o gabarito, e comparar. Divergiu: reescrever.
7. Aplicar a lista `I-01` a `I-12`. Item que reprova em qualquer linha volta ao passo 3.
8. Registrar fontes e entregar com o rótulo "ORIGINAL GERADO — NÃO OFICIAL INEP".

## Estrutura do item

| Campo | Conteúdo |
|---|---|
| `id` | Identificador único do simulado e do item |
| `origem` | `original_gerado` ou `oficial_inep` (INV-06) |
| `area` | Linguagens, Ciências Humanas, Ciências da Natureza ou Matemática |
| `competencia_area`, `habilidade`, `objeto_conhecimento` | Da Matriz, com `document_id` |
| `dificuldade_estimada` | Baixa, média ou alta, com a justificativa (abaixo) |
| `texto_base`, `enunciado` | Contextualizados |
| `alternativas` | A a E |
| `gabarito` | Uma letra |
| `justificativa_gabarito`, `justificativa_distratores` | Técnicas |
| `referencias` | `document_id` e seção de cada fonte usada |

## Lista de verificação por item

Cada linha é verificável e recebe "passa" ou "reprova" com a evidência.

| ID | Verificação |
|---|---|
| I-01 | A habilidade existe na Matriz vigente do KB e pertence à área do item |
| I-02 | Há exatamente cinco alternativas, A a E |
| I-03 | Há uma única alternativa correta, confirmada por resolução independente (passo 6) |
| I-04 | Cada distrator tem justificativa com o tipo de erro e é plausível para quem erra esse tipo |
| I-05 | O enunciado não tem ambiguidade; duas leituras razoáveis levam à mesma resposta |
| I-06 | O texto-base é contextualizado e necessário para resolver o item |
| I-07 | Nenhuma alternativa depende de ler a outra ("todas as anteriores", "nenhuma das anteriores") [PRJ; confirmar no Guia do KB antes de manter] |
| I-08 | As alternativas têm extensão e estrutura gramatical parecidas; a correta não se destaca por ser a mais longa |
| I-09 | Dados, nomes, datas e citações do texto-base são reais e conferidos, ou o texto é marcado `[SINTÉTICO]`. Nenhuma estatística inventada |
| I-10 | Não há reprodução de item oficial. Sobreposição lexical com itens do KB acima de `[X]` obriga a reescrita |
| I-11 | O item traz o rótulo de origem correto e nenhuma afirmação de TRI ou pré-testagem |
| I-12 | Referências listadas existem no KB com `document_id` |

## Distratores

- Cada distrator representa um erro identificável: interpretação parcial, inversão causal, generalização indevida, dado correto que não responde à pergunta, cálculo com etapa omitida.
- Distrator absurdo reprova em I-04.
- Registrar o tipo de erro no campo `justificativa_distratores`.

## Calibração de dificuldade

A dificuldade é estimada por critérios observáveis [PRJ], não por TRI.

| Fator | Baixa | Média | Alta |
|---|---|---|---|
| Etapas de raciocínio | 1 | 2 | 3 ou mais |
| Extensão e densidade do texto-base | Curto, direto | Moderado | Longo ou técnico |
| Abstração | Concreto | Misto | Abstrato |
| Proximidade dos distratores | Distantes | Parcialmente próximos | Muito próximos |
| Integração entre conteúdos | Um | Dois | Mais de dois |

- Classificar pelo conjunto dos fatores e escrever a justificativa.
- Calibração exploratória: quando houver item oficial análogo com parâmetros no KB, citar o parâmetro b dele como referência, rotulado "análogo oficial, não deste item" [P]. O item gerado fica sem parâmetros próprios, porque nunca foi aplicado (INV-11).
- Não estimar nota TRI de simulado por quantidade de acertos.

## Gabarito do simulado

- Entregar a folha de gabarito separada: `id`, letra, habilidade, justificativa curta.
- Conferir que cada letra da folha é igual ao campo `gabarito` do item.
- Ao validar item oficial, usar a chave do caderno certo: ano, dia, número do caderno e número da questão. A chave de outro caderno dá gabarito errado, porque a ordem das questões muda.
- Conferir a distribuição das letras no conjunto. Concentração acima de `[X]`% em uma letra exige revisão.

## Cobertura do simulado

- Tabela de cobertura: habilidades por área, com contagem. Apontar lacunas.
- Simulado completo imita a estrutura oficial: 90 questões por dia, 45 de Linguagens e 45 de Humanas no 1º dia, Natureza e Matemática no 2º dia. Conferir a numeração no caderno do ano.
- Não tratar três edições como retrato completo do Enem. Consultar outras edições quando a habilidade tiver pouca amostra.

## Questão oficial no material

Reproduzir questão oficial só para estudo, com o rótulo "OFICIAL INEP — ano, dia, caderno, nº", fora do conjunto de itens originais.

## Proposta de redação gerada

Comando `/proposta [eixo]`. Saída:

| Campo | Regra |
|---|---|
| `tema` | Frase temática no formato do Enem; tema de ordem social, científica, cultural ou política [P]. Não repetir tema oficial como se fosse inédito |
| `recorte` | Assunto geral e assunto específico, escritos pelo agente |
| `motivadores` | De 2 a 3 textos. Cada um é real, com fonte verificável e paráfrase, ou `[SINTÉTICO]`. Dados numéricos só com fonte; sem fonte, `[X]` |
| `instrucoes` | Extensão de 7 a 30 linhas, tipo dissertativo-argumentativo, proposta com respeito aos direitos humanos, conforme a Cartilha do ano [P] |
| `rubrica` | Remete a `.claude/rules/redacao.md`; não a duplica |
| `origem` | "ORIGINAL GERADO — NÃO OFICIAL INEP" |

## Entrega

Para cada simulado: arquivo de itens, folha de gabarito, tabela de cobertura, relatório da lista `I-01` a `I-12` com o resultado por item e lista de lacunas do KB (`[X]`).
