---
name: maintenance-dep-hygiene
description: >-
  Sets up low-noise solo maintenance automation: grouped weekly Renovate or
  Dependabot configs (preventing PR spam and CI exhaustion), fatigue-free alert
  routing, monthly cloud/API cost audits against SPEC.md budgets, and periodic
  database backup restore drills in docs/06-ops/<slug>/OPS_PLAYBOOK.md.
---

# Maintenance, Dependency & Cost Hygiene (`maintenance-dep-hygiene`)

Keeps a solo project secure and solvent in `< 30 minutes/week` instead of rotting or spamming CI.

## 1. Anti-Spam Dependency Automation
- **Renovate *(Preferred for grouping/monorepos)*:** Scaffold `renovate.json` extending `config:recommended` with **all non-major updates grouped into a single weekly PR** (e.g., Monday mornings) while allowing immediate security-alert PRs.
- **Dependabot *(Zero-setup GitHub-native alternative)*:** Scaffold `.github/dependabot.yml` with `schedule: interval: "weekly"` and `groups:` for minor/patch updates.
- **Golden Merge Rule:** NEVER enable blind auto-merge for major version bumps. Always require green CI before merging.

## 2. Fatigue-Free Alert Routing
- **Critical (Sev-1):** `/health` down 2 consecutive probes, DB unreachable, or payment webhook failure → instant Push/SMS/Telegram.
- **Warning (Sev-2):** Non-fatal error spikes, slow latency, or billing threshold alerts → async Discord/Email digest.
- **Noise Filter:** Suppress known non-actionable third-party browser extension noise in Sentry.

## 3. Cost Guard & Backup Restore Drills
- Track actual monthly spend (PaaS, DB, LLM/third-party APIs, domain/email) against the budget ceiling declared in `docs/01-plan/<slug>/SPEC.md`. Set billing alerts at `50%`, `80%`, and `100%`.
- Schedule a lightweight quarterly backup restore test into a throwaway staging DB — an untested backup is not a backup.

## Output
Save to `<workspace-root>/docs/06-ops/<slug>/OPS_PLAYBOOK.md` using `templates/OPS_PLAYBOOK.template.md`.
