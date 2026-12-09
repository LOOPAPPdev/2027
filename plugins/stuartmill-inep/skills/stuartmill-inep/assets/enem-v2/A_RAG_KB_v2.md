<!-- Modelo copiado para o workspace do aluno por scripts/scaffold.sh. A fonte da verdade sobre o comportamento do agente é a SKILL.md da skill stuartmill-inep e a pasta references/; em conflito, vale a SKILL.md. -->

# A. RAG / Knowledge Base — V2 (06/12/2026)

Os PDFs ficam aqui, indexados e consultáveis. As camadas B, C e D guardam apenas regras operacionais e apontam para os IDs desta base. Nada deste arquivo é regra de comportamento do agente: ele descreve o acervo e como recuperá-lo.

## 1. Hierarquia de autoridade

Em conflito entre fontes, vence o nível mais alto, e o agente reporta o conflito, para o aluno saber que a regra tem duas versões.

| Nível | Fonte | Natureza |
|---|---|---|
| N1 | Edital Inep nº 64, de 21/05/2026, com todas as retificações | Regras oficiais do exame, inclusive situações de nota zero (item 14.7) |
| N2 | Cartilha da Redação 2026; Matrizes de Referência do Enem (jul/2026) | Material pedagógico oficial; matriz dos eixos, competências e habilidades |
| N3 | Manuais de correção da redação (C1 a C5 e nota zero) | Detalhamento para corretores (edições 2019/2020); subordinado a N1 e N2 |
| N4 | Provas e gabaritos oficiais; redações comentadas na Cartilha | Amostras e âncoras, não norma |
| N5 | Guia de Elaboração e Revisão de Itens (Inep, 2010) | Metodologia geral de itens do Inep. Não afirmar que é regra exclusiva do Enem |
| N6 | Microdados e parâmetros de itens | Dado empírico |
| N7 | Fontes secundárias [S] | Apoio; levam o rótulo [S] |
| N8 | Hipóteses do modelo | Levam o rótulo de hipótese |

A própria Cartilha 2026 diz que é material complementar e que as regras oficiais estão no Edital. Por isso o Edital é N1.

## 2. Coleções

| Coleção | Conteúdo |
|---|---|
| `INEP_NORMATIVE` | Edital 64/2026, Matrizes de Referência, Guia "Entenda sua nota" |
| `INEP_ITEM_DEVELOPMENT` | Guia de Elaboração e Revisão de Itens; etapas de elaboração das questões |
| `INEP_ESSAY_EVALUATION` | Cartilha 2026 e anteriores; manuais C1 a C5; manual de nota zero |
| `ENEM_ESSAY_ANCHORS` | Redações comentadas da Cartilha 2026 (textos do Enem 2025). Só paráfrase na saída |
| `ENEM_EXAM_EXAMPLES` | Cadernos de prova 2024, 2025 e 2026 (2023 como histórica) |
| `ENEM_ANSWER_KEYS` | Gabaritos oficiais, por ano, dia e cor de caderno |
| `ENEM_ITEM_MAP` | Tabela derivada de ITENS_PROVA dos microdados: item, habilidade oficial, gabarito, caderno |
| `ENEM_PSYCHOMETRIC_REFERENCES` | Parâmetros a, b, c dos itens e documentação de TRI |

`ENEM_ESSAY_ANCHORS` e `ENEM_ITEM_MAP` são novas. A segunda resolve o requisito de mapear cada questão a uma habilidade com base oficial, e não pelo assunto aparente.

## 3. Registro de documentos

Verificação: **V** = localizado em fonte do Inep nesta sessão; **X** = não verificado.

