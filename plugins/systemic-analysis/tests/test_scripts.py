"""Testes dos scripts da skill systemic-analysis (só biblioteca padrão).

Executar a partir da raiz do repositório:
    python3 -m unittest discover -s plugins/systemic-analysis/tests -v
"""
import copy
import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / 'skills' / 'systemic-analysis'
SCRIPTS = SKILL / 'scripts'
EXAMPLE = SKILL / 'examples' / 'complete-case.json'
sys.path.insert(0, str(SCRIPTS))

import new_case  # noqa: E402
import render_mermaid  # noqa: E402
import validate_case  # noqa: E402


def load_example():
    return json.loads(EXAMPLE.read_text(encoding='utf-8'))


class NewCaseTest(unittest.TestCase):
    def test_draft_passes_non_strict_and_fails_strict(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'case.json'
            with redirect_stdout(io.StringIO()):
                self.assertEqual(new_case.main(['--id', 'CASE-001', '--name', 'Escola',
                                                '--problem', 'Abandono', '--objective', 'Reduzir',
                                                '--output', str(out)]), 0)
            case = json.loads(out.read_text(encoding='utf-8'))
        self.assertEqual(case['status'], 'draft')
        errors, _ = validate_case.validate(case)
        self.assertEqual(errors, [])
        errors, _ = validate_case.validate(case, strict=True)
        self.assertTrue(errors)


class ExampleTest(unittest.TestCase):
    def test_example_passes_strict(self):
        errors, _ = validate_case.validate(load_example(), strict=True)
        self.assertEqual(errors, [])

    def test_example_passes_strict_via_cli(self):
        result = subprocess.run([sys.executable, '-I', str(SCRIPTS / 'validate_case.py'),
                                 str(EXAMPLE), '--strict'], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('PASS', result.stdout)

    def test_example_has_reinforcing_and_balancing_loops(self):
        kinds = {loop['classification'] for loop in load_example()['loops']}
        self.assertTrue({'reinforcing', 'balancing'} <= kinds)


class SemanticChecksTest(unittest.TestCase):
    def test_misclassified_loop_is_error(self):
        case = load_example()
        loop = next(l for l in case['loops'] if l['classification'] == 'balancing')
        loop['classification'] = 'reinforcing'
        errors, _ = validate_case.validate(case, strict=True)
        self.assertTrue(any(loop['id'] in e and 'esperado balancing' in e for e in errors), errors)

    def test_supported_link_without_verified_evidence_is_error(self):
        case = load_example()
        case['links'][2]['status'] = 'supported'
        errors, _ = validate_case.validate(case)
        self.assertTrue(any('supported sem evidência verificada' in e for e in errors), errors)

    def test_verified_assumption_is_error(self):
        case = load_example()
        ev = next(e for e in case['evidence'] if e['kind'] == 'assumption')
        ev['status'], ev['source'] = 'verified', 'x'
        errors, _ = validate_case.validate(case)
        self.assertTrue(any(ev['id'] in e for e in errors), errors)


class SchemaTest(unittest.TestCase):
    def test_extra_property_is_error(self):
        case = load_example()
        case['links'][0]['confidence'] = 0.9
        errors, _ = validate_case.validate(case)
        self.assertTrue(any(e.startswith('schema:') and 'confidence' in e for e in errors), errors)

    def test_extra_property_is_error_without_jsonschema(self):
        case = load_example()
        case['unexpected'] = True
        saved = validate_case.jsonschema
        validate_case.jsonschema = None
        try:
            errors, warnings = validate_case.validate(case)
            ok_errors, ok_warnings = validate_case.validate(load_example(), strict=True)
        finally:
            validate_case.jsonschema = saved
        self.assertTrue(any('unexpected' in e for e in errors), errors)
        self.assertEqual(ok_errors, [])
        self.assertEqual(sum('jsonschema' in w for w in ok_warnings), 1)

    def test_schema_is_loaded_from_skill(self):
        self.assertTrue(validate_case.SCHEMA_PATH.is_file())
        self.assertEqual(validate_case.load_schema()['type'], 'object')


class RenderMermaidTest(unittest.TestCase):
    def test_renders_flowchart(self):
        case = load_example()
        text = render_mermaid.render(case)
        self.assertTrue(text.startswith('flowchart LR'))
        self.assertEqual(text.count('-->'), len(case['links']))

    def test_unknown_variable_raises(self):
        case = copy.deepcopy(load_example())
        case['links'][0]['target'] = 'V99'
        with self.assertRaises(ValueError):
            render_mermaid.render(case)


if __name__ == '__main__':
    unittest.main()
