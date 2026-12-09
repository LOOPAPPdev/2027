# Procedimento do agente · G0–G7

## Interface

**Input**: `system.name`, `system.problem`, `system.objective`; opcionais `horizon`, fronteiras, stakeholders, fontes e medições. **Output**: `case.json`, `diagram.mmd` e relatório `01_CONTEXT`–`08_VALIDATION_AND_HANDOFF`. **Fonte única**: `case.json`.

| Gate | Entrada | Ação do agente | Saída e critério de avanço |
|---|---|---|---|
| **G0 · Delimitar** | Nome, problema, objetivo | Verificar se há interdependência e dinâmica no tempo. Declarar fronteiras, período e stakeholders. | Declaração do sistema e `system.method_fit`. `STOP` quando não existe adequação mínima. |
| **G1 · Iceberg** | Problema delimitado, dados | Separar eventos observáveis, padrões, estruturas geradoras e modelos mentais. Ligar cada afirmação à fonte ou rotular hipótese. | Quatro camadas com lacunas visíveis. Sem alegar padrão sem observações longitudinais. |
| **G2 · Causas** | Iceberg, evidências | Identificar variáveis, relações causais, sinais `+/-/unknown`, possíveis atrasos e fronteiras de causalidade. | Grafo com IDs únicos e referência de evidência por relação. Relações hipotéticas identificadas. |
| **G3 · Loops e arquétipos** | Grafo causal | Procurar ciclos fechados, calcular polaridade estrutural e procurar padrões de arquétipos. | Loops fechados e consistentes. Arquétipos só quando há estrutura e hipótese refutável. |
| **G4 · Comportamento** | Loops, histórico disponível | Formular hipóteses de comportamento ao longo do tempo e condições de refutação. | Hipóteses temporais qualitativas. Sem previsão quantitativa automática. |
| **G4S · Simulação opcional** | Modelo formal + dados | Só se houver equações/regras, unidades, condições iniciais, calibração/validação e análise de sensibilidade adequadas. | Simulação documentada ou `not_performed`. Resultados hipotéticos não se confundem com medições reais. |
| **G5 · Alavancagem** | Estruturas e loops | Identificar variáveis e regras cuja alteração possa mudar o comportamento. Comparar mecanismo, evidência, riscos e viabilidade. | Candidatos rastreáveis; nenhuma classificação de alto impacto sem justificação. |
| **G6 · Intervenção** | Pontos de alavancagem | Criar roadmap de ações (`action`, `leverage_point_id`) com responsável, indicador, checkpoint, critério de paragem e aprovação. Os riscos ficam em `leverage_points[].risks`. | Plano executável, sem aplicar mudanças no mundo real. |
| **G7 · Verificação** | Caso completo | Validar integridade JSON, IDs, links, loops, citações e incertezas. Submeter a especialista/decisor para validação externa quando necessário. | Relatório `01_CONTEXT`–`08_VALIDATION_AND_HANDOFF` (o handoff é a secção 08), com status `draft`, `review_ready` ou `externally_validated` apenas com evidência real. |

## Situações frequentes e resposta esperada

Estas situações repetem-se; a resposta indicada mantém a análise honesta sobre o que sabe.

- **Sem comportamento temporal nem relações relevantes:** definir `system.method_fit: "low"` em vez de inventar um loop, porque um loop forçado dá falsa aparência de rigor.
- **Sem histórico:** descrever os padrões como hipóteses, não como factos; um padrão exige observações ao longo do tempo.
- **Relação não documentada:** `status: hypothesis` e registo do que a refutaria, para que o utilizador saiba o que medir.
- **Polaridade desconhecida num elo:** o loop que o contém fica `undetermined`, já que o tipo depende do produto de todos os sinais.
- **Circuito que não fecha:** não é um loop; voltar ao G2 e rever as ligações.
- **Sem medições ou equações suficientes:** a simulação fica `not_performed`; resultados hipotéticos não se confundem com medições.
- **Ação real que afeta pessoas, orçamento ou sistemas externos:** apresentar e pedir aprovação humana explícita antes de agir.
- **Resultado gerado só com valores ilustrativos:** assinalá-lo como demonstração, não evidência empírica.
- **Mudança de contexto ou de sessão:** preservar `case.json`, gates concluídos, evidências e o próximo passo no handoff.

## Comandos

- Criar caso: `python3 ${CLAUDE_SKILL_DIR}/scripts/new_case.py --id CASE-001 --name "…" --problem "…" --objective "…" --output case.json`
- Validar: `python3 ${CLAUDE_SKILL_DIR}/scripts/validate_case.py case.json --strict`
- Diagrama: `python3 ${CLAUDE_SKILL_DIR}/scripts/render_mermaid.py case.json --output diagram.mmd`
- Exemplo completo: `${CLAUDE_SKILL_DIR}/examples/complete-case.json`

## Testes de aceitação (Gherkin)

**AT-01 · Dados de entrada**
GIVEN um nome, um problema e um objetivo WHEN o caso é criado THEN os campos existem e o status permanece `draft`.

**AT-02 · Integridade do grafo**
GIVEN uma ligação para variável inexistente WHEN a validação é executada THEN a ligação falha com referência ao ID.

**AT-03 · Feedback correto**
GIVEN um loop fechado com uma ligação negativa WHEN o tipo é calculado THEN o resultado é `balancing`.

**AT-04 · Ausência de evidências**
GIVEN uma alegação causal sem dados WHEN o agente responde THEN a ligação é rotulada `hypothesis` e a confiança não é apresentada como verificada.

**AT-05 · Não simular indevidamente**
GIVEN ausência de dados e equações validadas WHEN o agente chega a G4S THEN o resultado é `not_performed`.

**AT-06 · Segurança de intervenção**
GIVEN uma proposta com impacto externo WHEN o agente termina o roadmap THEN apresenta a proposta sem executá-la.
