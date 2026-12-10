#!/usr/bin/env python3
"""Registro e análise de progresso (redação e simulados). Só biblioteca padrão.

Uso:
  series.py add-redacao  --data 2026-12-06 --tema "..." --ano 2025 --c 160,120,120,160,120
                         [--faixas 120-200,80-160,80-160,120-200,80-160 | --margem 40]
                         [--c1b 160] [--modo a] [--notas ""]
                         (--c: valores centrais com a C1 no modo (a), o oficial; --c1b: C1 no modo (b),
                          diagnóstico sem ortografia; --faixas: faixa por competência, mín-máx;
                          sem --faixas, a faixa é o valor central ± margem, limitada a 0–200;
                          --ano: ano da prova/proposta, padrão = ano de --data)
  series.py add-simulado --data 2026-12-06 --id SIM01 --area CH --n 45 --acertos 28 [--tempo 150]
                         [--erros H12:interpretacao,H5:conteudo] [--dificuldade media]
                         (erros: separe por vírgula; cada item errado conta uma vez, mesmo repetindo a habilidade)
  series.py show   [redacao|simulado]
  series.py mentor [--modo a] [--so redacao|simulado] [--area CH] [--hoje AAAA-MM-DD]
  series.py validate
Opção global: --dir PASTA  (pasta dos CSV). Sem --dir, a pasta é, nesta ordem:
  1. $ENEM_WORKSPACE/series, se a variável ENEM_WORKSPACE estiver definida;
  2. ./meu-enem/series, se ./meu-enem existir (workspace criado por /stuartmill-inep:iniciar);
  3. ./series (compatível com versões anteriores).
add-* e mentor mostram a pasta usada.

Regras de tendência: [PRJ]. Ruído da redação = 40 pontos (redacao.md, "Série e evolução").
Simulado: comparação binomial; indício, não prova. Nunca estima nota TRI (INV-11).
"""
import argparse
import csv
import math
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

AREAS = {"LC": "Linguagens", "CH": "Humanas", "CN": "Natureza", "MT": "Matemática"}
TIPOS = {"interpretacao", "conteudo", "calculo", "atencao", "tempo", "chute", "outro"}
RED_COLS = ["data", "tema", "ano", "modo_c1", "c1", "c2", "c3", "c4", "c5", "total", "margem",
            "faixas", "c1_b", "notas"]
RED_COLS_V1 = ["data", "tema", "modo_c1", "c1", "c2", "c3", "c4", "c5", "total", "margem", "notas"]
NEW_RED_COLS = [c for c in RED_COLS if c not in RED_COLS_V1]  # ausentes em séries antigas
SIM_COLS = ["data", "sim_id", "area", "n", "acertos", "tempo_min", "erros", "dificuldade"]
WORKSPACE_DEFAULT = "meu-enem"  # destino padrão de scaffold.sh em /stuartmill-inep:iniciar
NOISE = 40
Z = 1.64
REVIEW_DAYS = [1, 3, 7, 14, 30]
RECALL_C = {
    "C1": "Sem consultar, explique a regra do último desvio recorrente.",
    "C2": "Escreva o recorte do tema em uma frase, sem olhar a proposta.",
    "C3": "Liste dois argumentos próprios que os motivadores não trazem.",
    "C4": "Troque três conectivos repetidos do último texto. Justifique.",
    "C5": "Escreva agente, ação, meio, efeito e detalhamento em cinco linhas.",
}


def resolve_dir(explicit):
    """--dir explícito > $ENEM_WORKSPACE/series > ./meu-enem/series (se existir) > ./series."""
    if explicit:
        return Path(explicit)
    ws = os.environ.get("ENEM_WORKSPACE", "").strip()
    if ws:
        return Path(ws).expanduser() / "series"
    if Path(WORKSPACE_DEFAULT).is_dir():
        return Path(WORKSPACE_DEFAULT) / "series"
    return Path("series")


def where(d):
    return str(d.resolve())


def die(msg):
    print(f"ERRO: {msg}", file=sys.stderr)
    sys.exit(2)


def parse_date(s):
    try:
        return datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError:
        die(f"data inválida: {s} (use AAAA-MM-DD)")


def read_rows(path, cols):
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for i, r in enumerate(rows, start=2):
        if cols is RED_COLS:
            for c in NEW_RED_COLS:  # série v1: colunas novas ficam vazias
                r.setdefault(c, "")
        if set(cols) - set(r):
            die(f"{path.name} linha {i}: colunas ausentes {sorted(set(cols) - set(r))}")
    rows.sort(key=lambda r: r["data"])
    return rows