| document_id | Documento | Versão ou data | URL | Verif. |
|---|---|---|---|---|
| INEP-EDITAL-2026-064 | Edital Inep nº 64/2026 | 21/05/2026 (DOU 22/05/2026) | `https://www.in.gov.br/web/dou/-/edital-n-64-de-21-de-maio-de-2026-707325396` | V parcial (itens 3.1, 3.2, 14.4 a 14.8 lidos em trechos; lista completa do 14.7 não lida) |
| INEP-EDITAL-2026-064-RET | Retificações do Edital 64/2026 | 05/06/2026 (DOU); 07/10/2026 e 10/11/2026 apontadas só em listagem secundária [S] | `https://www.in.gov.br/web/dou/-/edital-710456707` (a de 05/06/2026); demais `[X]` | V (05/06); X (demais) |
| INEP-MATRIZ-LEGACY | Matriz de referência no endereço citado pelo Edital (item 3.1) | `[X]` | `https://download.inep.gov.br/download/enem/matriz_referencia.pdf` | X (comparar com INEP-MATRIZ-2026-V1) |
| INEP-CARTILHA-RED-2026 | A Redação do Enem 2026, Cartilha do Participante | 18/09/2026 | `https://download.inep.gov.br/publicacoes/institucionais/avaliacoes_e_exames_da_educacao_basica/cartilha_enem_2026.pdf` | V |
| INEP-CARTILHA-RED-2026-VAR | Variantes: dislexia (`_dislexia`), surdez (`_da`), TEA (`_tea`) | 2026 | mesmo diretório, sufixos entre parênteses | V |
| INEP-CARTILHA-RED-2022-2025 | Cartilhas anteriores | 2022 a 2025 | `https://www.gov.br/inep/pt-br/areas-de-atuacao/avaliacao-e-exames-educacionais/enem/outros-documentos` | V |
| INEP-MATRIZ-2026-V1 | Matrizes de Referência do Enem (inclui Redação) | 17/07/2026 | `https://download.inep.gov.br/enem/outros_documentos/enem_matriz_de_referencia_v1.pdf` | V |
| INEP-MAN-RED-C1..C5 | Manuais de correção, Competências 1 a 5 | edição 2019/2020 | página "Outros Documentos" (acima) | V (listagem) |
| INEP-MAN-RED-ZERO | Manual: situações que levam à nota zero | 2020 | `https://download.inep.gov.br/educacao_basica/enem/downloads/2020/Situacoes_nota_zero.pdf` | V |
| INEP-GUIA-NOTA | Guia do Participante: Entenda a sua nota no Enem | `[X]` (só cópia de 2012 em site de terceiros [S]) | página "Outros Documentos" | X |
| INEP-GUIA-ITENS-V1 | Guia de Elaboração e Revisão de Itens, vol. 1 | abril/2010 | `[X]` canônica do Inep (há cópia em site municipal; não usar como fonte primária) | X |
| INEP-ETAPAS-ELAB | Etapas de elaboração das questões do Enem | `[X]` | `[X]` | X |
| ENEM-2026-D1, D2 | Cadernos e gabaritos 2026, dias 1 e 2 | publicados em 18/11/2026 | `https://www.gov.br/inep/pt-br/areas-de-atuacao/avaliacao-e-exames-educacionais/enem/provas-e-gabaritos/2026` | V |
| ENEM-2025-D1, D2 | Cadernos e gabaritos 2025 | nov/2025 | `https://www.gov.br/inep/pt-br/areas-de-atuacao/avaliacao-e-exames-educacionais/enem/provas-e-gabaritos/2025`; padrão de arquivo `https://download.inep.gov.br/enem/provas_e_gabaritos/2025_GB_impresso_D1_CD3.pdf`; repositório `riep.inep.gov.br` | V |
| ENEM-2024-D1, D2 | Cadernos e gabaritos 2024 | 2024 | padrão `https://download.inep.gov.br/enem/provas_e_gabaritos/2024_GB_impresso_D1_CD1.pdf` | V |
| ENEM-2023-D1, D2 | Cadernos e gabaritos 2023 (histórica) | 2023 | `[X]` | X |
| INEP-MICRODADOS-ENEM | Microdados do Enem (ITENS_PROVA, dicionário) | por edição; página atualizada em 01/09/2026 lista 2025 e 2024, não 2026 | `https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem` | V (página); ITENS_PROVA_2025 confirmado só por fonte [S]; 2024 X; 2026 indisponível |

Notas:
- Cadernos de 2026: 1º dia (cadernos 1 a 4 e adaptados), 2º dia (cadernos 5 a 8 e adaptados). Cores variam entre edições; registrar a cor de cada caderno no metadado.
- Cada dia tem 90 questões objetivas. No 1º dia, as questões 1 a 5 têm versão em inglês e em espanhol.
- Os manuais C1 a C5 foram elaborados para correção de 2019. Em conflito com a Cartilha 2026 ou com o Edital, vale o nível mais alto.

