#!/usr/bin/env python3
"""With-skill vs without-skill benchmark, in the layout skill-creator's aggregate_benchmark.py reads.

  <workspace>/iteration-N/eval-<id>/{with_skill,without_skill}/run-K/{outputs/,grading.json,timing.json}

with_skill   : `claude -p` with this repo's plugins loaded; the prompt names the skill to use
               (triggering is measured separately by run_trigger_eval.py).
without_skill: `claude -p --disable-slash-commands` (no skills, no plugins).

Usage:
  python3 -I evals/benchmark/run_benchmark.py --workspace <dir> --model <id> [--runs 1] [--workers 6] [--only id,id]
Then, from the skill-creator scripts parent folder:
  python3 -m scripts.aggregate_benchmark <workspace>/iteration-1 --skill-name <name>
"""
import argparse
import fnmatch
import json
import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
PLUGINS = [REPO / "plugins" / "stuartmill-inep", REPO / "plugins" / "systemic-analysis"]
VALIDATE = REPO / "plugins/systemic-analysis/skills/systemic-analysis/scripts/validate_case.py"
CHECK_STYLE = REPO / "plugins/stuartmill-inep/skills/stuartmill-inep/scripts/check_style.py"
TOOLS = "Skill Read Write Edit Bash Glob Grep"
TEXT_SUFFIXES = {".md", ".txt", ".json", ".csv", ".mmd", ".html", ".py", ".yaml", ".yml"}


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def clean_env():
    return {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}


def run_claude(prompt, cwd, with_skill, model, timeout, disallow=""):
    cmd = ["claude", "-p", prompt, "--output-format", "stream-json", "--verbose", "--model", model,
           "--permission-mode", "acceptEdits", "--allowedTools", TOOLS]
    if with_skill:
        for p in PLUGINS:
            cmd += ["--plugin-dir", str(p)]
    else:
        cmd += ["--disable-slash-commands"]
        if disallow:
            cmd += ["--disallowedTools", disallow]
    t0 = time.time()
    try:
        proc = subprocess.run(cmd, cwd=cwd, env=clean_env(), capture_output=True, text=True,
                              encoding="utf-8", timeout=timeout)
        out, timed_out = proc.stdout, False
    except subprocess.TimeoutExpired as e:
        out, timed_out = (e.stdout or b"").decode("utf-8", "replace") if isinstance(e.stdout, bytes) else (e.stdout or ""), True
    elapsed = time.time() - t0
    result, tools, skills, usage, duration_ms = "", {}, [], {}, None
    for line in out.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "assistant":
            for b in ev.get("message", {}).get("content", []):
                if b.get("type") == "tool_use":
                    tools[b["name"]] = tools.get(b["name"], 0) + 1
                    if b["name"] == "Skill":
                        skills.append(b.get("input", {}).get("skill", ""))
        elif ev.get("type") == "result":
            result = ev.get("result", "") or ""
            usage = ev.get("usage", {}) or {}
            duration_ms = ev.get("duration_ms")
    tokens = sum(int(usage.get(k, 0) or 0) for k in
                 ("input_tokens", "output_tokens", "cache_creation_input_tokens"))
    return {"response": result, "tools": tools, "skills": skills, "tokens": tokens,
            "duration_s": round((duration_ms or elapsed * 1000) / 1000, 1), "timed_out": timed_out,
            "transcript": out}


def output_text(cwd, fixtures):
    """Response is passed separately; this gathers text files the run wrote."""
    parts = []
    for p in sorted(Path(cwd).rglob("*")):
        if p.is_file() and p.suffix.lower() in TEXT_SUFFIXES and p.name not in fixtures and p.name != "response.md":
            try:
                parts.append(f"\n\n=== FILE {p.relative_to(cwd)} ===\n{p.read_text(encoding='utf-8')[:20000]}")
            except (UnicodeDecodeError, OSError):
                pass
    return "".join(parts)


def sh(cmd, cwd):
    p = subprocess.run(["bash", "-c", cmd], cwd=cwd, capture_output=True, text=True, timeout=120,
                       env={**clean_env(), "PYTHONDONTWRITEBYTECODE": "1"})
    return p.returncode, (p.stdout + p.stderr).strip()[-300:]


def grade_programmatic(a, response, files_text, cwd):
    full = response + files_text
    t = a["type"]
    flags = re.I | re.S if a.get("dotall") else re.I
    if t == "regex":
        m = re.search(a["pattern"], full, flags)
        return bool(m), f"match: {m.group(0)[:100]!r}" if m else "no match"
    if t == "regex_not":
        m = re.search(a["pattern"], full, flags)
        return not m, f"found: {m.group(0)[:100]!r}" if m else "not found (good)"
    if t == "regex_all":
        miss = [p for p in a["patterns"] if not re.search(p, full, flags)]
        return not miss, "missing: " + ", ".join(miss) if miss else "all present"
    if t == "file_exists":
        hits = [str(p.relative_to(cwd)) for p in Path(cwd).glob(a["glob"]) if p.is_file()]
        return bool(hits), f"found {hits[:3]}" if hits else "no file"
    if t == "file_regex":
        for p in Path(cwd).glob(a["glob"]):
            if p.is_file() and re.search(a["pattern"], p.read_text(encoding="utf-8", errors="replace"), flags):
                return True, f"match in {p.relative_to(cwd)}"
        return False, "no matching file"
    if t == "cmd":
        rc, out = sh(a["command"].replace("{validate}", str(VALIDATE)), cwd)
        return rc == 0, f"rc={rc} {out[-160:]}"
    if t == "style":
        tmp = Path(cwd) / "response.md"
        tmp.write_text(response, encoding="utf-8")
        rc, out = sh(f"python3 -I {CHECK_STYLE} response.md", cwd)
        return rc == 0, f"rc={rc} {out[-160:]}"
    raise ValueError(t)


