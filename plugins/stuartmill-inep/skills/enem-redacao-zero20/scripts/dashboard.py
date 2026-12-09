#!/usr/bin/env python3
"""Dashboard linguístico MECÂNICO para redações ENEM (PIPELINE-ENEM-ZERO20, §2 e §8).

Uso:
    python3 dashboard.py redacao.txt            # tabela em Markdown
    python3 dashboard.py redacao.txt --json     # saída em JSON
    cat redacao.txt | python3 dashboard.py -    # lê da entrada padrão

O script NÃO faz análise morfossintática. Classes gramaticais, conectivos por
função, anáforas e catáforas ficam N/D aqui: exigem leitura contextual (ANOTACAO_MANUAL).
O script NÃO altera o texto. Ele só conta.

Regras de contagem (declaradas, para a contagem ser reproduzível):
  palavra   = sequência de letras/dígitos; hífen ou apóstrofo interno mantém uma palavra
              ("fizeram-se" = 1 palavra).
  parágrafo = bloco de texto separado por quebra de linha (linha em branco ou não).
  frase     = trecho encerrado por . ? ! seguido de espaço ou fim do texto.
              Abreviaturas comuns (Sr., Dra., etc.) não encerram frase.
  travessão = — ou –, e também hífen isolado entre espaços (" - ").
              Esse último caso aparece em textos digitados: contado à parte.
"""
import json
import re
import sys

WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9]+(?:[-'’][A-Za-zÀ-ÖØ-öø-ÿ0-9]+)*")
ABBREV = {"sr", "sra", "srs", "dr", "dra", "prof", "profa", "etc", "art", "arts",
          "n", "nº", "p", "pp", "ex", "cf", "obs", "séc", "sec", "ed", "vol"}


def split_paragraphs(text):
    return [p.strip() for p in re.split(r"\n+", text.strip()) if p.strip()]


def split_sentences(text):
    sentences, start = [], 0
    for m in re.finditer(r"[.?!]+[”\"')\]]*(?=\s|$)", text):
        before = text[start:m.start()].rstrip()
        last = re.findall(r"[A-Za-zÀ-ÿ]+$", before)
        if last and last[0].lower() in ABBREV and m.group().startswith(".") and len(m.group()) == 1:
            continue
        sentence = text[start:m.end()].strip()
        if sentence:
            sentences.append(sentence)
        start = m.end()
    tail = text[start:].strip()
    if tail:
        sentences.append(tail)
    return sentences


def analyze(text):
    words = WORD_RE.findall(text)
    paragraphs = split_paragraphs(text)
    sentences = split_sentences(text.replace("\n", " "))
    n_words, n_par, n_sent = len(words), len(paragraphs), len(sentences)

    open_quotes = text.count("“") + text.count("«")
    straight = text.count('"')
    spaced_hyphen = len(re.findall(r"(?<=\s)-(?=\s)", text))

    punct = {
        "virgulas": text.count(","),
        "pontos_finais": len(re.findall(r"\.(?!\.)", text)),
        "ponto_e_virgula": text.count(";"),
        "dois_pontos": text.count(":"),
        "travessoes_em_en": text.count("—") + text.count("–"),
        "hifen_espacado_como_travessao": spaced_hyphen,
        "parenteses_abertos": text.count("("),
        "aspas_pares": open_quotes if open_quotes else straight // 2,
        "interrogacoes": text.count("?"),
        "exclamacoes": text.count("!"),
    }

    def per100(x):
        return round(x / n_words * 100, 2) if n_words else None

    rows = [
        ("Palavras", n_words, "palavras", "regex de palavra (ver cabeçalho)", "MECANICO"),
        ("Caracteres com espaços", len(text.replace("\n", " ").strip()), "car.", "len() sem quebras de linha", "MECANICO"),
        ("Caracteres sem espaços", len(re.sub(r"\s", "", text)), "car.", "remove espaços e quebras", "MECANICO"),
        ("Parágrafos", n_par, "par.", "quebra de linha", "MECANICO"),
        ("Frases (períodos por pontuação final)", n_sent, "frases", "terminador . ? ! + espaço/fim", "MECANICO"),
        ("Palavras por frase", round(n_words / n_sent, 1) if n_sent else None, "pal./frase", "palavras ÷ frases", "MECANICO"),
        ("Palavras por parágrafo", round(n_words / n_par, 1) if n_par else None, "pal./par.", "palavras ÷ parágrafos", "MECANICO"),
    ]
    for key, val in punct.items():
        rows.append((f"Pontuação: {key}", val, "ocorr.", "contagem literal", "MECANICO"))
        rows.append((f"  {key} por 100 palavras", per100(val), "/100 pal.", "ocorr. ÷ palavras × 100", "MECANICO"))
    rows += [
        ("Classes gramaticais (verbos, substantivos, adjetivos, advérbios...)", "N/D", "-", "sem etiquetador morfossintático confiável", "N/D"),
        ("Conectivos por função, anáforas, catáforas, elipses", "N/D", "-", "exige leitura contextual", "ANOTACAO_MANUAL"),
        ("Repertórios, citações literais, paráfrases", "N/D", "-", "exige leitura contextual", "ANOTACAO_MANUAL"),
    ]

    notes = []
    if n_words > 600 or n_words < 120:
        notes.append("ESTIMATIVA: a contagem foge do que cabe em até 30 linhas (cerca de 250 a 450 palavras). "
                     "Confira se a entrada está completa ou se há texto extra colado.")
    if spaced_hyphen:
        notes.append(f"{spaced_hyphen} hífen(s) isolado(s) entre espaços. Provável travessão digitado como hífen. Não é desvio por si só em digitação.")
    return {"rows": rows, "notes": notes, "paragraphs": paragraphs, "sentences": sentences}


def to_markdown(result):
    out = ["| Indicador | Valor | Unidade | Método | Confiabilidade |", "|---|---:|---|---|---|"]
    for name, val, unit, method, status in result["rows"]:
        out.append(f"| {name} | {val} | {unit} | {method} | {status} |")
    for n in result["notes"]:
        out.append(f"\n> {n}")
    return "\n".join(out)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    text = sys.stdin.read() if args[0] == "-" else open(args[0], encoding="utf-8").read()
    result = analyze(text)
    if "--json" in sys.argv:
        print(json.dumps({"rows": [dict(zip(["indicador", "valor", "unidade", "metodo", "confiabilidade"], r))
                                   for r in result["rows"]], "notes": result["notes"]},
                         ensure_ascii=False, indent=2))
    else:
        print(to_markdown(result))


if __name__ == "__main__":
    main()
