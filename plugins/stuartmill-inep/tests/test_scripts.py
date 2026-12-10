"""Testes dos scripts do plugin stuartmill-inep. Só biblioteca padrão.

Rodar da raiz do repositório:
    python3 -m unittest discover -s plugins/stuartmill-inep/tests -v

Cada script roda em subprocesso com `sys.executable -I`, dentro de uma pasta temporária,
para não gravar nada no repositório.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent
SKILL = PLUGIN / "skills" / "stuartmill-inep"
SERIES = SKILL / "scripts" / "series.py"
CHECK_STYLE = SKILL / "scripts" / "check_style.py"
KB_INGEST = SKILL / "scripts" / "kb_ingest.py"
DASHBOARD = PLUGIN / "skills" / "enem-redacao-zero20" / "scripts" / "dashboard.py"
SCAFFOLD = SKILL / "assets" / "enem-v2" / "scripts" / "scaffold.sh"


def run(args, cwd, env_extra=None, stdin=None, drop_env=("ENEM_WORKSPACE",)):
    env = {k: v for k, v in os.environ.items() if k not in drop_env}
    env.update(env_extra or {})
    return subprocess.run(args, cwd=cwd, env=env, input=stdin, capture_output=True,
                          text=True, encoding="utf-8", timeout=60)


def py(script, *args, cwd, **kw):
    return run([sys.executable, "-I", str(script), *args], cwd=cwd, **kw)


class TmpCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="stuartmill-test-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)


class SeriesTest(TmpCase):
    def add_red(self, data, c, *extra, cwd=None, **kw):
        return py(SERIES, *extra, "add-redacao", "--data", data, "--tema", "Tema teste",
                  "--modo", "a", "--c", c, cwd=cwd or self.tmp, **kw)

    def test_add_show_validate_mentor_with_dir(self):
        d = self.tmp / "dados"
        for data, c in (("2026-10-01", "120,120,120,120,120"),
                        ("2026-10-08", "160,160,120,160,120"),
                        ("2026-10-15", "200,200,160,200,160")):
            r = self.add_red(data, c, "--dir", str(d))
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("REGISTRO redacao.csv", r.stdout)
            self.assertIn(f"Pasta da série: {d.resolve()}", r.stdout)
        r = py(SERIES, "--dir", str(d), "add-simulado", "--data", "2026-10-02", "--id", "SIM01",
               "--area", "CH", "--n", "45", "--acertos", "28", "--erros", "H12:interpretacao,H5:conteudo",
               cwd=self.tmp)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Acerto 28/45 (62%)", r.stdout)
        self.assertTrue((d / "redacao.csv").exists() and (d / "simulado.csv").exists())

        r = py(SERIES, "--dir", str(d), "show", cwd=self.tmp)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("## redacao (3)", r.stdout)
        self.assertIn("## simulado (1)", r.stdout)

        r = py(SERIES, "--dir", str(d), "validate", cwd=self.tmp)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("OK: 4 registros válidos.", r.stdout)

        r = py(SERIES, "--dir", str(d), "mentor", "--hoje", "2026-10-20", cwd=self.tmp)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("CARTÃO MENTOR — 2026-10-20", r.stdout)
        self.assertIn("Redação em alta", r.stdout)  # 600 -> 720 -> 920: duas altas acima de 40
        self.assertIn(f"Pasta da série: {d.resolve()}", r.stdout)
        self.assertFalse((self.tmp / "series").exists(), "--dir explícito não deve criar ./series")

    def test_mentor_empty(self):
        r = py(SERIES, "--dir", str(self.tmp / "vazio"), "mentor", cwd=self.tmp)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Sem registros", r.stdout)

    def test_invalid_competency_step_rejected(self):
        for bad in ("150,120,120,120,120", "220,120,120,120,120", "120,120,120,120", "a,b,c,d,e"):
            r = self.add_red("2026-10-01", bad, "--dir", str(self.tmp / "s"))
            self.assertEqual(r.returncode, 2, (bad, r.stdout, r.stderr))
            self.assertIn("ERRO", r.stderr)
        self.assertFalse((self.tmp / "s" / "redacao.csv").exists())

    def test_invalid_simulado_rejected(self):
        base = ["--dir", str(self.tmp / "s"), "add-simulado", "--data", "2026-10-01", "--id", "S1", "--n", "45"]
        for extra in (["--area", "XX", "--acertos", "10"],
                      ["--area", "CH", "--acertos", "46"],
                      ["--area", "CH", "--acertos", "44", "--erros", "H1:outro,H2:outro"],
                      ["--area", "CH", "--acertos", "10", "--erros", "H31:outro"]):
            r = py(SERIES, *base, *extra, cwd=self.tmp)
            self.assertEqual(r.returncode, 2, (extra, r.stdout, r.stderr))

    def test_enem_workspace_env(self):
        ws = self.tmp / "ws"
        r = self.add_red("2026-10-01", "120,120,120,120,120", env_extra={"ENEM_WORKSPACE": str(ws)})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((ws / "series" / "redacao.csv").exists())
        self.assertIn(str((ws / "series").resolve()), r.stdout)
        self.assertFalse((self.tmp / "series").exists())

    def test_dir_beats_env(self):
        d = self.tmp / "explicito"
        r = self.add_red("2026-10-01", "120,120,120,120,120", "--dir", str(d),
                         env_extra={"ENEM_WORKSPACE": str(self.tmp / "ws")})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((d / "redacao.csv").exists())
        self.assertFalse((self.tmp / "ws").exists())

    def test_meu_enem_fallback(self):
        (self.tmp / "meu-enem").mkdir()
        r = self.add_red("2026-10-01", "120,120,120,120,120")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((self.tmp / "meu-enem" / "series" / "redacao.csv").exists())
        self.assertFalse((self.tmp / "series").exists())

    def test_legacy_fallback(self):
        r = self.add_red("2026-10-01", "120,120,120,120,120")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((self.tmp / "series" / "redacao.csv").exists())

    def red_v2(self, d, data, c, *opts):
        return py(SERIES, "--dir", str(d), "add-redacao", "--data", data, "--tema", "T",
                  "--c", c, *opts, cwd=self.tmp)

    def test_ano_faixas_c1b_recorded(self):
        d = self.tmp / "s"
        r = self.red_v2(d, "2026-12-01", "160,160,120,160,120", "--ano", "2025", "--c1b", "200",
                        "--faixas", "120-200,120-200,80-160,120-200,80-160")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("faixa 630–810", r.stdout)  # 720 ± 90 (raiz da soma dos quadrados)
        lines = (d / "redacao.csv").read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[0], "data,tema,ano,modo_c1,c1,c2,c3,c4,c5,total,margem,faixas,c1_b,notas")
        self.assertIn(",2025,a,", lines[1])
        self.assertIn("120-200;120-200;80-160;120-200;80-160,200,", lines[1])
        # sem --faixas: valor central ± margem, limitado a 0–200; sem --ano: ano de --data
        r = self.red_v2(d, "2026-12-08", "200,160,160,160,0", "--margem", "40")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn(",2026,a,", r.stdout)
        self.assertIn("160-200;120-200;120-200;120-200;0-40", r.stdout)
        self.assertEqual(py(SERIES, "--dir", str(d), "validate", cwd=self.tmp).returncode, 0)
        m = py(SERIES, "--dir", str(d), "mentor", cwd=self.tmp)
        self.assertIn("Faixa do último texto:", m.stdout)
        self.assertIn("C1 (a) − C1 (b)", m.stdout)

    def test_invalid_faixas_rejected(self):
        d = self.tmp / "s"
        for opts in (["--faixas", "200-200,120-160,120-160,120-160,80-120"],  # não contém o central
                     ["--faixas", "120-160,120-160"],                          # só duas
                     ["--faixas", "130-170,120-160,120-160,120-160,80-120"],   # não múltiplo de 20
                     ["--c1b", "150"], ["--ano", "1990"]):
            r = self.red_v2(d, "2026-12-01", "160,160,160,160,120", *opts)
            self.assertNotEqual(r.returncode, 0, opts)

    def test_v1_series_migrated(self):
        d = self.tmp / "s"
        d.mkdir()
        (d / "redacao.csv").write_text(
            "data,tema,modo_c1,c1,c2,c3,c4,c5,total,margem,notas\n"
            "2026-11-01,Antigo,a,120,120,120,120,120,600,40,\n", encoding="utf-8")
        self.assertEqual(py(SERIES, "--dir", str(d), "validate", cwd=self.tmp).returncode, 0)
        r = self.red_v2(d, "2026-12-01", "160,160,160,160,120")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Série migrada", r.stdout)
        lines = (d / "redacao.csv").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(lines), 3)
        self.assertTrue(lines[0].startswith("data,tema,ano,"))
        self.assertEqual(lines[1], "2026-11-01,Antigo,,a,120,120,120,120,120,600,40,,,")
        self.assertEqual(py(SERIES, "--dir", str(d), "validate", cwd=self.tmp).returncode, 0)


class CheckStyleTest(TmpCase):
    def test_pass(self):
        f = self.tmp / "ok.md"
        f.write_text("# Título\n\nFrase curta e clara.\n\n- Item curto.\n", encoding="utf-8")
        r = py(CHECK_STYLE, str(f), cwd=self.tmp)
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("RESULTADO: aprovado", r.stdout)

    def test_fail_long_sentence(self):
        long = " ".join(["palavra"] * 13) + "."
        r = py(CHECK_STYLE, "-", cwd=self.tmp, stdin=long + "\n")
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("frase com 13 palavras", r.stdout)
        self.assertIn("RESULTADO: reprovado", r.stdout)

    def test_fail_long_paragraph_and_exemptions(self):
        par = "\n".join(["Uma frase com seis palavras aqui."] * 11)  # 66 palavras num parágrafo
        quote = "> " + " ".join(["citado"] * 30)
        r = py(CHECK_STYLE, "-", cwd=self.tmp, stdin=quote + "\n\n" + par + "\n")
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("parágrafo com 66 palavras", r.stdout)
        self.assertNotIn("frase com 30", r.stdout)

    def test_relaxed_limits(self):
        long = " ".join(["palavra"] * 15) + "."
        r = py(CHECK_STYLE, "-", "--max-frase", "20", "--max-par", "90", cwd=self.tmp, stdin=long + "\n")
        self.assertEqual(r.returncode, 0, r.stdout)


class DashboardTest(TmpCase):
    TEXT = ("O Brasil enfrenta desafios. A saúde pública, no entanto, avança - devagar.\n"
            "Por isso, o Estado deve agir; fizeram-se planos: \"metas\" claras!\n")

    def test_counts_json(self):
        import json
        f = self.tmp / "red.txt"
        f.write_text(self.TEXT, encoding="utf-8")
        r = py(DASHBOARD, str(f), "--json", cwd=self.tmp)
        self.assertEqual(r.returncode, 0, r.stderr)
        rows = {x["indicador"]: x["valor"] for x in json.loads(r.stdout)["rows"]}
        self.assertEqual(rows["Palavras"], 21)  # fizeram-se = 1 palavra
        self.assertEqual(rows["Parágrafos"], 2)
        self.assertEqual(rows["Frases (períodos por pontuação final)"], 3)
        self.assertEqual(rows["Pontuação: virgulas"], 3)
        self.assertEqual(rows["Pontuação: ponto_e_virgula"], 1)
        self.assertEqual(rows["Pontuação: dois_pontos"], 1)
        self.assertEqual(rows["Pontuação: hifen_espacado_como_travessao"], 1)
        self.assertEqual(rows["Pontuação: aspas_pares"], 1)
        self.assertEqual(rows["Pontuação: exclamacoes"], 1)

    def test_markdown_stdin_and_usage(self):
        r = py(DASHBOARD, "-", cwd=self.tmp, stdin=self.TEXT)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("| Palavras | 21 |", r.stdout)
        r = py(DASHBOARD, cwd=self.tmp)
        self.assertEqual(r.returncode, 1)


class KbIngestTest(TmpCase):
    def test_list_and_check_pending(self):
        kb = self.tmp / "kb"
        r = py(KB_INGEST, "--kb", str(kb), "--list", cwd=self.tmp)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("INEP-CARTILHA-RED-2026", r.stdout)
        self.assertIn("não ingerido", r.stdout)
        self.assertIn("Pendentes:", r.stdout)
        r = py(KB_INGEST, "--kb", str(kb), "--check", cwd=self.tmp)
        self.assertEqual(r.returncode, 1, r.stdout)

    def test_local_ingest_writes_manifest(self):
        kb = self.tmp / "kb"
        pdf = self.tmp / "fake.pdf"
        pdf.write_bytes(b"%PDF-1.4\n% teste\n")
        r = py(KB_INGEST, "--kb", str(kb), "--id", "INEP-CARTILHA-RED-2026", "--local", str(pdf), cwd=self.tmp)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        man = (kb / "MANIFEST.yaml").read_text(encoding="utf-8")
        self.assertIn("- document_id: INEP-CARTILHA-RED-2026", man)
        self.assertRegex(man, r"sha256: [0-9a-f]{64}")
        r = py(KB_INGEST, "--kb", str(kb), "--list", cwd=self.tmp)
        self.assertRegex(r.stdout, r"INEP-CARTILHA-RED-2026\s+N2\s+ingerido")

    def test_kb_env_default(self):
        ws = self.tmp / "ws"
        r = py(KB_INGEST, "--list", cwd=self.tmp, env_extra={"ENEM_WORKSPACE": str(ws)})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn(f"KB: {(ws / 'kb').resolve()}", r.stdout)


@unittest.skipUnless(shutil.which("bash"), "bash ausente")
class ScaffoldTest(TmpCase):
    def test_scaffold_and_check_instructions(self):
        dest = self.tmp / "meu-enem"
        r = run(["bash", str(SCAFFOLD), str(dest)], cwd=self.tmp)
        self.assertEqual(r.returncode, 0, r.stderr)
        for rel in ("CLAUDE.md", ".claude/rules/redacao.md", ".claude/rules/simulado.md",
                    "kb/README.md", "kb/MANIFEST.yaml", "docs/D_system_prompt.md", "docs/LEIAME.md",
                    "scripts/scaffold.sh", "scripts/check_instructions.sh",
                    "essays/.gitkeep", "simulados/.gitkeep", "reports/.gitkeep", "series/.gitkeep"):
            self.assertTrue((dest / rel).is_file(), rel)
        r = run(["bash", str(dest / "scripts" / "check_instructions.sh"), str(dest),
                 str(dest / "docs" / "D_system_prompt.md")], cwd=self.tmp)
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("RESULTADO: aprovado", r.stdout)

        # Sem --dir, series.py rodando ao lado do workspace grava em ./meu-enem/series.
        r = py(SERIES, "add-redacao", "--data", "2026-10-01", "--tema", "T", "--c", "120,120,120,120,120",
               cwd=self.tmp)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((dest / "series" / "redacao.csv").exists())

    def test_scaffold_refuses_existing(self):
        dest = self.tmp / "ws"
        dest.mkdir()
        (dest / "CLAUDE.md").write_text("x", encoding="utf-8")
        r = run(["bash", str(SCAFFOLD), str(dest)], cwd=self.tmp)
        self.assertEqual(r.returncode, 1)
        self.assertEqual((dest / "CLAUDE.md").read_text(encoding="utf-8"), "x")

    def test_check_instructions_detects_missing_invariant(self):
        dest = self.tmp / "ws"
        run(["bash", str(SCAFFOLD), str(dest)], cwd=self.tmp)
        d = dest / "docs" / "D_system_prompt.md"
        d.write_text(d.read_text(encoding="utf-8").replace("INV-07 ", "INV-XX "), encoding="utf-8")
        r = run(["bash", str(dest / "scripts" / "check_instructions.sh"), str(dest), str(d)], cwd=self.tmp)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("INV-07 ausente no system prompt", r.stdout)


if __name__ == "__main__":
    unittest.main()
