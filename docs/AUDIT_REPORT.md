# Health and quality audit of the skills (2026-12-09)

**Baseline used:** Anthropic's `plugin-dev` guidance (the `skill-development` and `plugin-structure` skills and the `skill-reviewer` agent's checklist), `skill-creator`, and the official repository's CI checks (`validate-frontmatter.ts`). I also applied the 2027 practices from the notes you uploaded: progressive disclosure, describing outcomes rather than rigid rules, and a minimal CLAUDE.md.

**Scope:** `skills/systemic-analysis`, `plugins/stuartmill-inep` (skills `stuartmill-inep` and `enem-redacao-zero20`, plus 5 commands).

## 1. What was run

| Check | systemic-analysis | stuartmill-inep | enem-redacao-zero20 |
|---|---|---|---|
| `quick_validate.py` (skill-creator) | PASS | PASS | PASS |
| `validate-frontmatter.ts` (Anthropic CI) | n/a: the skill isn't inside a plugin | PASS (7 files, 0 errors) | PASS |
| SKILL.md size (target ≤ 2,000 words) | 763 words, 60 lines | 1,222 words, 97 lines | 1,154 words, 96 lines |
| Description length (limit 1,024 characters) | 561 | 888 (close to the limit) | 405 |
| Scripts run end to end | `new_case`, `validate_case` (normal and `--strict`) and `render_mermaid` all ran and gave the expected results | `series.py` (add, mentor), `check_style.py`, `kb_ingest.py` (`--list`, `--check`), `scaffold.sh` and `check_instructions.sh` all ran and gave the expected results | `dashboard.py` ran and gave the expected results |
| Generated `case.json` checked against the JSON schema with `jsonschema` | 0 errors | n/a | n/a |
| `plugin.json` | n/a (none exists) | Valid JSON. Has name, version, description, author and keywords | n/a |

No script crashed. Every failure seen was a deliberate check firing: `--strict` on a draft case, and `kb_ingest --check` while documents are pending.

## 2. Findings

Severity: **H** = breaks or misleads the user, **M** = architecture or maintenance risk, **L** = style.

### systemic-analysis

| # | Sev | Finding | Where |
|---|---|---|---|
| S1 | H | Claude Code can't install or discover the skill here. It has no plugin manifest and isn't under `.claude/skills/` or inside any plugin. | `skills/systemic-analysis/` |
| S2 | M | Precondition 1 points to an "agent repository" (`AGENTS.md`, `docs/workflow.md`) that doesn't exist, so the first step always takes a dead branch. | SKILL.md:16 |
| S3 | M | Script calls use bare relative paths (`python scripts/...`). They break when the working directory isn't the skill folder. Use `python3 ${CLAUDE_SKILL_DIR}/scripts/...`. | SKILL.md:18,43,44 |
| S4 | M | `validate_case.py` repeats the schema's rules in hand-written code instead of loading `case.schema.json`, so the two can drift apart. | `scripts/validate_case.py` |
| S5 | M | `agent-rules.md` holds 13 MUST rules and still uses the old `docs/` paths. That is rule-heavy wording, which Anthropic advises against, and the paths are inconsistent. | `references/agent-rules.md` |
| S6 | M | There is no complete example case and no tests, so the `--strict` pass path is never exercised. | n/a |
| S7 | L | The description isn't written in the third person with quoted trigger phrases, which is what `plugin-dev` prefers. It's acceptable under `skill-creator`. | frontmatter |
| S8 | L | The language is mixed: the text is pt-PT, but it says "pt-BR por defeito". | SKILL.md:60 |

### stuartmill-inep plugin

