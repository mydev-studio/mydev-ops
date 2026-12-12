# BLAMELESS POSTMORTEM: <Incident Title>

- **Slug:** `<slug>`
- **Incident Date:** `<YYYY-MM-DD>`
- **Severity:** `Sev-1 | Sev-2`
- **Duration (Detection -> Containment):** `<e.g., 18 minutes>`
- **User Impact:** `<Exact cohort and user-facing symptom affected>`

---

## 1. Timeline (UTC / Local)
- `<HH:MM>` — Alert fired / symptom observed (`Sentry / Uptime`)
- `<HH:MM>` — Containment applied (`Rollback / Kill-Switch`) — service restored
- `<HH:MM>` — Root cause isolated & verified fix deployed

## 2. Root Cause Analysis (5 Whys)
1. **Why did the failure occur?** `<Direct technical trigger>`
2. **Why did that happen?** `<Contributing code/config factor>`
3. **Why wasn't it caught earlier?** `<Missing test, alert, or migration guard>`
4. **Root Systemic Cause:** `<Underlying process/design gap>`

## 3. Preventive Action Items (Max 1–3 Concrete Items)
| Action ID | Concrete Fix | Target Artifact / Owner | Status |
| :--- | :--- | :--- | :---: |
| `ACT-01` | `<Permanent regression test covering exact failure>` | `<tests/...>` | `[ ]` |
| `ACT-02` | `<Update DEPLOY_RUNBOOK / OPS_PLAYBOOK / alert threshold>` | `<docs/06-ops/...>` | `[ ]` |
