# Próximos passos

## 1. Usar

Instalar no Claude Code:

```
/plugin marketplace add LOOPAPPdev/2027
/plugin install stuartmill-inep@loop-2027
/plugin install systemic-analysis@loop-2027
```

No claude.ai: **Customize > Plugins > Add > Upload plugin**, com o zip de cada plugin (como gerar: seção 3).

- **ENEM:** `/stuartmill-inep:iniciar` cria a pasta `meu-enem/` (série, KB, regras). Depois `/stuartmill-inep:corrigir`, `/stuartmill-inep:simulado`, `/stuartmill-inep:registrar`, `/stuartmill-inep:mentor`. No chat basta escrever o pedido.
- **Dados do aluno:** ficam em `$ENEM_WORKSPACE/series`, senão `./meu-enem/series`, senão `./series`. Faça cópia dessa pasta.
- **Fontes do Inep:** com `/stuartmill-inep:ingerir` o aluno entrega os PDFs oficiais. Sem eles, as notas citam resumos secundários `[S]` e `[X]`.
- **Análise sistémica:** peça "analisa este sistema…". O resultado é um `case.json` validado e um relatório 01–08.

## 2. Testar

Rápido (segundos), a cada mudança:

```bash
claude plugin validate .
```

```bash
for t in plugins/*/tests; do python3 -m unittest discover -s "$t"; done
```

Comportamento (minutos, usa `claude -p`):

```bash
python3 -I evals/run_trigger_eval.py --eval-set evals/trigger_eval.json --runs 3 --model claude-sonnet-5-5 --out evals/results.json
```

```bash
python3 -I evals/benchmark/run_benchmark.py --workspace /tmp/bench --model claude-sonnet-5-5 --runs 2
```

Falta, e só você pode fazer:
1. Corrigir 5 a 10 redações reais e comparar as faixas com as notas de um professor ou com o espelho do Inep. É a única forma de calibrar as faixas.
2. Ingerir os PDFs oficiais (`/stuartmill-inep:ingerir`) e repetir a correção. Hoje 12 de 12 documentos estão pendentes.
3. Decidir os dois pontos abertos do relatório `docs/AUDIT_REPORT.md` §7 (ledger com trechos no cartão; bloco do mentor só com 3 ou mais textos).
4. Testar o upload do zip no claude.ai com uma conversa real.

## 3. Publicar (deploy)

Não há servidor: publicar é deixar o repositório acessível como marketplace.

1. Torne o repositório visível a quem vai usar (público, ou acesso de leitura para a equipe). Quem instala precisa de acesso ao GitHub.
2. Suba a versão em `plugins/*/.claude-plugin/plugin.json` quando houver mudança (hoje stuartmill-inep 2.1.0, systemic-analysis 1.1.0) e crie uma tag, por exemplo `git tag stuartmill-inep-v2.1.0`.
3. Para o claude.ai, gere o zip do plugin:

```bash
cd plugins/stuartmill-inep && zip -r ../../stuartmill-inep-2.1.0.zip . -x "tests/*" "*__pycache__*"
```

```bash
cd plugins/systemic-analysis && zip -r ../../systemic-analysis-1.1.0.zip . -x "tests/*" "*__pycache__*"
```

4. Quem já instalou atualiza com `/plugin marketplace update loop-2027`.
5. O validador avisa que falta um ícone (`ICON_MISSING`). Só importa se for enviar a um diretório oficial.

## 4. Merge

Estado em 2026-12-10: o branch padrão do GitHub ainda é `claude/nifty-ride-dc20lw`, e `main` está atrás dele (faltam o benchmark e as correções do `series.py`, das skills ZERO-20 e systemic-analysis).

1. Abra um pull request de `claude/nifty-ride-dc20lw` para `main`, revise os arquivos e faça o merge. O workflow `.github/workflows/validate.yml` roda no PR.
2. Em Settings > General, troque o branch padrão para `main`.
3. Em Settings > Branches, proteja `main`: exigir PR e o check `validate`.
4. Depois do merge, apague o branch de trabalho e crie a tag da versão.
5. Para uma nova mudança: branch novo, mudança, validar (seção 2), PR.
