# Padrão de respostas — Stuartmill INEP

Base: *Protocolo Global de Comunicação, Linguística e Aprendizagem* (anexo do usuário). Este arquivo transforma o protocolo em cartões fixos. Todo retorno da skill usa um cartão. O motivo: o aluno compara respostas entre semanas, e formato estável torna a comparação possível.

## 1. Limites

| Regra | Limite | Como conferir |
|---|---|---|
| Frase | até 12 palavras | `python3 scripts/check_style.py resposta.md` |
| Parágrafo | até 60 palavras e uma ideia | idem |
| Célula de tabela e item de lista | contam como frase | idem |
| Exceção | só por pedido expresso do usuário | `/relatorio-completo` autoriza `--max-frase 20 --max-par 90` |

Rode o verificador antes de enviar qualquer cartão com mais de 10 linhas. Reprovou: reescreva a frase, não o conteúdo. Divida em duas frases ou troque por tabela.

Linhas seguidas, sem linha em branco ou lista entre elas, formam um só parágrafo. Separe ideias com linha em branco ou item de lista.

## 2. Esqueleto único de cinco blocos

Mapeia a sequência do protocolo (ideia central → explicação → aplicação → verificação → conclusão) e separa resultado, evidência de verificação e limites.

| Bloco | Conteúdo | Estratégia de aprendizagem |
|---|---|---|
| 1 IDEIA CENTRAL | Resultado em até 3 frases. Nota como faixa (INV-02) | Progressão temática: o mais importante primeiro |
| 2 EXPLICAÇÃO | Tabela e evidências. Cada evidência traz trecho, regra e fonte (INV-03) | Articulação lógica: causa, efeito, contraste |
| 3 APLICAÇÃO | De 1 a 3 ações, em ordem de ganho. Datas de revisão | Repetição espaçada; prática intercalada |
| 4 VERIFICAÇÃO | Fontes e checagens feitas. Um autoteste do aluno | Recuperação ativa; autoexplicação |
| 5 CONCLUSÃO | Limites, aviso de estimativa (INV-01), linha REGISTRO | Rigor: evidência, hipótese e incerteza separadas |

Ordem fixa. Bloco sem conteúdo traz "Sem dados." e não some. O aluno aprende onde procurar cada coisa.

## 3. O que não conta nos limites

Conteúdo-alvo tem forma própria. Cortá-lo em frases de 12 palavras mudaria o objeto avaliado.

| Conteúdo | Tratamento |
|---|---|
| Trecho literal da redação do aluno (INV-03, INV-05) | Linha com `>`. Não corrigir, não encurtar além do necessário |
| Trecho de norma oficial | Linha com `>`. Menos de 15 palavras, uma por fonte (INV-10) |
| Corpo de item gerado: texto-base, enunciado, alternativas | Estilo Enem. O pedido de simulado já é o pedido expresso |
| Motivadores de proposta de redação | Idem |
| Reescrita guiada de trechos do aluno | Preserva a voz do aluno (INV-05) |
| Código, CSV, linha REGISTRO | Bloco de código |

Tudo o mais (explicações, instruções, justificativas, comentários) obedece aos limites.

## 4. Cartões

### 4.1 Cartão de correção (`/corrigir`)

```
CARTÃO DE CORREÇÃO — <tema>, <AAAA-MM-DD>
1 IDEIA CENTRAL
Estimativa: faixa <lo>–<hi>, central <n>. C1 nos dois modos: total pelo (a).
Nota zero: <nenhum gatilho | gatilho>. Fonte: <rótulo> <document_id>, <seção>.
Gargalo: <C#> (<nota>). Maior ganho: <C#> (+<n>).
2 EXPLICAÇÃO
| Comp. | Central | Faixa | Certeza |
C1 (b), sem ortografia: <nota>. Diagnóstico; não entra no total.
Evidências decisivas (uma por competência):
> "<trecho literal>"
<C#> <a favor|contra>: <regra em até 12 palavras>. <rótulo> <document_id>, <seção>.
3 APLICAÇÃO
<1 a 3 ações, ligadas a competências>
4 VERIFICAÇÃO
Fontes: <document_id ou [X]>. Apontamentos retirados: <n>.
Autoteste: <pergunta de recuperação ativa>
5 CONCLUSÃO
Limites: <o que não foi verificado>. Estimativa pedagógica, não nota oficial do Inep.
Validação por professor humano recomendada.
REGISTRO: series.py add-redacao --data ... --ano ... --c ... --faixas ... --c1b ...
```

