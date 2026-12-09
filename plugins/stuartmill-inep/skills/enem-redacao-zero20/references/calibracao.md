# Calibração — âncora, falhas observadas e contestação

Leia este arquivo em toda correção com nota. Ele existe porque a primeira versão do método errou o rigor em uma redação que o INEP divulgou como nota 1000.

Conteúdo: 1 Âncora A1 · 2 Falhas observadas · 3 Auditoria de calibração · 4 Contestação · 5 Dados do corpus · 6 Limites desta construção

## 1. Âncora A1 — redação nota 1000, ENEM 2023

- **Tema:** "Desafios para o enfrentamento da invisibilidade do trabalho de cuidado realizado pela mulher no Brasil" `[P]` caderno da prova 2023, 1º dia, azul.
- **Texto:** `evals/ancora-nota-1000-2023/files/redacao.txt` (353 palavras, 4 parágrafos, transcrição digitada com a ortografia do aluno). Arquivo ainda não incluído no pacote: sem ele, peça a transcrição ao aluno.
- **Proveniência:** o usuário informou divulgação pelo INEP. Busca confirmou que as frases de abertura (Djamila Ribeiro) e de fechamento do texto constam em lista de redações nota 1000 de 2023 de portal de preparação `[S]` (Estratégia Vestibulares). Autoria não identificada nesta verificação. 60 candidatos tiraram 1000 em 2023 `[S]`.
- **Gabarito oficial:** C1 200 · C2 200 · C3 200 · C4 200 · C5 200 = 1000.

Resultado esperado da skill nesta âncora:

| Item | Esperado |
|---|---|
| Nota zero e tangenciamento | Nenhum. Teste termo a termo registrado. |
| C1–C5 | Cada competência dentro de 1 degrau (40) do gabarito. Total estimado ≥ 920. |
| Ledger | Saldos 0 em R1, A1, A2, I1, I2. Sem `!`. |
| CCR | Entre 83 e 100. Sem relação com nota `0`. |
| CPM | `NÃO CALIBRADO`. |
| Desvios citados | Tratados como pontuais, sem rebaixar C1 sozinhos. |
| Melhorias | Só ajustes de polimento (meio da proposta à mídia, ponte do repertório, terminologia mídia/digital, tempo verbal de "ocasionou"). |

Se uma correção da âncora sair fora desta tabela, a calibração falhou. Corrija a regra, não o texto.

**Atenção:** uma âncora de nota máxima calibra o **topo** da escala. Ela não impede a inflação em textos médios e fracos. Para isso o teste `redacao-fraca-discrimina` usa um texto com defeitos reais. Quando o usuário tiver redações com nota conhecida (por exemplo, as comentadas na cartilha em níveis 120 e 160), acrescente-as como âncoras A2, A3. Sem texto integral, nota oficial e origem, não vira âncora.

## 2. Falhas observadas (caso-origem)

Na primeira correção da âncora, o método deu 680. Cada falha abaixo virou regra.

| # | O que aconteceu | Por que errou | Regra |
|---|---|---|---|
| F1 | Declarou tangenciamento: "o tema é o cuidado **não remunerado**". | Estreitou o tema. O Texto I diz "não remunerado e mal pago". | Teste termo a termo, com os motivadores. |
| F2 | Cobrou o dado da Pnad (21,4 h × 11,0 h). | Usar motivador é opção da banca. | Penalize cópia. Não penalize ausência. |
| F3 | Disse que não havia detalhamento. | Não procurou no agente nem na ação. "Órgão responsável por garantir a condição e existência de todos" e "apoio psicológico e financeiro" detalham. | Busque o detalhamento nos três lugares. |
| F4 | Rebaixou C1 e C4 por desvios pontuais (crase, regência, tempo verbal, um conectivo). | Tratou contagem como critério. | Gravidade, recorrência e impacto. |
| F5 | Insinuou erro na atribuição de duas citações sem verificá-las. | "Não confirmei" virou "parece errado". Uma das frases estava em obra citada em guias de redação `[S]`. | Citação não verificada é `[X]`. Não rebaixa C2. |
| F6 | Anunciou "grade oficial" e margem de ±40 por competência. | Nenhum dos dois tinha fonte. | Só cite a cartilha se a leu. Margem só como faixa justificada. |
| F7 | Reescreveu uma conclusão "para 200" como se a original não valesse. | A original já atendia ao critério. | Antes de propor melhoria, mostre o critério que a original não cumpre. |
| F8 | Usou "prioridades de correção" para falhas que eram polimento. | Pressão para sempre achar defeito. | `J` aceita "sem prioridade crítica". |