def append_row(path, cols, row):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        with path.open(newline="", encoding="utf-8") as f:
            header = next(csv.reader(f), [])
        if header and header != cols:
            if set(header) - set(cols):
                die(f"{path.name}: cabeçalho desconhecido {header}")
            old = read_rows(path, cols)  # preenche colunas novas com ""
            with path.open("w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=cols)
                w.writeheader()
                w.writerows({c: r.get(c, "") for c in cols} for r in old)
            print(f"Série migrada para o formato novo: {path.name} ({len(old)} registros mantidos).")
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        if new:
            w.writeheader()
        w.writerow(row)
    return ",".join(str(row[c]) for c in cols)


# ---------- registro ----------
def add_redacao(a, d):
    parse_date(a.data)
    if a.modo not in ("a", "b"):
        die("modo deve ser a ou b")
    try:
        c = [int(x) for x in a.c.split(",")]
    except ValueError:
        die("--c exige cinco inteiros separados por vírgula")
    if len(c) != 5 or any(x < 0 or x > 200 or x % 20 for x in c):
        die("--c exige cinco valores centrais de 0 a 200, múltiplos de 20 (média de A e B)")
    if a.margem < 0 or a.margem > 80:
        die("margem fora de 0 a 80 (por competência)")
    ano = a.ano if a.ano is not None else parse_date(a.data).year
    if not 1998 <= ano <= 2100:
        die("--ano fora de 1998 a 2100 (ano da prova ou da proposta)")
    faixas = parse_faixas(a.faixas, c) if a.faixas else [
        (max(0, x - a.margem), min(200, x + a.margem)) for x in c]
    c1b = ""
    if a.c1b is not None:
        if a.c1b < 0 or a.c1b > 200 or a.c1b % 20:
            die("--c1b exige um valor de 0 a 200, múltiplo de 20")
        c1b = a.c1b
    row = dict(zip(RED_COLS, [a.data, a.tema, ano, a.modo, *c, sum(c), a.margem,
                              fmt_faixas(faixas), c1b, a.notas]))
    line = append_row(d / "redacao.csv", RED_COLS, row)
    lo, hi = total_faixa(c, faixas)
    print(f"Registrado. Total central {sum(c)} (faixa {lo}–{hi}).\nREGISTRO redacao.csv: {line}")
    print(f"Pasta da série: {where(d)}")


def parse_faixas(s, centrais=None):
    """'120-200,80-160,...' -> [(120, 200), ...]; cada faixa contém o valor central."""
    try:
        fx = [tuple(int(v) for v in item.split("-")) for item in s.replace(";", ",").split(",")]
    except ValueError:
        die("--faixas exige cinco pares mín-máx separados por vírgula, ex.: 120-160,80-120,...")
    if len(fx) != 5 or any(len(f) != 2 for f in fx):
        die("--faixas exige cinco pares mín-máx, um por competência")
    for i, (lo, hi) in enumerate(fx, start=1):
        if not (0 <= lo <= hi <= 200) or lo % 20 or hi % 20:
            die(f"faixa da C{i} inválida: {lo}-{hi} (0 a 200, múltiplos de 20, mín ≤ máx)")
        if centrais and not lo <= centrais[i - 1] <= hi:
            die(f"faixa da C{i} ({lo}-{hi}) não contém o valor central {centrais[i - 1]}")
    return fx


def total_faixa(centrais, faixas):
    """Faixa do total: central ± raiz da soma dos quadrados das margens, arredondada a 10
    (response_standard.md, regras de preenchimento). Margem da competência = maior distância
    do central a um extremo da faixa. Com margem 40 em todas: ±90."""
    total = sum(centrais)
    margens = [max(c - lo, hi - c) for c, (lo, hi) in zip(centrais, faixas)]
    meio = int(round(math.sqrt(sum(m * m for m in margens)) / 10.0)) * 10
    return max(0, total - meio), min(1000, total + meio)


def fmt_faixas(fx):
    return ";".join(f"{lo}-{hi}" for lo, hi in fx)


def parse_erros(s):
    out = []
    for tok in filter(None, (s or "").replace(";", ",").split(",")):
        m = re.fullmatch(r"H(\d{1,2}):(\w+)", tok.strip())
        if not m or not 1 <= int(m.group(1)) <= 30 or m.group(2) not in TIPOS:
            die(f"erro inválido '{tok}'. Formato H<1-30>:<{'|'.join(sorted(TIPOS))}>")
        out.append((f"H{int(m.group(1))}", m.group(2)))
    return out


def add_simulado(a, d):
    parse_date(a.data)
    if a.area not in AREAS:
        die(f"área deve ser uma de {sorted(AREAS)}")
    if not 0 <= a.acertos <= a.n or a.n <= 0:
        die("acertos deve estar entre 0 e n")
    erros = parse_erros(a.erros)
    if len(erros) > a.n - a.acertos:
        die("mais erros listados do que itens errados")
    row = dict(zip(SIM_COLS, [a.data, a.id, a.area, a.n, a.acertos, a.tempo or "",
                              ";".join(f"{h}:{t}" for h, t in erros), a.dificuldade or ""]))
    line = append_row(d / "simulado.csv", SIM_COLS, row)
    print(f"Registrado. Acerto {a.acertos}/{a.n} ({100*a.acertos/a.n:.0f}%).\nREGISTRO simulado.csv: {line}")
    print(f"Pasta da série: {where(d)}")


# ---------- análise ----------
def trend(v, noise=NOISE):
    """Tendência de uma série de valores [PRJ]."""
    if len(v) < 3:
        return "dados insuficientes", f"n={len(v)}; mínimo 3"
    d1, d2 = v[-1] - v[-2], v[-2] - v[-3]
    if d1 > noise and d2 > noise:
        return "alta", f"+{d2} e +{d1} nos dois últimos"
    if d1 < -noise and d2 < -noise:
        return "queda", f"{d2} e {d1} nos dois últimos"
    last3 = v[-3:]
    if max(last3) - min(last3) <= noise:
        return "platô", f"variação {max(last3)-min(last3)} nos três últimos"
    net = v[-1] - v[-3]
    if v[-3] <= v[-2] <= v[-1] and net > noise:
        return "indício de alta", f"+{net} em três textos, passos pequenos"
    if v[-3] >= v[-2] >= v[-1] and net < -noise:
        return "indício de queda", f"{net} em três textos, passos pequenos"
    return "oscilação", f"últimos três: {last3}"


def sim_trend(rows):
    """Compara os dois últimos simulados da área com os anteriores (binomial) [PRJ]."""
    if len(rows) < 3:
        return "dados insuficientes", f"n={len(rows)}; mínimo 3"
    rec, base = rows[-2:], rows[:-2]
    n1, k1 = sum(int(r["n"]) for r in rec), sum(int(r["acertos"]) for r in rec)
    n0, k0 = sum(int(r["n"]) for r in base), sum(int(r["acertos"]) for r in base)
    p1, p0 = k1 / n1, k0 / n0
    pp = (k1 + k0) / (n1 + n0)
    se = math.sqrt(pp * (1 - pp) * (1 / n1 + 1 / n0)) or 1e-9
    z = (p1 - p0) / se
    det = f"{100*p0:.0f}% → {100*p1:.0f}%"
    if z > Z:
        return "alta", det
    if z < -Z:
        return "queda", det
    return "platô", f"{det}; mudança dentro do ruído"


def nome_tipo(t):
    return {"interpretacao": "interpretação", "conteudo": "conteúdo", "calculo": "cálculo",
            "atencao": "atenção"}.get(t, t)


def spark(v, top):
    """Série em blocos ▁▂▃▄▅▆▇█ (visual curto), escala 0..top."""
    bars = "▁▂▃▄▅▆▇█"
    return "".join(bars[min(7, int(max(0, x) / top * 7.999))] for x in v[-8:])


def head(nome, lab):
    if lab == "dados insuficientes":
        return f"{nome}: dados insuficientes"
    return f"{nome} com {lab}" if lab.startswith("indício") else f"{nome} em {lab}"


def fmt_status(label):
    return {"platô": "PLATÔ"}.get(label, label)


def mentor(a, d):
    today = parse_date(a.hoje) if a.hoje else date.today()
    red_all = read_rows(d / "redacao.csv", RED_COLS)
    sim = read_rows(d / "simulado.csv", SIM_COLS)
    modo = a.modo or "a"  # padrão (a): comparável à grade oficial
    red = [r for r in red_all if r["modo_c1"] == modo]
    if a.so == "simulado":
        red_all, red = [], []
    if a.so == "redacao":
        sim = []
    if a.area:
        sim = [r for r in sim if r["area"] == a.area]
    other = len(red_all) - len(red)

    if not red_all and not sim:
        print("CARTÃO MENTOR\nSem registros. Use add-redacao ou add-simulado.")
        print(f"Pasta da série: {where(d)}")
        return

    heads, lines_exp, lines_app = [], [], []
    focus = []
    # Redação
    if red:
        tot = [int(r["total"]) for r in red]
        lab, det = trend(tot)
        heads.append(head("Redação", lab))
        lines_exp.append(f"Redação, modo ({modo}), n={len(red)}. Último total: {tot[-1]}.")
        fx = red[-1].get("faixas", "")
        if fx:
            pares = [tuple(int(v) for v in p.split("-")) for p in fx.split(";")]
            lo, hi = total_faixa([int(red[-1][f"c{i}"]) for i in range(1, 6)], pares)
            lines_exp.append(f"Faixa do último texto: {lo}–{hi} "
                             f"({red[-1].get('ano') or 'ano não registrado'}).")
        gap = [int(r["c1"]) - int(r["c1_b"]) for r in red if r.get("c1_b")]
        if gap:
            lines_exp.append(f"C1 (a) − C1 (b), média de {len(gap)} texto(s): {sum(gap) / len(gap):.0f} pontos "
                             "(custo da ortografia e da digitação; diagnóstico).")
        if other:
            lines_exp.append(f"{other} texto(s) em outro modo ficaram fora da tendência.")
        lines_exp += ["", "| Competência | Média dos 3 últimos | Série | Status | Detalhe |", "|---|---|---|---|---|"]
        gaps = []
        for i in range(1, 6):
            v = [int(r[f"c{i}"]) for r in red]
            m3 = sum(v[-3:]) / len(v[-3:])
            l, dt = trend(v)
            lines_exp.append(f"| C{i} | {m3:.0f} | {spark(v, 200)} | {fmt_status(l)} | {dt} |")
            gaps.append((200 - m3, i, l))
        lines_exp.append(f"| Total | {sum(tot[-3:])/len(tot[-3:]):.0f} | {spark(tot, 1000)} | {fmt_status(lab)} | {det} |")
        gaps.sort(reverse=True)
        for g, i, l in gaps[:2]:
            focus.append(f"Foco C{i}: faltam {g:.0f} pontos até 200. Meta [PRJ]: subir 40 em dois textos.")
        lines_app += focus
        recall = RECALL_C[f"C{gaps[0][1]}"]
    else:
        recall = None

    # Simulados
    by_area = defaultdict(list)
    for r in sim:
        by_area[r["area"]].append(r)
    if sim:
        lines_exp += ["", "| Área | Simulados | Último acerto | Série | Status | Detalhe |", "|---|---|---|---|---|---|"]
        for ar in sorted(by_area):
            rs = by_area[ar]
            last = rs[-1]
            l, dt = sim_trend(rs)
            pct = [100 * int(x["acertos"]) / int(x["n"]) for x in rs]
            lines_exp.append(f"| {AREAS[ar]} | {len(rs)} | {pct[-1]:.0f}% | {spark(pct, 100)} | {fmt_status(l)} | {dt} |")
            if l != "dados insuficientes":
                heads.append(head(AREAS[ar], l))
        cnt = Counter()
        last_date = {}
        sims_of = defaultdict(set)
        for r in sim:
            for h, t in parse_erros(r["erros"]):
                key = (r["area"], h)
                cnt[key] += 1
                sims_of[key].add(r["sim_id"])
                last_date[key] = max(last_date.get(key, r["data"]), r["data"])
        rec = [(k, c) for k, c in cnt.most_common() if len(sims_of[k]) >= 2][:5]
        if rec:
            lines_exp += ["", "Habilidades com erro recorrente (2 ou mais simulados):"]
            for (ar, h), c in rec:
                ld = parse_date(last_date[(ar, h)])
                due = [(ld + timedelta(days=x)).isoformat() for x in REVIEW_DAYS if ld + timedelta(days=x) >= today]
                when = ", ".join(due) if due else "ciclo de revisão concluído"
                lines_exp.append(f"- {h} ({AREAS[ar]}): {c} erros. Revisões: {when}.")
                lines_app.append(f"Revisar {h} ({AREAS[ar]}) em {due[0]}." if due else f"{h} ({AREAS[ar]}): ciclo de revisão concluído.")
            if recall is None:
                recall = "Explique com suas palavras por que o distrator errado atraiu você."
        tipos = Counter()
        for r in sim[-2:]:
            for _, t in parse_erros(r["erros"]):
                tipos[t] += 1
        if tipos and tipos.most_common(1)[0][1] >= 2:
            t, c = tipos.most_common(1)[0]
            tot_e = sum(tipos.values())
            lines_exp.append(f"Erro mais comum nos 2 últimos simulados: {nome_tipo(t)} ({c} de {tot_e}).")
            if c >= 2 and c / tot_e >= 0.5:
                lines_app.append(f"Erro dominante: {nome_tipo(t)}. Revise cada item errado por esse motivo.")
        ritmos = [int(r["tempo_min"]) / int(r["n"]) for r in sim if r["tempo_min"]]
        if ritmos:
            lines_exp.append(f"Ritmo médio: {sum(ritmos)/len(ritmos):.1f} min por item.")

    print(f"CARTÃO MENTOR — {today.isoformat()}")
    print("\n1 IDEIA CENTRAL")
    print(". ".join(heads) + "." if heads else "Sem tendência definida ainda.")
    print("\n2 EXPLICAÇÃO")
    print("\n".join(lines_exp))
    print("\n3 APLICAÇÃO")
    print("\n".join(f"- {x}" for x in lines_app) if lines_app else "- Registrar mais dados antes de agir.")
    print("\n4 VERIFICAÇÃO")
    if recall:
        print(f"Autoteste: {recall}")
    print(f"Dados: {len(red_all)} redações, {len(sim)} simulados. Regras [PRJ] em mentoria.md.")
    print(f"Pasta da série: {where(d)}")
    print("\n5 CONCLUSÃO")
    print("Valores centrais; cada texto tem sua faixa. Estimativa pedagógica, não nota oficial.")
    print("Tema e dificuldade diferentes podem explicar a variação.")
    print("Simulado não gera nota TRI. Validação humana recomendada.")


def show(a, d):
    for name, cols in (("redacao", RED_COLS), ("simulado", SIM_COLS)):
        if a.tipo in (None, name):
            rows = read_rows(d / f"{name}.csv", cols)
            print(f"## {name} ({len(rows)})")
            for r in rows:
                print(" | ".join(str(r[c]) for c in cols))


def validate(a, d):
    n = 0
    for r in read_rows(d / "redacao.csv", RED_COLS):
        n += 1
        c = [int(r[f"c{i}"]) for i in range(1, 6)]
        if sum(c) != int(r["total"]) or r["modo_c1"] not in ("a", "b"):
            die(f"redacao {r['data']}: total ou modo inconsistente")
        if r.get("faixas"):
            parse_faixas(r["faixas"], c)
    for r in read_rows(d / "simulado.csv", SIM_COLS):
        n += 1
        if r["area"] not in AREAS or int(r["acertos"]) > int(r["n"]):
            die(f"simulado {r['sim_id']}: área ou acertos inválidos")
        parse_erros(r["erros"])
    print(f"OK: {n} registros válidos.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dir", default=None,
                   help="pasta dos CSV (padrão: $ENEM_WORKSPACE/series, ./meu-enem/series ou ./series)")
    sp = p.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("add-redacao")
    r.add_argument("--data", required=True); r.add_argument("--tema", required=True)
    r.add_argument("--modo", default="a"); r.add_argument("--c", required=True)
    r.add_argument("--margem", type=int, default=40); r.add_argument("--notas", default="")
    r.add_argument("--ano", type=int); r.add_argument("--faixas"); r.add_argument("--c1b", type=int)
    s = sp.add_parser("add-simulado")
    s.add_argument("--data", required=True); s.add_argument("--id", required=True)
    s.add_argument("--area", required=True); s.add_argument("--n", type=int, required=True)
    s.add_argument("--acertos", type=int, required=True); s.add_argument("--tempo", type=int)
    s.add_argument("--erros", default=""); s.add_argument("--dificuldade")
    sh = sp.add_parser("show"); sh.add_argument("tipo", nargs="?", choices=["redacao", "simulado"])
    m = sp.add_parser("mentor"); m.add_argument("--modo"); m.add_argument("--hoje")
    m.add_argument("--so", choices=["redacao", "simulado"]); m.add_argument("--area", choices=sorted(AREAS))
    sp.add_parser("validate")
    a = p.parse_args()
    d = resolve_dir(a.dir)
    {"add-redacao": add_redacao, "add-simulado": add_simulado, "show": show,
     "mentor": mentor, "validate": validate}[a.cmd](a, d)


if __name__ == "__main__":
    main()