def grade_llm(items, prompt, response, files_text, fixture_text, model):
    if not items:
        return []
    listing = "\n".join(f"{i + 1}. {a['text']}" for i, a in enumerate(items))
    p = (f"You grade an AI assistant's output against assertions. Be strict and evidence-based: pass an assertion only "
         f"if the output clearly satisfies it.\n\nTASK GIVEN TO THE ASSISTANT:\n{prompt}\n\n"
         + (f"INPUT FILE essay.txt:\n{fixture_text}\n\n" if fixture_text else "")
         + f"ASSISTANT'S FINAL RESPONSE:\n{response[:18000]}\n{files_text[:8000]}\n\nASSERTIONS:\n{listing}\n\n"
         'Reply with ONLY this JSON: {"results":[{"n":1,"passed":true,"evidence":"one short sentence quoting the output"}]}')
    out = subprocess.run(["claude", "-p", p, "--disable-slash-commands", "--model", model, "--output-format", "json"],
                         capture_output=True, text=True, encoding="utf-8", timeout=300, env=clean_env(),
                         cwd=str(HERE)).stdout
    try:
        text = json.loads(out).get("result", "")
        data = json.loads(text[text.index("{"): text.rindex("}") + 1])
        by_n = {r["n"]: r for r in data["results"]}
        return [(bool(by_n[i + 1]["passed"]), "LLM: " + str(by_n[i + 1].get("evidence", ""))[:200]) for i in range(len(items))]
    except Exception as e:  # grader failure must be visible, never a silent pass
        return [(False, f"grader error: {e}") for _ in items]


def run_one(case, config, k, iteration, model, timeout):
    run_dir = iteration / f"eval-{case['id']}" / config / f"run-{k}"
    cwd = run_dir / "outputs"
    cwd.mkdir(parents=True, exist_ok=True)
    fixture_text = ""
    for f in case["fixtures"]:
        shutil.copy(HERE / "fixtures" / f, cwd / f)
        fixture_text = (HERE / "fixtures" / f).read_text(encoding="utf-8")
    with_skill = config == "with_skill"
    prompt = (f"Use a skill `{case['skill']}` nesta tarefa.\n\n" if with_skill else "") + case["prompt"]
    t_start = now()
    r = run_claude(prompt, str(cwd), with_skill, model, timeout, case.get("baseline_disallow", ""))
    t_end = now()
    (run_dir / "transcript.jsonl").write_text(r["transcript"], encoding="utf-8")
    (cwd / "response.md").write_text(r["response"], encoding="utf-8")
    files_text = output_text(cwd, set(case["fixtures"]))
    g0 = time.time()
    results = [None] * len(case["assertions"])
    llm_idx = [i for i, a in enumerate(case["assertions"]) if a["type"] == "llm"]
    for i, a in enumerate(case["assertions"]):
        if a["type"] != "llm":
            results[i] = grade_programmatic(a, r["response"], files_text, str(cwd))
    for i, res in zip(llm_idx, grade_llm([case["assertions"][i] for i in llm_idx], case["prompt"],
                                          r["response"], files_text, fixture_text, model)):
        results[i] = res
    exp = [{"text": a["text"], "passed": ok, "evidence": ev} for a, (ok, ev) in zip(case["assertions"], results)]
    passed = sum(e["passed"] for e in exp)
    grading = {
        "expectations": exp,
        "summary": {"passed": passed, "failed": len(exp) - passed, "total": len(exp),
                    "pass_rate": round(passed / len(exp), 2)},
        "execution_metrics": {"tool_calls": r["tools"], "total_tool_calls": sum(r["tools"].values()),
                              "output_chars": len(r["response"]), "skills_invoked": r["skills"],
                              "timed_out": r["timed_out"]},
        "timing": {"executor_duration_seconds": r["duration_s"], "grader_duration_seconds": round(time.time() - g0, 1),
                   "total_duration_seconds": r["duration_s"]},
    }
    (run_dir / "grading.json").write_text(json.dumps(grading, ensure_ascii=False, indent=2), encoding="utf-8")
    (run_dir / "timing.json").write_text(json.dumps({
        "total_tokens": r["tokens"], "duration_ms": int(r["duration_s"] * 1000),
        "total_duration_seconds": r["duration_s"], "executor_start": t_start, "executor_end": t_end}, indent=2),
        encoding="utf-8")
    meta = iteration / f"eval-{case['id']}" / "eval_metadata.json"
    meta.write_text(json.dumps({"eval_id": case["id"], "eval_name": case["id"], "prompt": case["prompt"],
                                "assertions": [a["text"] for a in case["assertions"]]}, ensure_ascii=False, indent=2),
                    encoding="utf-8")
    print(f"{case['id']:22} {config:13} run-{k}: {passed}/{len(exp)}  {r['duration_s']}s  skills={r['skills']}", flush=True)
    return case["id"], config


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workspace", required=True)
    ap.add_argument("--iteration", default="iteration-1")
    ap.add_argument("--model", required=True)
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    cases = json.loads((HERE / "evals.json").read_text(encoding="utf-8"))["evals"]
    if a.only:
        cases = [c for c in cases if c["id"] in a.only.split(",")]
    iteration = Path(a.workspace) / a.iteration
    jobs = [(c, cfg, k) for c in cases for cfg in ("with_skill", "without_skill") for k in range(1, a.runs + 1)]
    with ThreadPoolExecutor(a.workers) as ex:
        list(ex.map(lambda j: run_one(j[0], j[1], j[2], iteration, a.model, a.timeout), jobs))


if __name__ == "__main__":
    main()
