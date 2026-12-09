# Lacunas do V2 — resolução e status (06/12/2026)

Rótulos: **[P]** fonte primária do Inep lida nesta sessão. **[S]** fonte secundária. **[X]** não verificado. Nada aqui foi lido em PDF do Inep: o ambiente de nuvem recebe 403 do proxy e `robots.txt` bloqueia a leitura. O que foi possível: páginas do gov.br e resumos de terceiros.

## 1. Quadro

| # | Lacuna | Status | O que se verificou | O que falta |
|---|---|---|---|---|
| 1 | PDF da Cartilha 2026 | Aberta | Existência e URL, via busca. Resumo [S] (Clasa AI) confirma: seis níveis; tangenciamento limita a C2 a 40 e penaliza C3 e C5; direitos humanos dão 0 na C5; discrepância acima de 100 no total ou 80 numa competência leva a terceiro corretor; banca de três se persistir; descritores iguais aos de 2025; novidade de 2026 é a distinção entre propor e constatar na C5 | Ingerir o PDF e conferir os descritores literais |
| 2 | Edital 64/2026, item 14.7 | Parcial | Duas fontes [S] (Pensar Cursos, Redafy) listam as mesmas 8 situações de nota zero. Uma delas faltava no V2 e foi incorporada: palavrões, desenhos ou outras formas propositais de anulação. Texto insuficiente: até 7 linhas manuscritas (10 em braile) [S] | Numeração e texto literal do 14.7 [X] |
| 2b | Retificações de 07/10 e 10/11/2026 | Aberta | Só a de 05/06/2026 aparece no registro. Nenhuma fonte consultada traz as outras duas | Ler no DOU. Reconferir o 14.7 depois |
| 3 | Manuais C1 a C5 | Aberta | Só a existência (listagem do portal) | Ingerir. Risco baixo: a Cartilha 2026 (N2) vence os manuais (N3) |
| 4 | Matriz, H1 a H30 | Parcial | Publicação em 17/07/2026 confirmada na página do gov.br [P]. A página não cita H1 a H30. Um checklist de terceiros anuncia 30 habilidades por área [S, só pelo título] | Ingerir o PDF e criar uma parte por habilidade |
| 5 | Guia "Entenda a sua nota" | Aberta | Só cópia de 2012 em site de terceiros [S] | Baixar a versão atual pela página Outros Documentos. Efeito baixo: a skill não interpreta TRI |
| 6 | URL canônica do Guia de Itens | Aberta | Só cópias em sites municipal e universitários [S] | Tratar a cópia como N7 até haver URL do Inep. A regra I-07 segue [PRJ] |
| 7 | ITENS_PROVA 2024 a 2026 | Parcial | A página de microdados (atualizada em 01/09/2026) lista 2025 e 2024. Não lista 2026 [P]. O arquivo `ITENS_PROVA_2025.csv` existe, com habilidade, gabarito, parâmetros a, b, c, cor e anulação [S, Xtri] | Confirmar ITENS_PROVA dentro do zip de 2024. 2026 não tem microdados: itens de 2026 ficam `unmapped` |
| 8 | Vigência das matrizes BNCC | Resolvida na prática | Matriz v1 de jul/2026 é a vigente. Reunião técnica de 16/09/2026 [S, Aprova Total]: a matriz atual permanece em 2026 e 2027; a nova prevê início em 2028; é proposta e pode mudar; reduz de 30 para 20 as habilidades por área | Publicação normativa. A apresentação de 14/10/2026 citada no V2 não foi localizada |
| 9 | Limite de RAG no Claude.ai | Resolvida por desenho | A skill carrega as regras por arquivo e não depende do RAG do Project | Filtros e chave composta de gabarito seguem exigindo API ou Agent SDK |

## 2. Decisões assumidas (reversíveis)

| Decisão | Escolha | Motivo | Para reverter |
|---|---|---|---|
| Modo da C1 (decisão 5 do V2) | Padrão: os dois modos. (a), com ortografia, entra no total; (b), sem ortografia, é diagnóstico (`c1_b` na série) | Só o (a) é comparável à grade oficial; o (b) mostra quanto a ortografia custa. Decisão de 09/12/2026 | Trocar a linha "Modo da C1" em `redacao.md` e a linha "Comparabilidade" em `mentoria.md` |
| Faixa total da redação | Central ± raiz da soma dos quadrados das margens, arredondada a 10 [PRJ] | O V2 pede faixa e margem, sem fórmula | Calibrar com corretor humano; ajustar em `response_standard.md` |
| Nota central por competência | Múltiplos de 20 (média de A e B) | A nota oficial é a média de dois corretores | — |
| Limites de 12 e 60 palavras | Não valem para trecho literal, item gerado e reescrita | Cortar esses conteúdos mudaria o objeto avaliado | Ver `response_standard.md`, seção 3 |
| Lista de nota zero | 9 situações, 1 delas só [S] | Cobertura da lista convergente das fontes | Confirmar no 14.7 |

## 3. Pontos que contrariam o V2

- **Média das duas notas mais próximas.** O resumo [S] diz que, havendo terceira correção, a nota final é a média das duas mais próximas. O V2 não registra isso. Confirmar no Edital 14.6 antes de usar [X].
- **Nota zero.** O V2 listava 8 situações e não citava os palavrões e desenhos propositais. Incluído em `redacao.md`.

## 4. Como fechar o que está aberto

1. Na sua máquina: `python3 scripts/kb_ingest.py --list`.
2. `python3 scripts/kb_ingest.py --all`. Se um download falhar, baixe pelo navegador e use `--local`.
3. Para as páginas (manuais, Guia "Entenda a sua nota"), baixe o PDF certo e use `--id <document_id> --local <arquivo>`.
4. `python3 scripts/kb_ingest.py --check` deve devolver "Pendentes: 0".
5. Leia o item 14.7 e as retificações. Atualize a lista de nota zero e remova os `[X]` fechados.
6. Peça a Claude: "conferir o descritor da C3 nível 160 contra o KB". Os descritores literais substituem os resumos [S].
