# gdwpublic

> **Public dependency mirror for Dependabot scanning.**

This repository exists solely so that GitHub Dependabot can surface CVEs
against the full library stack used in the private `itsv5` monorepo.

## What is this?

The private `itsv5` repo cannot use Dependabot security alerts (private repo
limitation). This public mirror imports every `itsv5` dependency so Dependabot
scans them on a public surface and alerts the team.

## Rules

| ✅ Allowed | ❌ Never allowed |
|---|---|
| `app.py` — stub Streamlit app with all imports | Any business logic |
| `pyproject.toml` — full dependency list | Any itsv5 source code |
| `README.md` | Any credentials or secrets |
| `.github/` — CI (bandit + Dependabot) | Any `.env` files |
| `uv.lock` — pinned versions for Dependabot | Tests, deploy scripts, configs |

A guardrail test in the private `itsv5` repo enforces this via `gh api` on
every CI run.

## CI

- **Bandit** — security scan of `app.py` on every push
- **pip-audit** — CVE audit of all dependencies on every push
- **Dependabot** — weekly automated PRs for dependency updates
