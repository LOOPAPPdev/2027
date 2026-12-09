# RAW SCHEMA — conversão em placeholders funcionais

Objetivo: transformar a redação em moldura reaproveitável sem destruir a sintaxe que organiza o raciocínio. O conteúdo temático vira campo que descreve a **função** exigida. A voz do aluno não é trocada por texto pronto.

Conteúdo: 1 Cores e tokens · 2 O que preservar · 3 Dicionário · 4 Algoritmo · 5 Exemplo · 6 Renderização · 7 Rótulos de padrão (MUST, SHOULD, MAY)

## 1. Cores e tokens

| Cor | Token | Função |
|---|---|---|
| Azul `#2563EB` | `AZUL_PRESERVAR` | Conectivos, palavras funcionais, verbos estruturais, pontuação, moldura sintática |
| Vermelho `#DC2626` | `VERMELHO_FUNCAO` | Meta-análise da função semântica ou argumentativa |
| Preto `#111827` | `PRETO_SUBFUNCAO` | Segunda função distinta dentro de oração longa |
| Branco `#FFFFFF` com borda | `CAMPO_PREENCHER` | Conteúdo variável que o aluno preenche |

Sintaxe canônica: `⟦AZUL_PRESERVAR: …⟧` · `⟦VERMELHO_FUNCAO: …⟧` · `⟦PRETO_SUBFUNCAO: …⟧` · `[CAMPO_PREENCHER: descrição concreta]`.

Escreva o nome do token junto da cor. Assim o esquema segue legível em Markdown puro, impressão e daltonismo.

## 2. O que preservar e o que substituir

Preserve, se continuar funcionalmente correto: conectivos e operadores, palavras genéricas e funcionais, artigos, preposições, pronomes, expressões de retomada, verbos estruturais, pontuação, ordem das orações e dos parágrafos.

Preservar não é aprovar. Conector inadequado fica em azul, com alerta em vermelho. Apagá-lo esconderia do aluno o ponto a corrigir.

Verbo: preserve por padrão. Parametrize só se o verbo carrega o núcleo temático, se a ação precisa variar com o tema, ou se manter o verbo impede o reuso da moldura. Explique a decisão.

Substitua o conteúdo variável por campo **específico**. Evite `[ARGUMENTO]`, `[EXEMPLO]`, `[INFORMAÇÃO]` quando for possível dizer a função: `[CAMPO_PREENCHER: causa institucional específica do problema]`.

## 3. Dicionário de placeholders

| Código | Função |
|---|---|
| `[REPERTORIO]` | Autor, obra, teoria, fato ou conhecimento externo |
| `[IDEIA_REPERTORIO]` | Ideia atribuída ao repertório |
| `[PONTE_REPERTORIO_TEMA]` | Relação explícita entre repertório e tema |
| `[CONTEXTUALIZACAO]` | Delimitação social, histórica, temporal ou institucional |
| `[TEMA_RECORTADO]` | Recorte específico do tema |
| `[GRUPO_AFETADO]` | Grupo atingido |
| `[PROBLEMA_CENTRAL]` | Situação-problema |
| `[TESE]` | Ponto de vista defendido |
| `[CAUSA_1]` `[CAUSA_2]` | Eixos causais |
| `[MECANISMO_CAUSAL]` | Como a causa produz ou mantém o problema |
| `[AGENTE_CAUSADOR]` | Ator ou instituição associado à causa |
| `[OMISSAO_INSTITUCIONAL]` | Falha ou insuficiência institucional |
| `[EVIDENCIA]` | Dado, fato ou exemplo |
| `[EXEMPLIFICACAO]` | Caso concreto |
| `[GARANTIA_ARGUMENTATIVA]` | Por que a evidência sustenta a afirmação |
| `[CONSEQUENCIA]` | Efeito decorrente |
| `[RETOMADA_REFERENCIAL]` | Expressão que recupera referente ou proposição |
| `[CRENCA_SOCIAL]` | Estereótipo ou pressuposto analisado |
| `[INTERVENCAO_AGENTE]` | Responsável pela proposta |
| `[INTERVENCAO_ACAO]` | O que será feito |
| `[INTERVENCAO_MEIO]` | Como ou por qual instrumento |
| `[INTERVENCAO_FINALIDADE]` | Resultado pretendido |
| `[INTERVENCAO_DETALHAMENTO]` | Especificação de agente, ação ou meio |
| `[RETOMADA_CIRCULAR]` | Recuperação funcional da ideia de abertura |

O dicionário é extensível. Crie um código só se nenhum existente servir. Registre a definição.

## 4. Algoritmo

1. Leia a unidade no contexto do parágrafo e do texto.
2. Identifique a função sintática e discursiva.
3. Marque em azul o que permanece.
4. Substitua o conteúdo variável por campo branco.
5. Anote a função principal em vermelho.
6. Se houver outra função independente, anote em preto.
7. Preserve verbos e pontuação (regra da seção 2).
8. Confira se a versão parametrizada ainda é legível.
9. Registre decisões ambíguas. O original fica intacto, para servir de evidência.

## 5. Exemplo

Original (P2 da âncora, em ortografia do aluno):
> No entanto, a inércia governamental direcionada à tais pessoas não cumpre com o previsto na Carta Magna, visto que a falta de investimento em políticas públicas causa dificuldades no âmbito profissional deste setor - como a desvalorização salarial.

Convertido:

`⟦AZUL_PRESERVAR: No entanto, ⟧[CAMPO_PREENCHER: omissão do agente institucional responsável pelo direito] ⟦AZUL_PRESERVAR: não cumpre com o previsto em ⟧[CAMPO_PREENCHER: marco legal ou normativo pertinente]⟦AZUL_PRESERVAR: , visto que ⟧[CAMPO_PREENCHER: falha institucional específica] ⟦AZUL_PRESERVAR: causa ⟧[CAMPO_PREENCHER: impacto concreto]⟦AZUL_PRESERVAR: - como ⟧[CAMPO_PREENCHER: exemplo do impacto]⟦AZUL_PRESERVAR: .⟧`

Anotações:
- `⟦VERMELHO_FUNCAO: contraposição entre norma e realidade institucional⟧`
- `⟦PRETO_SUBFUNCAO: justificativa causal introduzida por "visto que"⟧`
- `⟦PRETO_SUBFUNCAO: exemplificação introduzida por "como"⟧`
- Camada de comentário (o original fica intacto): `à tais` — crase diante de "tais" (sugestão: "a tais").

## 6. Renderização

Markdown puro não garante cor. Se o usuário pedir visual colorido, gere um `.html` com CSS:

```css
.azul { color:#2563EB; } .vermelho { color:#DC2626; font-style:italic; }
.preto { color:#111827; font-weight:600; }
.campo { background:#fff; border:1.5px dashed #6b7280; padding:0 .3em; border-radius:4px; }
```

Cada span leva `title` com o nome do token. O HTML deve mostrar a legenda e ser legível em modo escuro.

## 7. Rótulos de padrão (MUST, SHOULD, MAY)

Um padrão frequente no corpus pode ser só estilo. Por isso cada padrão extraído recebe um rótulo, conforme a origem:

- `MUST`: decorre do gênero, do comando ou de critério oficial (por exemplo, proposta de intervenção que respeite os direitos humanos).
- `SHOULD`: estratégia recomendável quando pertinente (por exemplo, repertório de moldura que se articula à tese).
- `MAY`: recurso opcional, escolha autoral (por exemplo, citar um autor específico, abrir com ou sem repertório).
