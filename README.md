# 2027: skills and plugins

| Folder | Content |
|---|---|
| `skills/systemic-analysis/` | Skill for systems-thinking analysis: iceberg model, causal loop diagram (CLD) loops, archetypes, leverage points and roadmap. Includes a `case.json` schema and scripts to create, validate and render a case. |
| `plugins/stuartmill-inep/` | Plugin v2.0.0, an ENEM agent. Skills `stuartmill-inep` and `enem-redacao-zero20`; commands `iniciar`, `registrar`, `mentor`, `ingerir` and `zero20`. |
| `anthropic-plugins/` | Read-only copy of [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official), used as the quality baseline (see `UPSTREAM.txt`). |
| `docs/AUDIT_REPORT.md` | Health and quality audit of the three skills, with the correction plan. |
| `CLAUDE.md`, `.claude/settings.json` | Point Claude Code at Anthropic's `plugin-dev`, `skill-creator` and `claude-md-management` for all skill and plugin work. |

## Quick start

To load the plugin locally:

```bash
claude --plugin-dir ./plugins/stuartmill-inep
```

When you open this repo, Claude Code offers to install the official marketplace and enable the three Anthropic plugins listed in `.claude/settings.json`.

## Validating a skill

Run these from the repo root:

```bash
(cd anthropic-plugins/plugins/skill-creator/skills/skill-creator/scripts && python3 quick_validate.py ../../../../../../skills/systemic-analysis)
```

```bash
bun anthropic-plugins/.github/scripts/validate-frontmatter.ts plugins/stuartmill-inep
```
