# CLAUDE.md

Repository of Claude skills and plugins. Content is mostly Portuguese (pt-BR, systemic-analysis in pt-PT); reply in the user's language.

## Layout
- `.claude-plugin/marketplace.json`: marketplace `loop-2027` listing both plugins (`/plugin marketplace add LOOPAPPdev/2027`).
- `plugins/systemic-analysis/`: plugin v1.1.0 with one skill, an example case and tests.
- `plugins/stuartmill-inep/`: plugin v2.1.0 with skills `stuartmill-inep` (default) and `enem-redacao-zero20` (only explicit ZERO-20 requests), plus 19 commands.
- `docs/fontes-originais/`: source documents for stuartmill. They're not loaded by the plugin.
- `anthropic-plugins/`: git submodule of `anthropics/claude-plugins-official`, the reference baseline. Don't edit it. After cloning, run `git submodule update --init`.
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
- `claude plugin validate .` and `claude plugin validate plugins/<plugin>`: the official manifest and marketplace check.
- `python3 -m unittest discover -s plugins/<plugin>/tests`: unit tests. CI (`.github/workflows/validate.yml`) runs these, `claude plugin validate` and `quick_validate.py`.
- `python3 -I evals/run_trigger_eval.py --eval-set evals/trigger_eval.json --runs 3 --model <id> --out <file>`: trigger and routing eval (calls `claude -p`; about 10 minutes).
- `python3 -I plugins/systemic-analysis/skills/systemic-analysis/scripts/validate_case.py <case.json> --strict`: validates a case.
- stuartmill data location: `--dir`/`--kb` if given, else `$ENEM_WORKSPACE`, else `./meu-enem/`, else the current dir. Don't hardcode `--dir series` in docs.

## Conventions (Anthropic baseline)
- Keep each SKILL.md under 2,000 words. Put details in `references/` (progressive disclosure).
- Descriptions say what the skill does and when to trigger it, with concrete trigger phrases. Keep them under 1,024 characters.
- Describe outcomes, not rigid rules. Avoid walls of MUST/NEVER/SEMPRE/NUNCA.
- In commands, reference files with `${CLAUDE_PLUGIN_ROOT}`; in skills, use `${CLAUDE_SKILL_DIR}`. Don't use placeholders or `find /`.
- Scripts use only the standard library. Run uploaded or third-party code with `python3 -I` from a scratch dir.

## Gotchas
- In stuartmill, SKILL.md and `references/` win over the `assets/enem-v2/` templates. Known conflicts between them are listed in `docs/AUDIT_REPORT.md`.
- `kb_ingest.py --check` exits 1 while any document is still pending. That's expected, not a crash.
