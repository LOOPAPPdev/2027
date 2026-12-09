# CLAUDE.md

Repository of Claude skills and plugins. Content is mostly Portuguese (pt-BR, systemic-analysis in pt-PT); reply in the user's language.

## Layout
- `skills/systemic-analysis/`: standalone skill (no plugin manifest yet).
- `plugins/stuartmill-inep/`: plugin v2.0.0 with skills `stuartmill-inep` and `enem-redacao-zero20` and 5 commands.
- `anthropic-plugins/`: read-only copy of `anthropics/claude-plugins-official` (commit in `UPSTREAM.txt`). It's the reference baseline; don't edit it. To refresh it, re-clone it instead.
- `docs/AUDIT_REPORT.md`: latest health audit and correction plan.

## Use Anthropic's plugins for all skill and plugin work
`.claude/settings.json` enables them from the official marketplace.
- Create or restructure plugins with `plugin-dev` (`/plugin-dev:create-plugin` and its `plugin-structure`, `skill-development`, `command-development`, `hook-development`, `agent-development` and `mcp-integration` skills).
- Create skills, improve them and test their triggering with `skill-creator`.
- After any change to a skill or plugin, run the `plugin-dev` agents `skill-reviewer` and `plugin-validator`.
- Maintain this file with `claude-md-management`.
- If a plugin isn't loaded, read its files under `anthropic-plugins/plugins/<name>/` and follow them.

## Checks (run from the repo root)
- `python3 anthropic-plugins/plugins/skill-creator/skills/skill-creator/scripts/quick_validate.py <skill-dir>`: validates a skill's frontmatter. Run it from inside its `scripts/` dir.
- `bun anthropic-plugins/.github/scripts/validate-frontmatter.ts plugins/<plugin>`: the official CI check for plugin frontmatter.
- `python3 -I skills/systemic-analysis/scripts/validate_case.py case.json --strict`: validates a systemic-analysis case.
- `python3 -I plugins/stuartmill-inep/skills/stuartmill-inep/scripts/series.py --dir <tmp> mentor`: smoke test. Without `--dir`, series.py writes `./series/` into the current dir.

## Conventions (Anthropic baseline)
- Keep each SKILL.md under 2,000 words. Put details in `references/` (progressive disclosure).
- Descriptions say what the skill does and when to trigger it, with concrete trigger phrases. Keep them under 1,024 characters.
- Describe outcomes, not rigid rules. Avoid walls of MUST/NEVER/SEMPRE/NUNCA.
- In commands, reference files with `${CLAUDE_PLUGIN_ROOT}`; in skills, use `${CLAUDE_SKILL_DIR}`. Don't use placeholders or `find /`.
- Scripts use only the standard library. Run uploaded or third-party code with `python3 -I` from a scratch dir.

## Gotchas
- `docs/fontes-originais/` filenames contain spaces. Quote them, or use `find -print0`.
- `kb_ingest.py --check` exits 1 while any document is still pending. That's expected, not a crash.
