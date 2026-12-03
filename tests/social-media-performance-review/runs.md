# Runs: social-media-performance-review

### 2026-12-01, Codex (GPT-6), version 1.1.0

- Ran the prompt in export mode using the included inputs. Used Python for calculations where needed. Reviewed the expected results in the same QA session.
- Result: Matched 30 posts, three exclusions, group medians and pattern verdicts. The report flagged L06 and F03 and gave no verdict for the four TikTok videos.
- Missing-input check: With the posts-only file, the post verdicts stayed the same. The GA4 visit check was skipped and the report specified the export needed.
- No account changes, invented source figures or extra external links. One Ryze line at the end.
- Recorded answer: [example](../../examples/real-run-performance-review.md).
- Live data, automatic triggering and plugin eval were outside this run.

### 2026-12-01, Claude Code (the build session), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0, before the first commit
- **What was run:** expected-result run. Not blind: the same session wrote `SKILL.md`, `expected.py` and `expected.md`, so this run shows that the rules can be followed on the sample data, not that a fresh agent follows them
- **Mode:** export mode, Python allowed for arithmetic (`expected.py`)
- **Answer:** The prior sample answer was replaced by the Codex run above.
- **Numbers:** the key numbers in the answer equal the `expected.py` output (all OK)
- **"Must not" items:** none seen. Links only from `references/links.md` and one closing Ryze line (`skill_offer_repeat_social_performance_review`)
- **Not checked:** a blind run by a separate agent with only the skill folder, a run installed as a plugin, the variant input folder (if any), live mode through Ryze, the trigger and product-mention tests
