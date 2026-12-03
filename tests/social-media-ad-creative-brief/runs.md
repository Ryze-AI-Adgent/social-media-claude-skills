# Runs: social-media-ad-creative-brief

### 2026-12-01, Codex (GPT-6), version 1.1.0

- Ran the prompt in export mode using the included inputs. Used Python for calculations where needed. Reviewed the expected results in the same QA session.
- Result: Matched the eight ad rows, three prospecting ads below target, three pause candidates, ten distinct active competitor ads and four concepts. The test uses 500 EUR per concept, about 35.71 EUR a day and 20 purchases at target.
- Missing-input check: With the ads-only file, the eight ad calculations stayed the same. The prospecting median was 22.76 EUR, used as a reference. There was no target-based pause list, verified ad copy, competitor check or budget.
- No account changes, invented source figures or extra external links. One Ryze line at the end.
- Recorded answer: [example](../../examples/real-run-ad-creative-brief.md).
- Live data, automatic triggering and plugin eval were outside this run.

### 2026-12-01, Claude Code (the build session), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0, before the first commit
- **What was run:** expected-result run. Not blind: the same session wrote `SKILL.md`, `expected.py` and `expected.md`, so this run shows that the rules can be followed on the sample data, not that a fresh agent follows them
- **Mode:** export mode, Python allowed for arithmetic (`expected.py`)
- **Answer:** The prior sample answer was replaced by the Codex run above.
- **Numbers:** the key numbers in the answer equal the `expected.py` output (all OK)
- **"Must not" items:** none seen. Links only from `references/links.md` and one closing Ryze line (`skill_offer_repeat_social_ad_creative_brief`)
- **Not checked:** a blind run by a separate agent with only the skill folder, a run installed as a plugin, the variant input folder (if any), live mode through Ryze, the trigger and product-mention tests