Regras de preenchimento:
- C1 nos dois modos: central, faixa e total usam o modo (a), o oficial. O modo (b) é uma linha de diagnóstico, registrada em `--c1b`.
- Competência: central = média dos corretores simulados A e B. Faixa = central ± max(40, |B−A|), limitada a 0–200.
- Total: central = soma. Faixa = central ± raiz da soma dos quadrados das margens, arredondada a 10. Com margem 40 em todas: ±90. [PRJ, hipótese de erros independentes; calibrar com corretor humano.]
- Uma evidência decisiva por competência: a que mais move a faixa. Prefira a evidência contra quando a central é menor que 200. Evidência sem trecho, regra e fonte não entra (INV-03). As demais, e o equilíbrio de a favor e contra, vão ao `/relatorio-completo`.
- Notas de A e B em níveis de 40; a central é a média, em múltiplos de 20.
- A e B divergem acima do limite (mais de 80 numa competência ou mais de 100 no total): faça uma terceira leitura e declare a divergência. Não ajuste A ou B para escondê-la: a divergência informa a incerteza da nota. Média das duas mais próximas: `[X]`, a confirmar no Edital 14.6.
- Nota zero é verificada antes de qualquer pontuação. Sem o item 14.7 do Edital no KB: `[X]` e ressalva.
- A série (`series.py mentor`) é consultada só depois da primeira avaliação (INV-12).

### 4.2 Cartão de registro de simulado (`/registrar simulado`)

```
CARTÃO DE SIMULADO — <sim_id>, <AAAA-MM-DD>
1 IDEIA CENTRAL
<área>: <acertos>/<n> (<pct>%). Mudança: <alta|queda|platô|dados insuficientes>.
2 EXPLICAÇÃO
| Habilidade | Erros | Tipo | Recorrente? |
3 APLICAÇÃO
Revisar <H#> em <data>. <Ação para o tipo de erro dominante>.
4 VERIFICAÇÃO
Autoteste: Explique com suas palavras por que o distrator atraiu você.
5 CONCLUSÃO
Sem nota TRI: contagem de acertos não a estima (INV-11).
REGISTRO: series.py add-simulado ...
```

### 4.2.1 Registro e mentoria no mesmo pedido

Use o cartão de simulado. No bloco 1 acrescente a leitura de tendência. No bloco 2 acrescente a tabela da área e os insights. Escopo do pedido: rode `series.py mentor --so simulado --area <área>` quando o aluno perguntar só de uma área. Uma linha na conclusão cita o estado da outra série, sem análise.

### 4.3 Cartão mentor (`/mentor`)

Saída direta de `python3 scripts/series.py mentor`. Preencha só o que o script não calcula: leitura do contexto (tema difícil? mudança de modo?) em até 2 frases no bloco 1. Detalhes em `mentoria.md`.

### 4.4 Cartão de item (`/simulado`, `/validar-item`)

Cabeçalho: `ITEM <id> — ORIGINAL GERADO — NÃO OFICIAL INEP`. Campos do esquema de `simulado.md`. Resultado da lista I-01 a I-12 em tabela: ID, passa ou reprova, evidência curta. Gabarito em folha separada.

### 4.5 Cartão de lacuna (qualquer pedido sem fonte)

