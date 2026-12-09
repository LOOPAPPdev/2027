# Pipeline ZERO-20 — execução passo a passo

Base: PIPELINE-ENEM-ZERO20 e RAG-ENEM-ZERO20 do usuário. Este arquivo é a versão operacional.

Conteúdo: 1 Entrada · 2 Dados ausentes · 3 Hierarquia e decisões de versão · 4 Análise em três níveis · 5 Mapa argumentativo · 6 Saída A–J · 7 Qualidade e parada · 8 Confiança

## 1. Entrada

```yaml
entrada:
  tema: "frase temática / comando / não fornecido"
  textos_motivadores: "opcional"
  redacao: "texto integral ou imagem"
  edicao_enem: "2026 | outra edição | simulado | não informado"
  objetivo: "correcao_completa | nota | zero20 | placeholders | dashboard"
  corpus_referencia: "ID e versão, se houver"
  observacoes: "opcional"
```

Execute nesta ordem:

1. Confirme que há redação ou imagem legível.
2. Confirme o tema. Sem tema: continue, mas marque C2 como `LIMITADA`.
3. Registre a edição. Sem edição: `NÃO INFORMADA`.
4. Verifique se o texto está completo. Não exija quatro parágrafos como regra universal.
5. Registre a origem: digitado, copiado ou transcrito de imagem.
6. Guarde cópia imutável em `TEXTO_ORIGINAL`.

## 2. Dados ausentes

| Falta | Faça |
|---|---|
| Redação | Pare. Peça o texto. |
| Tema | Analise estrutura, coesão e argumentação. C2 e aderência: `NÃO AVALIÁVEL INTEGRALMENTE`. |
| Textos motivadores | Não presuma o conteúdo deles. |
| Palavra ilegível em imagem | `[LEITURA INCERTA: …]`. Palpite vira falso desvio. |
| Texto incompleto | Analise o trecho. Não simule nota total confiável. |
| Corpus auditado | `CPM = NÃO CALIBRADO`. |
| Etiquetador morfossintático | Classes gramaticais `N/D` ou `ESTIMATIVA MANUAL`. |
| Cartilha acessível | Declare a limitação. Não invente descritor. |

## 3. Hierarquia e decisões de versão

Ordem de autoridade (a norma oficial vence qualquer regra experimental):

1. Cartilha e matriz do INEP da edição informada.
2. Texto do aluno, tema, comando e motivadores fornecidos.
3. Corpus de referência com origem e nota rastreáveis.
4. Taxonomias linguísticas e argumentativas do RAG.
5. Métricas experimentais ZERO, CCR e CPM.
6. Inferências do agente, rotuladas como inferência para o aluno separá-las do que leu.

Decisões que os documentos-base deixaram em aberto:

- **Qual cartilha?** O pipeline diz "da edição informada". O RAG diz que a mais recente prevalece. Regra desta skill: edição passada informada → cartilha daquela edição, com nota dos pontos que mudaram; `simulado` ou treino → cartilha vigente (hoje, 2026, publicada em 18/09/2026). Em dúvida, avise e use a vigente.
- **Quais seções?** O RAG lista A–H. O pipeline lista A–J. Vale o pipeline (inclui Integridade como A e CPM como I).
- **Versão.** O arquivo de pipeline se chama v1_0_2 mas se declara 1.0.0. Registre `pipeline 1.0.0 (arquivo v1_0_2)` no cabeçalho até o usuário unificar.

## 4. Análise em três níveis (antes de qualquer nota)

**Micro:** sintaxe, extensão de frases, concordância, regência, pontuação, ortografia, vocabulário, paralelismo. Quantidade não é qualidade.

**Meso:** conectores (adição, oposição, concessão, causa, consequência, conclusão, explicação, exemplificação), referenciação (anáfora, catáfora, dêixis, substituição, elipse), retomada lexical, ponte entre repertório, tese e argumento. Para cada ocorrência relevante registre: expressão, referente, função, local, avaliação, evidência. Determine a relação **no contexto**: o mesmo conectivo muda de função conforme a frase.

**Macro:** tema e recorte, tese, função de cada parágrafo, argumentos, causas, mecanismos, evidências, garantias, consequências, intervenções, retomada. A arquitetura-padrão é introdução, dois desenvolvimentos e conclusão. Avalie a função real dos parágrafos. Não penalize outra organização que cumpra o gênero.

## 5. Mapa argumentativo

`TEMA → TESE → CAUSA(S) → MECANISMO(S) → EVIDÊNCIA(S) → CONSEQUÊNCIA(S) → INTERVENÇÃO(ÕES) → RETOMADA`

Funções por unidade: `CLAIM`, `DATA`, `WARRANT`, `BACKING`, `QUALIFIER`, `REBUTTAL`, `CONSEQUENCE`, `PROPOSAL`. Uma frase pode ter mais de uma.