## 4. Esquema de metadados

Um documento entra no índice só com todos os campos abaixo. Sem eles, a recuperação não consegue filtrar por ano, status ou coleção, então o documento fica de fora.

```yaml
document_id: INEP-CARTILHA-RED-2026      # único, estável
collection: INEP_ESSAY_EVALUATION
source_type: normative                   # normative | manual | examination_example | answer_key | psychometric | anchor
authority_level: N2                      # N1..N8 (seção 1)
institution: INEP
document_title: "..."
year: 2026
document_version: "18/09/2026"
supersedes: INEP-CARTILHA-RED-2025       # ou null
source_url: "https://..."
retrieved_at: "2026-12-06"
sha256: "..."                            # hash do PDF baixado
language: pt-BR
copyright_handling: paraphrase_only      # paraphrase_only | internal_reference
status: current                          # current | superseded | pending_verification
```

Campos extras por tipo:

- **Prova**: `exam_day` (1 ou 2), `booklet_color`, `booklet_number`, `application_type` (regular, PPL, reaplicação), `area`, `question_number`, `co_prova` (se vier dos microdados).
- **Gabarito**: `answer_key` e chave composta `(year, exam_day, booklet_number, question_number)`.
- **Matriz**: `area`, `competency`, `skill` (H1 a H30), `knowledge_object`.
- **Manual ou Cartilha**: `essay_competency` (C1 a C5 ou ZERO), `level` (0 a 200) quando o trecho descreve um nível.
- **ITENS_PROVA**: `co_item`, `co_habilidade`, `tx_gabarito`, `nu_param_a`, `nu_param_b`, `nu_param_c`, `in_item_aban`.

## 5. Ingestão

1. Baixar o PDF e calcular o hash. Registrar `retrieved_at`. Se o download falhar, registrar a falha e marcar `pending_verification`.
2. Extrair o texto. Em páginas escaneadas ou com tabelas, conferir a extração contra a imagem da página.
3. Dividir em partes (chunks) pela estrutura do documento:
   - Cartilha e manuais: uma parte por seção, e uma parte por quadro de níveis (um nível = um bloco, para o agente recuperar o descritor exato).
   - Matriz: uma parte por habilidade, com o código, a competência de área e o eixo.
   - Provas: uma parte por questão, com o texto-base, o enunciado e as alternativas juntos.
   - Gabaritos: uma linha por questão, ligada à prova pela chave composta.
4. Anexar o contexto do documento no início de cada parte (título, ano, seção). Isso melhora a recuperação em partes curtas.
5. Conferir contagens: 90 questões por dia; 5 questões de língua estrangeira com duas versões; gabarito do caderno X só vale para o caderno X.
6. Gerar `ENEM_ITEM_MAP` a partir de ITENS_PROVA, quando a edição estiver disponível. Para edições sem ITENS_PROVA, o mapeamento item a habilidade fica `unmapped`; o agente não infere a habilidade pelo assunto, porque o assunto aparente costuma apontar a habilidade errada.

## 6. Recuperação

| Operação | Recuperação obrigatória antes de responder |
|---|---|
| Gerar questão | Habilidade na Matriz (N2); critérios do Guia de Itens (N5); 2 ou mais itens oficiais comparáveis da mesma área (N4); mapa de itens, se houver |
| Validar gabarito | Gabarito do caderno correto (N4) |
| Corrigir redação | Quadro de níveis da competência (N2/N3); seção de nota zero (N1/N2); âncora do ano, se existir (N4) |
| Atribuir nota zero | Item 14.7 do Edital (N1). Sem ele no KB, reportar `[X]` e usar a Cartilha com ressalva |
| Interpretar resultado | Guia "Entenda a sua nota" |

Regras:
- Filtrar por `collection`, `year`, `area` e `status: current` antes da busca semântica. Excluir `superseded`, exceto em pedido de comparação histórica.
- Se a recuperação não devolver a fonte exigida, o agente declara a ausência e não preenche a lacuna de memória.
- A saída cita o `document_id` e a seção de cada regra usada, para o aluno conferir a fonte.

