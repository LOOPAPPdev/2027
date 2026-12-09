# systemic-analysis

Plugin com a skill `systemic-analysis` (LOOP Dynamics): analisa um sistema delimitado com pensamento sistémico e produz iceberg, diagrama causal (CLD), feedback loops, arquétipos, hipóteses de comportamento, pontos de alavancagem e roadmap. Tudo fica num `case.json` validado, em que cada afirmação aponta para evidência ou fica etiquetada como hipótese.

## Instalação

```
/plugin marketplace add LOOPAPPdev/2027
/plugin install systemic-analysis@loop-2027
```

No Claude Code 2.1.275 ou mais recente, um só passo também funciona: `/plugin install systemic-analysis --marketplace LOOPAPPdev/2027`.

A skill ativa-se sozinha quando se pede, por exemplo, para "analisar um sistema", "mapear feedback loops" ou "encontrar pontos de alavancagem".

## Conteúdo

- `skills/systemic-analysis/SKILL.md`: procedimento G0–G7 e contrato de dados.
- `skills/systemic-analysis/references/`: intenção do agente, detalhe dos gates e origem dos conceitos.
- `skills/systemic-analysis/schemas/case.schema.json`: contrato do `case.json`.
- `skills/systemic-analysis/scripts/`: `new_case.py` (cria um rascunho), `validate_case.py` (schema + regras semânticas), `render_mermaid.py` (diagrama).
- `skills/systemic-analysis/examples/complete-case.json`: caso completo e ilustrativo que passa `--strict`.

Os scripts usam só a biblioteca padrão. Se `jsonschema` estiver instalado, o validador usa-o para o schema; sem ele, avisa e aplica um subconjunto interno.

## Testes

A partir da raiz do repositório:

```
python3 -m unittest discover -s plugins/systemic-analysis/tests -v
```

## Limites

`--strict` verifica completude estrutural, não verdade empírica. O diagrama é qualitativo, não um modelo de simulação calibrado. A ordem G0–G7 e os campos JSON são extensões do pacote LOOP, não metodologia oficial do Insper.

Licença: MIT.