```
LACUNA — <o que falta>
Falta: <document_id> [X]. Efeito: <o que não pode ser afirmado>.
Segue com ressalva: <o que foi feito mesmo assim, rotulado [S] ou [PRJ]>.
Para resolver: <ação do usuário em uma frase>.
```

## 5. Exemplo completo (dados fictícios)

```
CARTÃO DE CORREÇÃO — Tema fictício, 2026-12-06
```

**1 IDEIA CENTRAL**
Estimativa: faixa 610–790, central 700. C1 nos dois modos: total pelo (a).
Nota zero: nenhum gatilho. Fonte: [S] lista secundária; item 14.7 [X] ausente do KB.
Gargalo: C3 (120). Maior ganho: C5 (+40).

**2 EXPLICAÇÃO**

| Comp. | Central | Faixa | Certeza |
|---|---|---|---|
| C1 | 160 | 120–200 | média |
| C2 | 120 | 80–160 | alta |
| C3 | 120 | 80–160 | média |
| C4 | 160 | 120–200 | alta |
| C5 | 140 | 100–180 | baixa |

C1 (b), sem ortografia: 200. Diagnóstico; não entra no total.

> "A saúde é um problema, então o governo deve agir."

C3 contra: salto causal, sem dado nem exemplo. [P] INEP-CARTILHA-RED-2026, C3, nível 120.

> "O Ministério da Saúde deve ampliar as equipes, por meio de verbas federais."

C5 a favor: agente, ação e meio presentes. [P] INEP-CARTILHA-RED-2026, C5.

**3 APLICAÇÃO**
- Reescreva o 2º parágrafo com um dado e uma consequência.
- Complete a C5 com efeito e detalhamento.
- Revise o texto em 3 dias (repetição espaçada).

**4 VERIFICAÇÃO**
Fontes: INEP-CARTILHA-RED-2026 (via cópia [S]); Edital 14.7 [X]. Apontamentos retirados: 1.
Autoteste: escreva agente, ação, meio, efeito e detalhamento em cinco linhas.

**5 CONCLUSÃO**
Limites: PDF da Cartilha não ingerido; descritores conferidos só por resumo [S].
Estimativa pedagógica, não nota oficial do Inep. Validação por professor humano recomendada.

```
REGISTRO: series.py add-redacao --data 2026-12-06 --tema "Tema fictício" --ano 2025 --c 160,120,120,160,140 --faixas 120-200,80-160,80-160,120-200,100-180 --c1b 200
```

## 6. Estratégias de aprendizagem: onde entram

- **Recuperação ativa:** o autoteste do bloco 4, sempre uma pergunta sem consulta.
- **Repetição espaçada:** revisões em 1, 3, 7, 14 e 30 dias após o último erro (`series.py` calcula).
- **Autoexplicação:** "explique por que o distrator atraiu você".
- **Interrogação elaborativa:** "por que esse conectivo é inadequado aqui?"
- **Prática intercalada:** o plano do mentor alterna competências e áreas, sem blocos longos de uma só.
- **Mapeamento conceitual:** pedido de `/mapa <tema>` gera diagrama (Mermaid ou SVG) do recorte e dos argumentos.

## 7. Antes de enviar

- [ ] Cinco blocos, nesta ordem.
- [ ] `check_style.py` aprovado (ou exceção expressa registrada).
- [ ] Nota como faixa; aviso INV-01 presente.
- [ ] Toda evidência com trecho, regra e rótulo [P], [S] ou [PRJ].
- [ ] Lacunas como `[X]`; nenhuma fonte inventada.
- [ ] Linha REGISTRO presente quando houve nota nova.

## 8. Precedência em conflito

1. Invariantes INV-01 a INV-12.
2. Pedido expresso do usuário (formato, extensão).
3. Limites de 12 e 60 palavras.
4. Estrutura didática. Ela se adapta aos limites, e não o contrário.