| # | Sev | Finding | Where |
|---|---|---|---|
| P1 | H | The SKILL.md advertises 17 slash commands, but only `/mentor` and `/registrar` match a command file (and `/zero` doesn't match `zero20`). In Claude Code, typing `/corrigir` returns "unknown command". | `skills/stuartmill-inep/SKILL.md:30-55`, `commands/` |
| P2 | H | Commands use a `<SKILL>` placeholder with a `find / …` fallback. That is fragile and slow (it scans the whole filesystem). Use `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep` directly, as `zero20.md` already does. | `commands/{registrar,ingerir,mentor,iniciar}.md` |
| P3 | M | The two skills overlap on triggers ("redação", "nota 1000", "dashboard"), and the README admits Claude may pick the wrong one. The descriptions need explicit negative triggers, which the ZERO-20 skill partly has. | both descriptions |
| P4 | M | `assets/enem-v2/` holds a second copy of the instructions (its own CLAUDE.md, system prompt and RAG layers A–D). They duplicate the SKILL.md and can drift from it. | `assets/enem-v2/` |
| P5 | M | `series.py` writes to `./series` in whatever folder Claude is running from, so student data scatters across folders. Default it to the workspace that `iniciar` creates. | `scripts/series.py` |
| P6 | M | About 270 KB of source documents (`docs/fontes-originais`) ship with the plugin. The filenames contain spaces, which broke `xargs` during this audit. | `docs/fontes-originais/` |
| P7 | M | There are no tests or CI for the 5 scripts. | n/a |
| P8 | L | `plugin.json` has no `license`, `repository` or `homepage`. | `.claude-plugin/plugin.json` |
| P9 | L | The `stuartmill-inep` description is 888 characters: long, and close to the limit. | frontmatter |
| P10 | L | Rigid NUNCA/SEMPRE/MUST wording appears in the asset layers and in `raw-schema.md`. | assets, references |

### Repository architecture

| # | Sev | Finding |
|---|---|---|
| R1 | M | There is no root `.claude-plugin/marketplace.json`, so `/plugin marketplace add LOOPAPPdev/2027` doesn't work. |
| R2 | L | `anthropic-plugins/` is a vendored snapshot (about 23 MB) that will go out of date. A git submodule, or relying only on the marketplace, would keep it current. |

## 3. Health score

| Item | Structure | Triggering | Progressive disclosure | Runtime | Overall |
|---|---|---|---|---|---|
| systemic-analysis | 2/5 (S1) | 4/5 | 5/5 | 5/5 | **B** |
| stuartmill-inep | 4/5 | 3/5 (P3, P9) | 4/5 (P4) | 4/5 (P1, P2, P5) | **B-** |
| enem-redacao-zero20 | 4/5 | 4/5 | 4/5 | 5/5 | **B+** |

## 4. Correction plan (upstream)

Each step should be done with the Anthropic plugin named, then checked with `quick_validate.py`, `validate-frontmatter.ts`, and the `skill-reviewer` and `plugin-validator` agents.

**Phase 1: blockers (H)**
1. **S1 + R1:** wrap the skill as `plugins/systemic-analysis/` with a `.claude-plugin/plugin.json` and `skills/systemic-analysis/`. Add a root `.claude-plugin/marketplace.json` listing both plugins. *(plugin-dev: plugin-structure)*
2. **P1:** either create the missing commands (15 of them: `ficha`, `corrigir`, `ancora`, `contestar`, `auditar`, `reescrever`, `serie`, `simulado`, `validar-item`, `proposta`, `plano`, `relatorio-completo`, `lacunas`, `mapa`, plus renaming `zero20` to `zero` or the reverse), or rewrite the table as natural-language triggers and keep only the real commands. *(plugin-dev: command-development)*
3. **P2:** replace `<SKILL>` and the `find /` fallback with `${CLAUDE_PLUGIN_ROOT}/skills/stuartmill-inep` in all 4 commands.

**Phase 2: architecture (M)**
4. **S2, S3, S5:** remove the dead "agent repository" branch, switch the script calls to `${CLAUDE_SKILL_DIR}`, rewrite `agent-rules.md` as outcomes instead of MUST rules, and fix its paths. *(skill-development)*
5. **S4:** make `validate_case.py` load `case.schema.json` and use `jsonschema` when it's available, keeping the semantic checks (loop polarity, evidence) on top.
6. **P3, P9:** rewrite both ENEM descriptions with quoted trigger phrases and "do not use for…" clauses, and bring `stuartmill-inep` under 600 characters. Test with `skill-creator`'s triggering evals.
7. **P4:** make SKILL.md and `references/` the single source of truth, and generate or slim `assets/enem-v2` from them. Move `docs/fontes-originais` out of the plugin into the repo's `docs/`, with renamed files (no spaces).
8. **P5:** give `series.py` an `ENEM_WORKSPACE` environment variable, falling back to `./meu-enem/series`.
9. **S6, P7:** add `tests/` with one complete sample case, golden outputs for each script, and a GitHub workflow that mirrors Anthropic's `validate-plugins.yml`.

**Phase 3: polish (L)**
10. **S7, S8, P8, P10:** third-person descriptions, a consistent language note, the missing `plugin.json` metadata, and softer wording in place of NUNCA/SEMPRE.
11. **R2:** replace `anthropic-plugins/` with a submodule, or rely on the marketplace configured in `.claude/settings.json`.

**Done when:** all validators pass, `skill-reviewer` reports no H or M issues, each script has a passing test, and `/plugin marketplace add LOOPAPPdev/2027` installs both plugins.

## 5. Status after the fix run (2026-12-09)

Three subagents applied the plan in parallel, each on its own files. The repo-level items were done separately.

| Finding | Status |
|---|---|
| S1–S8 | Fixed. The skill is now `plugins/systemic-analysis`, and its validator reads the JSON schema (with a fallback when `jsonschema` is missing). It has an example case and 12 tests. |
| P1 | Fixed. 19 command files now exist, matching the SKILL.md table. |
| P2 | Fixed. Commands use `${CLAUDE_PLUGIN_ROOT}` and declare `allowed-tools`. |
| P3, P9 | Fixed. Descriptions are third person with routing clauses (557 and 489 characters). |
| P4 | Partly fixed. Each asset file has a header saying SKILL.md wins in a conflict. The duplicated content remains, and 8 known conflicts are listed below. |
| P5 | Fixed. `series.py` and `kb_ingest.py` choose the data folder in this order: `--dir`/`--kb`, then `$ENEM_WORKSPACE`, then `./meu-enem`, then the current dir. |
| P6 | Fixed. The source documents moved to `docs/fontes-originais/` with space-free names. |
| P7, S6 | Fixed. 20 stuartmill tests and 12 systemic-analysis tests, run by CI. |
| P8 | Fixed. `plugin.json` is now v2.1.0 with license, homepage and repository. |
| P10 | Fixed in references and assets. The user-level RFC 2119 convention in layer B is intentionally kept. |
| R1 | Fixed. `.claude-plugin/marketplace.json` (`loop-2027`) passes `claude plugin validate .`. |
| R2 | Fixed. `anthropic-plugins/` is now a git submodule pinned to `97d4867`. |

**Validation:**
- `claude plugin validate` passes for the marketplace and both plugins.
- `validate-frontmatter.ts`: 0 errors.
- `quick_validate.py`: all 3 skills are valid.
- Unit tests: 32/32 pass.

### Open: conflicts between `assets/enem-v2` and SKILL.md / references

1. **Default output.** Layer D, `redacao.md` and the C CLAUDE.md make the 12-section report the default. SKILL.md makes the 5-block card the default.
2. **C1 modes.** `redacao.md` §5 and D say C1 is scored "in both modes". SKILL.md and `lacunas.md` say mode (a) by default.
3. **Evidence balance.** `redacao.md` requires for/against evidence on every correction. `response_standard.md` keeps that for `/relatorio-completo` only.
4. **Series fields.** `redacao.md` says to record `ano` and a band per competency. `series.py` stores central values plus one margin.
5. **Command list.** The C CLAUDE.md table is missing `/mapa`, `/zero20` and `/lacunas`.
6. **claude.ai usage.** The C CLAUDE.md says to paste three instruction files. SKILL.md says the skill loads them.
7. **Workspace layout.** The C CLAUDE.md "Estrutura" section doesn't match what `iniciar.md` copies.
8. **Correction flow.** Step 1 of the SKILL.md correction flow doesn't collect the C1 mode, which `redacao.md` and D require.

**Next step:** align the assets with SKILL.md using `skill-development`, then run the `skill-reviewer` agent. Items 1, 2 and 4 are content decisions for the plugin's owner.

### Conflicts resolved (2026-12-09, user decisions)

| # | Resolution |
|---|---|
| 1 | The 5-block card is the default output everywhere. The 12-section report is produced only on `/relatorio-completo` (redacao.md, D, C CLAUDE.md). |
| 2 | C1 is scored in both modes by default. (a), with spelling, is official and counts in the total; (b), without spelling, is a diagnostic line. `/corrigir sem-ortografia` was removed because it's redundant. |
| 3 | The for/against evidence balance applies only to `/relatorio-completo`. The card keeps one decisive piece of evidence per competency. |
| 4 | `series.py` records `ano`, per-competency `faixas` and `c1_b` (`--ano`, `--faixas`, `--c1b`). Old CSVs are migrated automatically the next time a row is added, and 3 new tests cover this. |
| 5 | `/mapa`, `/zero20` and `/lacunas` were added to the C CLAUDE.md command table. |
| 6 | claude.ai usage now says the skill loads the rules and the student pastes only the `REGISTRO` lines. |
| 7 | The workspace "Estrutura" section now lists the scripts and `references/` that `/iniciar` copies. |
| 8 | The SKILL.md correction flow collects the C1 mode in the ficha (default: both). |

## 6. Final re-run (2026-12-10)

**Reviewers:** Anthropic's `skill-reviewer` and `plugin-validator` were run in three rounds. The last round reported no issues for `enem-redacao-zero20` and `systemic-analysis`, and two minor documentation gaps for `stuartmill-inep` (the `/zero20` row in the usage guide and the trigger list in the decision log), both fixed.

**Validators:** `claude plugin validate` (marketplace and both plugins), `validate-frontmatter.ts` (0 errors) and `quick_validate.py` (3/3 skills) pass. All 35 unit tests pass.

**Trigger and routing eval** (`evals/trigger_eval.json` and `evals/run_trigger_eval.py`): 26 queries × 3 runs on `claude-opus-5-5`, with both plugins loaded alongside the account's older copies of the same skills.
- 25 of 26 queries passed on every run, including the routing between `stuartmill-inep` and `enem-redacao-zero20`, and the 7 near-miss queries that should trigger nothing.
- The older account copies of the skills were never invoked.
- One query failed: the one-line question "Que arquétipo sistêmico é esse e como sair dele?" (systemic-analysis). It triggered in about 4 of 8 runs. Claude can answer a one-line concept question directly without the skill, which is what skill-creator warns about. I replaced it with a request for a full analysis; that version triggered 5 of 5 runs in a separate re-test.
- The first eval round, run before the routing fixes, showed that plugin commands such as `stuartmill-inep:simulado` are invoked instead of the skill. The runner now counts a command as the skill it belongs to.

**Not covered:** the eval measures which skill is invoked, not the quality of the answers. Comparing outputs with and without a skill (skill-creator's benchmark flow) was not run.

## 7. Benchmark: with skill vs without skill (2026-12-10)

**Method.** 8 cases (`evals/benchmark/evals.json`): 3 for stuartmill-inep, 2 for enem-redacao-zero20, 3 for systemic-analysis. Each runs through `claude -p` on `claude-sonnet-5-5`, once with the repo's plugins (the prompt names the skill) and once with `--disable-slash-commands`. 53 assertions are checked by scripts (regex, files on disk, `validate_case.py`, `check_style.py`) or by a separate `claude -p` grader. Results are in `evals/benchmark/results/`; the runner is `evals/benchmark/run_benchmark.py`.

| Iteration | With skill | Without skill | Delta | Notes |
|---|---|---|---|---|
| 1 (8 cases × 2 runs) | 97.2% | 37.8% | +0.59 | Two baseline runs searched the disk and found this repo's ZERO-20 files, so the baseline was not clean |
| 2 (8 cases × 2 runs) | 96.8% | 34.2% | +0.63 | After the fixes below; ZERO-20 baselines can no longer search the disk |
| 3 (ZERO-20 only, 3 runs) | 91.2% | 14.8% | +0.76 | After the card rule was moved to the first steps of the ZERO-20 skill |

**Problems the benchmark found and fixed**
1. `series.py` printed the total range as the sum of the per-competency bands (500–880), contradicting the card formula (central ± root of the sum of squares: 630–810). The model quoted both numbers in one answer. Fixed with `total_faixa()`; tests updated.
2. In ZERO-20 runs, 2 of 4 answers skipped the 5-block card because the rule was at the end of the file. It is now step 4 of "Antes de responder"; 3 of 3 runs then used the card.
3. In one run the systemic-analysis skill answered a request for a probability with "algo como 20–45%". The "Sem dados" section now says to refuse the number, also as a range.
4. Text outside the card broke the 12-word limit. The skill now says to deliver only the card and the REGISTRO line.

**Still open (small, not fixed)**
- ZERO-20 cards summarize the ledger without quoting excerpts (2 of 3 runs in iteration 3 failed that assertion). Quoting them belongs to the full report; whether the card should carry them is a design decision.
- With one record in the series, one run still appended the mentor block, which the skill reserves for 3 or more texts.
- One systemic-analysis run did not use the section names 01_CONTEXT to 08_VALIDATION_AND_HANDOFF.
- A pocket-sheet run added an extra "Observações" section.

**Limits of this benchmark**
- About half the assertions check conventions only the skill teaches (card format, REGISTRO line, CSV columns, files). That inflates the delta. 14 assertions about general quality (correct math, quoting the essay, separating hypothesis from evidence) passed in both groups, so the skills do not improve those in these tests.
- The without-skill runs still have the tools that search the account's skill catalog (none was invoked). Only the ZERO-20 baselines were restricted from searching the disk.
- The same model family runs and grades. Each case has 2 to 3 runs. The essay is fictional.
- Nothing here validates the ENEM scores against a human corrector.
