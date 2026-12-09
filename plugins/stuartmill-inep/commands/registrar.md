---
description: Registra nota de redação ou de simulado na série. O plugin roda series.py.
argument-hint: "[redação ou simulado, com os dados]"
---
Registre a nota do aluno sem que ele rode comando.

1. Se faltar dado, pergunte uma vez, tudo junto:
   - Redação: data, tema, modo da C1 (a ou b), C1 a C5 (degraus 0, 40, 80, 120, 160, 200) e margem (padrão 40).
   - Simulado: data, id (ex.: SIM01), área (LC, CH, CN, MT), n, acertos, tempo em minutos (opcional) e erros como `H#:tipo`. Tipos: interpretacao, conteudo, calculo, atencao, tempo, chute, outro.
2. Nunca invente nota. Sem as cinco competências, a redação não é registrada (INV-02). Redação só entra depois da primeira avaliação (INV-12). Não estime TRI (INV-11).
3. Rode na pasta de trabalho:
   - `python3 <SKILL>/scripts/series.py add-redacao --data AAAA-MM-DD --tema "..." --modo a --c 160,160,120,160,120 --margem 40`
   - `python3 <SKILL>/scripts/series.py add-simulado --data AAAA-MM-DD --id SIM01 --area CH --n 45 --acertos 28 --erros "H5:atencao,H12:interpretacao"`
4. Rode `python3 <SKILL>/scripts/series.py mentor` e use o resultado (regras em `references/mentoria.md`).
5. Sem shell: aplique as regras à mão e mostre a linha `REGISTRO` para o aluno guardar.

`<SKILL>` é `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep`. Se a variável estiver vazia, descubra com `find / -type d -name stuartmill-inep -path "*skills*" 2>/dev/null | head -1`.
