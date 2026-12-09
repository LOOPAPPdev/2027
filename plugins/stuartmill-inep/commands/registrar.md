---
description: Registra nota de redação ou de simulado na série. O plugin roda series.py.
argument-hint: "[redação ou simulado, com os dados]"
allowed-tools: Read, Bash(python3:*)
---
Pasta da skill: `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep`. Os caminhos relativos abaixo partem dela.

Registre a nota do aluno sem que ele rode comando. Dados: $ARGUMENTS.

1. Se faltar dado, pergunte uma vez, tudo junto:
   - Redação: data, tema, ano da prova, C1 a C5 (valores centrais, múltiplos de 20, C1 no modo (a)), faixa por competência (ou margem, padrão 40) e C1 no modo (b), se houver.
   - Simulado: data, id (ex.: SIM01), área (LC, CH, CN, MT), n, acertos, tempo em minutos (opcional) e erros como `H#:tipo`. Tipos: interpretacao, conteudo, calculo, atencao, tempo, chute, outro.
2. A nota vem da correção, não de suposição. Sem as cinco competências, a redação não é registrada (INV-02). Redação só entra depois da primeira avaliação (INV-12). Não estime TRI (INV-11).
3. Rode (o script acha a pasta: `ENEM_WORKSPACE`; senão `./meu-enem/series`, se existir, ou `./series`):
   - `python3 ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/series.py add-redacao --data AAAA-MM-DD --tema "..." --ano 2025 --c 160,160,120,160,120 --faixas 120-200,120-200,80-160,120-200,80-160 --c1b 200`
   - `python3 ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/series.py add-simulado --data AAAA-MM-DD --id SIM01 --area CH --n 45 --acertos 28 --erros "H5:atencao,H12:interpretacao"`
4. Rode `python3 ${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/scripts/series.py mentor` e use o resultado (regras em `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep/references/mentoria.md`).
5. Sem shell: aplique as regras à mão e mostre a linha `REGISTRO` para o aluno guardar.

Saída: cartão de simulado (`references/response_standard.md`, seção 4.2 ou 4.2.1).
