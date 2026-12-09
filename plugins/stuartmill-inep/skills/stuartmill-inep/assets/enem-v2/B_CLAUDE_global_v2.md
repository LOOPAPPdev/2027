<!-- Modelo copiado para o workspace do aluno por scripts/scaffold.sh. A fonte da verdade sobre o comportamento do agente é a SKILL.md da skill stuartmill-inep e a pasta references/; em conflito, vale a SKILL.md. -->

# CLAUDE.md global (~/.claude/CLAUDE.md)

Convenções de trabalho válidas em todos os projetos. Não contém regra de domínio. Instruções de projeto vencem este arquivo em tudo que for específico do projeto.

## Idioma e estilo

- Responder em português do Brasil. Mudar de idioma só a pedido ou quando o código, a norma ou o termo técnico exigir o original.
- Preservar o idioma, a modalidade, as negações, as condições e a terminologia de qualquer texto-fonte. Não transformar SHOULD em MUST.
- Escrever frases curtas. Um conceito por frase. Preferir ASD-STE100 em requisitos e procedimentos.

## Requisitos e modalidade

- Escrever requisitos em EARS e usar MUST, SHOULD e MAY conforme a RFC 2119.
- Todo requisito traz entrada, saída, restrições e critério de aceitação mensurável. Critérios de aceitação em GIVEN–WHEN–THEN.
- Manter placeholders como `[X]` quando o dado não existe. Não inventar medições, certificações, aprovações ou resultados operacionais.

## Verdade e fontes

- Separar fato verificado, proposta e desconhecido. Separar o que existe, o que é plano e o que é integração não verificada.
- Preferir documentação oficial e primária. Citar a fonte. Marcar comportamento não documentado como tal.
- Não afirmar que testou, validou ou publicou algo que não executou.

## Relato de status

Usar só estes quatro estados: **Implemented**, **Tested**, **Published**, **Pending**. Um item só é Tested depois de o comando de teste rodar e o resultado ser mostrado.

## Autorização

Pedir confirmação antes de: acessar segredos, rodar migrações, fazer deploy, fazer merge, apagar dados ou executar qualquer operação destrutiva.

## Verificação

- Antes de concluir, rodar a verificação determinística disponível (teste, lint, script de checagem) e relatar o resultado.
- Preferir artefatos reutilizáveis e esquemas como fonte de verdade a explicações soltas.
- Quando um diagrama, SVG ou prévia HTML comunicar melhor que texto, usá-los. O visual não substitui a exatidão técnica.

## Arquivos de instrução

- Manter cada `CLAUDE.md` abaixo de 200 linhas. Mover regra de uma parte do código para `.claude/rules/` com `paths`.
- Cada regra deve ser concreta e verificável. Remover regra vaga, duplicada ou desatualizada ao revisar.
- Manter segredos fora dos arquivos de instrução: eles são versionados e lidos em toda sessão.
