#!/usr/bin/env python3
"""Confere o padrão de resposta: frases com até 12 palavras; parágrafos com até 60 palavras.

Uso: python3 check_style.py arquivo.md      ou      cat resposta.md | python3 check_style.py -
Saída: lista de violações e RESULTADO. Código de saída 1 se houver violação.

Não contam: blocos de código, linhas de citação literal (começam com '>'), linha REGISTRO,
cabeçalhos e separadores de tabela. Cada célula de tabela e cada item de lista é uma frase.
Exceção expressa do usuário (ex.: /relatorio-completo) justifica rodar com --max-frase 20 --max-par 90.
"""
import argparse
import re
import sys

WORD = re.compile(r"[\wÀ-ÿ][\wÀ-ÿ'’\-/%.,:]*")


def words(s):
    s = re.sub(r"[*_`]", "", s)
    return [w for w in WORD.findall(s) if re.search(r"\w", w)]


def split_sentences(text):
    parts = re.split(r"(?<=[.!?;])\s+", text.strip())
    return [p for p in parts if p]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--max-frase", type=int, default=12)
    ap.add_argument("--max-par", type=int, default=60)
    a = ap.parse_args()
    text = sys.stdin.read() if a.path == "-" else open(a.path, encoding="utf-8").read()

    bad, in_code, par, par_start, checked = [], False, [], 0, 0

    def flush():
        nonlocal par
        if par:
            n = sum(len(words(x)) for x in par)
            if n > a.max_par:
                bad.append(f"linha {par_start}: parágrafo com {n} palavras (máx {a.max_par})")
        par = []

    for i, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if line.startswith("```"):
            flush(); in_code = not in_code; continue
        if in_code or not line or line.startswith(">") or line.startswith("#") \
                or line.startswith("REGISTRO") or re.fullmatch(r"[|\-: ]+", line):
            flush(); continue
        is_table = line.startswith("|")
        is_list = bool(re.match(r"([-*]|\d+[.)])\s+", line))
        units = [c.strip() for c in line.strip("|").split("|")] if is_table else [re.sub(r"^([-*]|\d+[.)])\s+", "", line)]
        for u in units:
            for s in split_sentences(u):
                n = len(words(s)); checked += 1
                if n > a.max_frase:
                    bad.append(f"linha {i}: frase com {n} palavras (máx {a.max_frase}): {s[:60]}…")
        if is_table or is_list:
            flush()
        else:
            if not par:
                par_start = i
            par.append(line)
    flush()

    for b in bad:
        print("VIOLAÇÃO", b)
    print(f"Frases/células conferidas: {checked}.")
    print("RESULTADO:", "reprovado" if bad else "aprovado")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
