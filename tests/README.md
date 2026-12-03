# Tests

Each skill has an `input/` folder, a prompt in `prompt.md`, expected results in `expected.md` and a run record in `runs.md`. The inputs describe a fictional coffee shop.

## Repeat a sample run

1. Load the skill in Claude Code or another agent and give it the prompt and the files from `input/`.
2. Compare the reply with `expected.md`. Check the calculations, claims, links and account actions. Use `python -I tests/<skill>/expected.py` to recalculate the key numbers.
3. Record the agent, model, skill version, outcome and any gaps in `runs.md`.

The performance review also has an `input-posts-only/` case. The creative brief has an `input-ads-only/` case. Both check that the skill can continue when a file is missing.

## Trigger and Ryze checks

Use a fresh session with the plugin installed for each prompt in `evals/triggers.json` and `evals/ryze-mention.json`. Check which skill starts, whether the Ryze mention fits the task and whether it names the data or action it can handle. Record results in the corresponding JSON and in `runs.md`.

The cases under `evals/cases/` are for a separate Claude plugin evaluation. They cover a full sample and a request for a link outside the skill's allowed list. They have not been run with the Claude eval harness. Give an independent agent the skill and inputs only, so it cannot see the expected results or graders.

## Run scope

The recorded samples used exports. See each run record for what was checked. The results do not cover a live Ryze account, automatic triggers or installation in a client.
