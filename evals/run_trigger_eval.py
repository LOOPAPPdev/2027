#!/usr/bin/env python3
"""Trigger/routing eval for the repo's plugins, adapted from skill-creator's run_eval.py.

skill-creator's run_eval.py checks one skill at a time with a stub command. This runner loads
the real plugins with --plugin-dir and records WHICH skill each query invokes, so it also
tests routing between sibling skills (stuartmill-inep vs enem-redacao-zero20) and reports
when an older copy of a skill installed elsewhere on the account wins instead.

Usage (from any folder; runs `claude -p` in a scratch project):
  python3 evals/run_trigger_eval.py --eval-set evals/trigger_eval.json --runs 2 --workers 6 \
      --model <model-id> --out evals/results.json
"""
import argparse
import json
import os
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PLUGINS = [REPO / "plugins" / "stuartmill-inep", REPO / "plugins" / "systemic-analysis"]
TARGETS = ("enem-redacao-zero20", "stuartmill-inep", "systemic-analysis")


# Plugin commands show up as skills ("stuartmill-inep:simulado"). Each one runs a skill of its
# plugin, so a command counts as that skill: zero20 -> enem-redacao-zero20, the rest -> stuartmill-inep.
COMMANDS = {f"stuartmill-inep:{c.stem}": ("enem-redacao-zero20" if c.stem == "zero20" else "stuartmill-inep")
            for c in (REPO / "plugins" / "stuartmill-inep" / "commands").glob("*.md")}


def classify(skill):
    """Return (target, source): source is 'plugin' for the repo copy, 'other-copy' otherwise."""
    if not skill:
        return "none", ""
    if skill in COMMANDS:
        return COMMANDS[skill], "plugin"
    for t in TARGETS:
        if skill == t or skill.endswith(":" + t):
            plugin_prefix = skill.split(":")[0] if ":" in skill else ""
            src = "plugin" if plugin_prefix in ("stuartmill-inep", "systemic-analysis") else "other-copy"
            return t, src
    return "other:" + skill, ""


def run_one(query, model, timeout, workdir):
    cmd = ["claude", "-p", query, "--output-format", "stream-json", "--verbose"]
    for p in PLUGINS:
        cmd += ["--plugin-dir", str(p)]
    if model:
        cmd += ["--model", model]
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, cwd=workdir,
                            env=env, text=True)
    skill, start = None, time.time()
    try:
        for line in proc.stdout:
            if time.time() - start > timeout:
                break
            try:
                ev = json.loads(line)
            except json.JSONDecodeError:
                continue
            if ev.get("type") != "assistant":
                continue
            for block in ev.get("message", {}).get("content", []):
                if block.get("type") != "tool_use":
                    continue
                inp = block.get("input", {})
                if block.get("name") == "Skill":
                    skill = inp.get("skill") or inp.get("command") or ""
                elif block.get("name") == "Read" and str(inp.get("file_path", "")).endswith("SKILL.md"):
                    skill = Path(inp["file_path"]).parent.name
                if skill:
                    break
            if skill:
                break
    finally:
        proc.kill()
        proc.wait()
    return skill


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--eval-set", required=True)
    ap.add_argument("--runs", type=int, default=2)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--timeout", type=int, default=90)
    ap.add_argument("--model")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cases = json.loads(Path(a.eval_set).read_text(encoding="utf-8"))
    workdir = tempfile.mkdtemp(prefix="trigger-eval-")
    (Path(workdir) / ".claude").mkdir()
    jobs = [(i, r) for i in range(len(cases)) for r in range(a.runs)]
    with ThreadPoolExecutor(a.workers) as ex:
        got = list(ex.map(lambda j: (j, run_one(cases[j[0]]["query"], a.model, a.timeout, workdir)), jobs))
    results = []
    for i, c in enumerate(cases):
        runs = [s for (ci, _), s in got if ci == i]
        cls = [classify(s) for s in runs]
        ok = [t == c["expected"] and src in ("plugin", "") for t, src in cls]
        results.append({**c, "invoked": runs, "classified": cls, "pass_rate": sum(ok) / len(ok)})
    passed = sum(r["pass_rate"] == 1 for r in results)
    other_copy = sum(src == "other-copy" for r in results for _, src in r["classified"])
    summary = {"cases": len(results), "all_runs_pass": passed, "other_copy_invocations": other_copy,
               "model": a.model, "runs_per_query": a.runs}
    Path(a.out).write_text(json.dumps({"summary": summary, "results": results}, ensure_ascii=False, indent=2),
                           encoding="utf-8")
    print(json.dumps(summary))
    for r in results:
        if r["pass_rate"] < 1:
            print(f"FAIL {r['pass_rate']:.2f} expected={r['expected']} got={r['invoked']} :: {r['query'][:80]}")


if __name__ == "__main__":
    main()
