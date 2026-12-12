# OPS PLAYBOOK: <Project / Feature Title>

- **Slug:** `<slug>`
- **Upstream Deploy Handoff:** `docs/05-deploy/<slug>/HANDOFF.md`
- **Live Production Target:** `<https://... | package@1.0.0>`

---

## 1. Fatigue-Free Alert Routing
| Severity | Trigger Examples | Notification Channel | Expected Response |
| :--- | :--- | :--- | :--- |
| **Critical (Sev-1)** | `/health` down 2x, DB unreachable, payment webhook failing | Push / SMS / Instant Telegram | Contain immediately via Rollback / Kill-Switch |
| **Warning (Sev-2)** | Non-fatal error spike, slow p95, approaching budget cap | Async Discord / Email digest | Triage within 24–48h |
| **Info** | Weekly dependency PRs, routine backup OK | GitHub / Weekly digest | Review once per week |

## 2. Emergency Containment Commands (From `DEPLOY_RUNBOOK.md`)
- **Instant Rollback:** `<exact 1-click/1-command rollback from Stage 5>`
- **Feature Kill-Switch / Maintenance Mode:** `<env flag or toggle step>`
- **Database Snapshot Restore:** `<managed snapshot restore command/dashboard path>`
- **Public Status Page:** `<Statuspage / Instatus URL or N/A>`

## 3. Automated Dependency Maintenance Schedule
- **Tool Configured:** `<Renovate (grouped weekly) | Dependabot (weekly) | Manual CLI>`
- **Config File:** `<renovate.json | .github/dependabot.yml>`
- **Merge Policy:** Security patches prioritized; non-major updates grouped weekly; merge ONLY after CI passes green (zero blind major auto-merge).

## 4. Backup Restore & Monthly Cost Drill
- **Backup Restore Drill Cadence:** `<e.g., Quarterly restore test into staging DB>`
- **Monthly Infra/API Budget Ceiling (from `SPEC.md`):** `<e.g., <= $25/month>`
- **Billing Alerts Set At:** `50%`, `80%`, `100%` of monthly ceiling