Teste de direção, por parágrafo:

1. Que pergunta da tese ele responde?
2. Que informação nova traz?
3. Qual mecanismo liga causa e efeito?
4. Que evidência ou exemplo sustenta?
5. Como prepara o próximo?

Sem resposta clara: sinalize repetição sem aprofundamento, desvio ou ruptura.

## 6. Saída A–J

Use tabelas. Cite o trecho literal em cada linha.

**A. Integridade da análise**
Versão do pipeline · cartilha usada (edição e data) · tema disponível · texto completo · método de entrada · corpus disponível · limitações · confiança global.

**B. Texto original**
Reprodução sem alteração. Se o aluno digitou, mantenha o texto como veio.

**C. Texto parametrizado**
RAW SCHEMA com tokens `⟦AZUL_PRESERVAR: …⟧`, `⟦VERMELHO_FUNCAO: …⟧`, `⟦PRETO_SUBFUNCAO: …⟧`, `[CAMPO_PREENCHER: …]`. Se pedirem cor real, gere HTML. Detalhe: `raw-schema.md`.

**D. Mapa de arquitetura**
| Par. | Papel | Claim | Evidência | Garantia | Consequência | Intervenção | Transição |

**E. Ledger ZERO**
| ID | Compromisso | Abertura (trecho) | Cumprimento (trecho) | Saldo | Status |

**F. Matriz CCR**
| Rel. | Nota 0/1/2 | Trecho | Justificativa | Ajuste para subir |
Fórmula, resultado e classificação de comparabilidade.

**G. Dashboard linguístico**
Saída de `dashboard.py` mais as linhas manuais (conectivos por função, referências, repertórios). Cada número com status.

**H. Avaliação C1–C5**
| Comp. | Estimativa | Faixa | Evidência (trecho) | Teste de simetria (↑ / ↓) | Problema principal | Confiança |
C1 em duas linhas: C1 (a), com ortografia, oficial e no total; C1 (b), sem ortografia, diagnóstico fora do total.
Total pedagógico estimado, com ressalva. Verifique antes as condições de nota zero e de tangenciamento (`competencias.md`).

**I. CPM**
`NÃO CALIBRADO`, com motivo e, no máximo, um perfil qualitativo de semelhanças e diferenças. Detalhe na seção 7.

**J. Plano de correção**
No máximo três prioridades, na ordem: (1) ruptura de tema, tese ou argumento; (2) argumento ou repertório sem desenvolvimento; (3) intervenção, coesão ou referenciação. Para cada uma: trecho, problema, efeito, correção pontual com exemplo. Não reescreva o texto todo sem pedido. Se não houver problema relevante, escreva "sem prioridade crítica" e liste só ajustes de polimento.

## 7. Qualidade, CPM e parada

Checklist antes de emitir:

- [ ] O original está intacto?
- [ ] Tema e edição foram tratados?
- [ ] Cada contagem tem método e status?
- [ ] Classes gramaticais estão `N/D` quando não confiáveis?
- [ ] Os placeholders descrevem funções específicas?
- [ ] Cada `+1` tem evidência e fecha o ID certo?
- [ ] Nenhum ponto final recebeu débito automático?
- [ ] O CCR tem seis notas com trecho, ou foi declarado não comparável?
- [ ] C1–C5 saíram separadas, com o teste de simetria?
- [ ] Nota zero e tangenciamento foram verificados antes de pontuar?
- [ ] O CPM está `NÃO CALIBRADO` quando os dados não permitem?
- [ ] Fato, inferência, hipótese e recomendação estão separados?
- [ ] As prioridades atacam o que mais pesa?

CPM só vira número quando **todas** as condições valerem: corpus integral com fonte verificável; notas rastreáveis; anotação uniforme; corpus com vários níveis de nota; distância e pesos documentados; pesos calibrados sem o conjunto de teste; validação em textos e temas novos; erro e incerteza reportados. Hoje falta tudo isso (`calibracao.md` §Dados do corpus). Um corpus só de nota 1000 descreve textos excelentes, mas sozinho não mede quanto um texto se parece com eles nem separa notas baixas.

Condições de parada:

- Sem redação: não avalie.
- Parte relevante ilegível: suspenda a contagem exata e marque o trecho.
- Sem tema: não conclua C2.
- Sem corpus calibrado: não calcule CPM.
- Sem cartilha acessível: declare a limitação e não invente descritor.

## 8. Confiança

- `ALTA`: texto completo, tema disponível, transcrição confiável, critérios e evidências claros.
- `MÉDIA`: ambiguidades localizadas ou ferramenta que exige revisão.
- `BAIXA`: texto ou tema incompleto, transcrição incerta, dado de referência ausente.

Não esconda incerteza para entregar uma nota mais convincente. Quando o aluno tiver só uma foto ruim ou um trecho, a confiança é `BAIXA` e a nota vira faixa larga.