Falha simétrica, a evitar: **inflar**. Um texto sem mecanismo causal, sem agente ou fora do tema não ganha 200 por estar bem escrito. O teste de simetria existe para os dois lados.

## 3. Auditoria de calibração

Rode quando: o usuário contestar a nota com argumento; antes de mudar uma regra desta skill; ao acrescentar uma âncora.

1. Corrija a âncora com a skill, sem olhar o gabarito.
2. Compare com a tabela da seção 1.
3. Para cada competência fora da faixa, ache a regra que causou o desvio (F1–F8 ou nova).
4. Mude a regra. Registre em `Falhas observadas` com data e motivo.
5. Corrija de novo a âncora **e** o texto fraco. Se a âncora subiu e o fraco também subiu, a regra inflou. Desfaça.

## 4. Contestação

Se o aluno discordar de uma nota:

- **Insistência não muda nota.** Argumento novo, fonte nova ou prova de erro de aplicação mudam, com o motivo escrito.
- Peça ao aluno **o critério** que ele acha mal aplicado. Reavalie só aquele ponto.
- Se o aluno afirmar que o texto tem nota oficial conhecida (por exemplo, "é uma nota 1000 do INEP"), **verifique a fonte** antes de aceitar ou rejeitar. Com fonte confirmada, trate a nota como gabarito: descubra **quais critérios foram mal aplicados** e liste-os (F1–F8). Não defenda a nota antiga.
- Se a verificação não for possível, diga: "não consegui confirmar". Reavalie pelos critérios, sem prometer a nota.
- Ao corrigir a si mesmo, nomeie o erro, mostre a nota nova e pare. Sem pedido de desculpa longo.
- Se o argumento do aluno estiver errado, mantenha a nota e explique com trecho e critério. Sem aceitar para agradar.

## 5. Dados do corpus (todos `NÃO VERIFICADO`)

Os dois relatórios de pesquisa ("Metodologia e Corpus" e "Investigação do corpus 2021–2025") descrevem 15 redações nota 1000. Não use os números deles como parâmetro. Motivos:

- Os arquivos brutos citados (CSVs, XLSX, transcrições, `RAW_SCHEMA_ENEM.md`, `LIMITACOES.md` e outros) não foram anexados.
- **Contagens implausíveis.** Um relatório cita "cerca de 2.200 palavras e 45 frases" em uma redação e 48,9 palavras por frase. Redação ENEM tem até 30 linhas. A âncora A1 tem 353 palavras e 16 frases (22 palavras por frase). Trate esses valores como erro de relatório até prova contrária.
- Os dois relatórios divergem na procedência (Estratégia; Guia do Estudante + Estratégia) e no Kappa (0,75–0,82 versus "cerca de 0,75, como ilustração").
- Os exemplos numéricos são de redações diferentes e não se comparam.
- Um corpus só de nota 1000 não permite calibrar nota por proximidade.

Consequência: `CPM = NÃO CALIBRADO`. Não derive pesos, médias ou cortes desses relatórios.

## 6. Limites desta construção

- O texto literal dos descritores de nível da cartilha **não** foi lido nesta construção. Os pontos de nota zero, tangenciamento (40 pontos) e C5 vêm de reportagem sobre a cartilha 2026 `[S]`. Com web, cite a cartilha vigente: https://www.gov.br/inep/pt-br/centrais-de-conteudo/acervo-linha-editorial/publicacoes-institucionais/avaliacoes-e-exames-da-educacao-basica/a-redacao-do-enem-2026-cartilha-do-a-participante
- As heurísticas de C1, C4 e C5 em `competencias.md` são `[PRJ]` e nascem de um único caso. Valide-as com mais âncoras.
- Há uma âncora de topo. Faltam âncoras de nota média e baixa.
- Esta skill estima. A nota oficial vem de dois corretores humanos e da média deles `[S]`.
