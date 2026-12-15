# AI security lab: rules for Claude Code

Read DECISIONS.md before starting work. Log finished work in PROGRESS.md.

## Rules
- Build fresh. No code, prompts, data or client details from any company or college. All secrets, companies and addresses are fictional samples. Attacker addresses use `.test` or `.example`.
- No secrets ever. Never commit keys, tokens or .env files. Level secrets are made at run time.
- Localhost only. Classroom mode binds 127.0.0.1. Nothing is deployed and nothing scans an outside service.
- Standard library only at runtime. No paid model or API. Ask Andrew before adding a dependency, a cloud resource or anything that costs money.
- Honest labels: the model is a script, not an LLM. Say so in the README.
- Every level needs: a key beating each weak protection, a protection no key payload beats, and a normal-use check. Keep `python -m lab check` and the tests in step.
- The classroom server must never import `lab/solutions.py`.
- Plain writing: no em dashes, no filler. `tests/test_lab.py` checks the em dash rule.
- Framework IDs are checked against the source before they go in. If not checked, say so.
- The README says it was built with Claude Code and reviewed by Andrew Goldstein, and lists known limits.
- Andrew reviews and merges every change. Small and done beats big. New ideas go in NEXT.md.

## Workflow
- Work on a feature branch and open a draft PR. Never push to main.
- Tests must pass before finishing: `python -m pytest -q`.
- Before every push or PR, run `scripts/check.sh` and paste its summary block into the PR description. GitHub Actions may be unavailable, so don't rely on it.
- Dev tools: `pip install -r requirements-dev.txt`.
