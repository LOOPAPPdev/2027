#!/usr/bin/env python3
"""Ingestão do KB: baixa (ou recebe) PDFs, calcula sha256, escreve o manifesto (A_RAG_KB_v2.md, seção 4).

Uso:
  kb_ingest.py --list                       # mostra o registro e o que falta
  kb_ingest.py --all                        # baixa todos os URLs de kb_sources.tsv
  kb_ingest.py --id INEP-CARTILHA-RED-2026  # baixa um
  kb_ingest.py --id INEP-CARTILHA-RED-2026 --local ~/Downloads/cartilha.pdf
  kb_ingest.py --check                      # KB-04: documento sem sha256 é rejeitado

Sem --kb, a pasta é $ENEM_WORKSPACE/kb, ou ./meu-enem/kb se ./meu-enem existir, ou ./kb.

Rode na SUA máquina. O ambiente de nuvem não alcança download.inep.gov.br.
Se o servidor recusar o download automático, baixe pelo navegador e use --local.
Páginas (não PDFs) apontadas em 'url' exigem escolher o arquivo certo e usar --local.
"""
import argparse, csv, hashlib, os, re, shutil, subprocess, sys, urllib.request
from datetime import date
from pathlib import Path

TSV = Path(__file__).resolve().parent.parent / "references" / "kb_sources.tsv"
FIELDS = ["document_id", "collection", "source_type", "authority_level", "institution", "document_title",
          "year", "document_version", "supersedes", "source_url", "retrieved_at", "sha256", "language",
          "copyright_handling", "status"]


def resolve_kb(explicit):
    """--kb explícito > $ENEM_WORKSPACE/kb > ./meu-enem/kb (se existir) > ./kb (mesma ordem de series.py)."""
    if explicit:
        return Path(explicit)
    ws = os.environ.get("ENEM_WORKSPACE", "").strip()
    if ws:
        return Path(ws).expanduser() / "kb"
    if Path("meu-enem").is_dir():
        return Path("meu-enem") / "kb"
    return Path("kb")


def registry():
    with TSV.open(encoding="utf-8", newline="") as f:
        return {r["document_id"]: r for r in csv.DictReader(f, delimiter="\t")}


def manifest_ids(path):
    if not path.exists():
        return {}
    txt = path.read_text(encoding="utf-8")
    out = {}
    for blk in re.split(r"\n(?=- document_id:)", txt):
        m = re.search(r"document_id:\s*(\S+)", blk)
        if m:
            sha = re.search(r"sha256:\s*\"?([0-9a-f]{64})\"?", blk)
            out[m.group(1)] = sha.group(1) if sha else None
    return out


def write_entry(kb, rec, sha, status):
    mp = kb / "MANIFEST.yaml"
    txt = mp.read_text(encoding="utf-8") if mp.exists() else "documents:\n"
    txt = txt.replace("documents: []", "documents:")
    # remove bloco antigo do mesmo id
    txt = re.sub(r"\n- document_id: " + re.escape(rec["document_id"]) + r"\n(?:  .*\n?)*", "\n", txt)
    vals = dict(rec, institution="INEP", retrieved_at=date.today().isoformat(), sha256=sha,
                language="pt-BR", status=status, source_url=rec["url"], document_title=rec["title"])
    blk = ["- document_id: " + rec["document_id"]]
    for k in FIELDS[1:]:
        v = vals.get(k, "null")
        blk.append(f'  {k}: "{v}"' if k in ("document_title", "source_url", "document_version") else f"  {k}: {v}")
    mp.write_text(txt.rstrip("\n") + "\n" + "\n".join(blk) + "\n", encoding="utf-8")


def ingest(kb, rec, local=None):
    raw = kb / "raw"; raw.mkdir(parents=True, exist_ok=True)
    dest = raw / f"{rec['document_id']}.pdf"
    if local:
        shutil.copyfile(local, dest)
    else:
        try:
            req = urllib.request.Request(rec["url"], headers={"User-Agent": "Mozilla/5.0 (kb-ingest)"})
            with urllib.request.urlopen(req, timeout=60) as r, dest.open("wb") as f:
                shutil.copyfileobj(r, f)
        except Exception as e:  # noqa
            write_entry(kb, rec, "null", "pending_verification")
            print(f"FALHA {rec['document_id']}: {e}. Baixe pelo navegador e use --local. status: pending_verification")
            return False
    sha = hashlib.sha256(dest.read_bytes()).hexdigest()
    status = "current"
    if dest.read_bytes()[:4] != b"%PDF":
        status = "pending_verification"
        print(f"AVISO {rec['document_id']}: o arquivo não é PDF (página HTML?). status: pending_verification")
    txt = kb / "text"; txt.mkdir(exist_ok=True)
    if shutil.which("pdftotext") and status == "current":
        subprocess.run(["pdftotext", "-layout", str(dest), str(txt / f"{rec['document_id']}.txt")], check=False)
    write_entry(kb, rec, sha, status)
    print(f"OK {rec['document_id']} sha256={sha[:12]}… status={status}")
    return status == "current"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kb", default=None, help="pasta do KB (padrão: $ENEM_WORKSPACE/kb, ./meu-enem/kb ou ./kb)")
    ap.add_argument("--id"); ap.add_argument("--local"); ap.add_argument("--all", action="store_true")
    ap.add_argument("--list", action="store_true"); ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    kb = resolve_kb(a.kb); reg = registry(); have = manifest_ids(kb / "MANIFEST.yaml")
    if a.list or a.check:
        bad = 0
        for i, r in reg.items():
            sha = have.get(i)
            state = "ingerido" if sha else ("sem sha256 (rejeitado, KB-04)" if i in have else "não ingerido")
            bad += 0 if sha else 1
            print(f"{i:32} {r['authority_level']}  {state}")
        print(f"Pendentes: {bad} de {len(reg)}. KB: {kb.resolve()}")
        sys.exit(1 if (a.check and bad) else 0)
    if a.id:
        if a.id not in reg: sys.exit(f"id desconhecido: {a.id}")
        sys.exit(0 if ingest(kb, reg[a.id], a.local) else 1)
    if a.all:
        res = [ingest(kb, r) for r in reg.values()]
        print(f"Ingeridos: {sum(res)} de {len(res)}.")
        sys.exit(0 if all(res) else 1)
    ap.print_help()


if __name__ == "__main__":
    main()