## 7. Integração com os recursos da Anthropic

| Uso | Como |
|---|---|
| Claude.ai Project | O Project ativa RAG sozinho quando o conhecimento se aproxima do limite de contexto (planos pagos). Não há controle do usuário sobre a recuperação; por isso a camada A completa (filtros, chave composta) exige API ou Agent SDK |
| API ou Agent SDK | Ferramenta `kb_search` devolve blocos `search_result` com `source = kb://<document_id>#<chunk_id>`, `title` e `content`, com citações ativadas. Use a mesma configuração de citação em todos os resultados de uma requisição, como pede a documentação da Anthropic |
| Citações e JSON | Um prompt que pede só JSON tende a devolver poucas citações. Para o relatório de redação, usar texto com citações; para dados estruturados com citação por campo, seguir o padrão "structured data with citations" da documentação da Anthropic |
| Documentos longos no prompt | Colocar os documentos no início, em `<documents><document index="n"><source>…</source><document_content>…</document_content></document>`, e a pergunta depois. Pedir que o modelo extraia os trechos relevantes antes de avaliar |

## 8. Atualização e vigência

| Gatilho | Ação |
|---|---|
| Nova Cartilha (setembro de cada ano) | Reingerir; marcar a anterior `superseded`; reexecutar a comparação de níveis |
| Novo Edital ou retificação | Reingerir; reconferir a lista de nota zero. O Edital 64/2026 teve mais de uma retificação; ingerir todas |
| Provas e gabaritos (novembro) | Ingerir; checar anulações e retificações de gabarito |
| Novas matrizes alinhadas à BNCC | Proposta em discussão. Fonte [S] (reunião técnica de 16/09/2026): a matriz atual permanece em 2026 e 2027 e a nova prevê início em 2028, com 20 habilidades por área em vez de 30. A apresentação de 14/10/2026 não foi localizada. Até a publicação normativa, a Matriz v1 (jul/2026) é a vigente. Ao ingerir a nova, criar `INEP-MATRIZ-<ano>-V2` e não sobrescrever a v1 |
| Mudança de função do Enem (integração ao Saeb, Decreto nº 12.915/2026) | Revisar o Guia "Entenda a sua nota" |

## 9. Testes de aceitação

| ID | GIVEN | WHEN | THEN |
|---|---|---|---|
| KB-01 | Pedido de uma questão de Ciências Humanas | A recuperação roda | Devolve 1 habilidade da Matriz, 1 critério do Guia e 2 ou mais itens oficiais de Humanas |
| KB-02 | Pedido de correção da C5 | A recuperação roda | Devolve o quadro de níveis da C5 e a regra de direitos humanos |
| KB-03 | Edital ausente do KB | Há redação com suspeita de nota zero | O agente reporta `[X]` e não afirma a lista de memória |
| KB-04 | Documento sem `sha256` | A ingestão roda | O documento é rejeitado |
| KB-05 | Gabarito do caderno azul | Aplicado a questão do caderno amarelo | A validação falha por chave composta divergente |
| KB-06 | Duas versões de Cartilha | Busca sem filtro de ano | Só a `current` é devolvida |

## 10. Lacunas declaradas

Status detalhado de cada item, com a evidência e a decisão tomada: `references/lacunas.md` da skill `stuartmill-inep` (06/12/2026). Ingestão: `scripts/kb_ingest.py` e `references/kb_sources.tsv` da skill.

- Edital 64/2026: ler a lista completa do item 14.7 e as retificações de 07/10 e 10/11/2026 (só em listagem secundária).
- Conteúdo integral da Cartilha 2026, dos manuais C1 a C5 e da Matriz: ingerir e conferir.
- URL canônica do Guia de Itens; Guia "Entenda a sua nota"; etapas de elaboração.
- ITENS_PROVA de 2024 a 2026 e seus parâmetros: confirmar a disponibilidade em cada edição. Parâmetros de algumas edições passaram por validação e ficaram indisponíveis por um período; conferir por ano.
- Caderno 2023: URLs.
