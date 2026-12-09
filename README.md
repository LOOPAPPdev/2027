# 2027: skills and plugins

| Folder | Content |
|---|---|
| `plugins/systemic-analysis/` | Skill for systems-thinking analysis: iceberg model, causal loop diagram (CLD) loops, archetypes, leverage points and roadmap. Includes a `case.json` schema, scripts to create, validate and render a case, an example and tests. |
| `plugins/stuartmill-inep/` | Plugin v2.1.0, an ENEM agent. Skills `stuartmill-inep` and `enem-redacao-zero20`, 19 commands, tests. |
| `anthropic-plugins/` | Git submodule of [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official), used as the quality baseline. |
| `.claude-plugin/marketplace.json`, `.github/workflows/validate.yml` | Marketplace for both plugins; CI that runs Anthropic's validators and the unit tests. |
| `docs/fontes-originais/` | Source documents behind stuartmill-inep. |
| `docs/AUDIT_REPORT.md` | Health and quality audit of the three skills, with the correction plan. |
| `CLAUDE.md`, `.claude/settings.json` | Point Claude Code at Anthropic's `plugin-dev`, `skill-creator` and `claude-md-management` for all skill and plugin work. |

## Quick start

To install both plugins in Claude Code:

```
/plugin marketplace add LOOPAPPdev/2027
/plugin install stuartmill-inep@loop-2027
/plugin install systemic-analysis@loop-2027
```

To load one plugin locally from a clone:

```bash
claude --plugin-dir ./plugins/stuartmill-inep
```

After cloning, fetch the Anthropic baseline:

```bash
git submodule update --init
```

When you open this repo, Claude Code offers to install the official marketplace and enable the three Anthropic plugins listed in `.claude/settings.json`.

## Validating a skill

Run these from the repo root:

```bash
(cd anthropic-plugins/plugins/skill-creator/skills/skill-creator/scripts && python3 quick_validate.py ../../../../../../plugins/systemic-analysis/skills/systemic-analysis)
```

```bash
claude plugin validate plugins/stuartmill-inep
```

```bash
python3 -m unittest discover -s plugins/stuartmill-inep/tests
```
