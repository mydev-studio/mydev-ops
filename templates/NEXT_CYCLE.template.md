# NEXT CYCLE DECISION: <Project / Feature Title>

- **Slug:** `<slug>`
- **Review Window:** `<e.g., 30-Day Review>`
- **Cycle Decision:** `PERSIST | ITERATE | PIVOT | SUNSET`

---

## 1. Evidence-Backed Rationale
- `<Blunt, data-grounded explanation tying HEALTH_REVIEW.md metrics, cost, and user retention directly to the decision>`

## 2. Next Execution Path

<!-- Keep the section matching your Cycle Decision and remove unused branches -->

### If `ITERATE` -> Brownfield Delta Brief for Stage 1 (`mydev-plan`)
Feed this brief directly into **`mydev-plan` (`plan-orchestrator` + `delta-spec`)** for the next cycle (`V1.1` / `V2`):
- **Target Slug:** `<slug>-v1-1`
- **Max 1–3 Evidence-Backed Priorities:**
  1. `<Priority 1 — grounded in HEALTH_REVIEW.md friction/churn signal>`
  2. `<Priority 2 — promoted from PRD.md Icebox with user proof>`
- **Explicitly Still Out-of-Scope:** `<Noise items intentionally left out>`

### If `PERSIST` -> Steady-State Maintenance Plan
- `<Maintain weekly grouped dependency cadence, uptime monitoring, and next 60/90-day review date>`

### If `PIVOT` -> Discovery Reset Brief
- `<State invalidated assumption and new problem hypothesis to re-test in mybiz-research / mydev-plan>`

### If `SUNSET` -> Graceful Disposition Checklist (NIST)
- [ ] Notify active users with clear sunset date (`>= 30 days` notice for paid users).
- [ ] Provide self-serve data export and refund/cancel active subscriptions.
- [ ] Archive repository with clear deprecation notice in `README.md`.
- [ ] Tear down PaaS services, databases, DNS records, and API keys to `$0/mo` burn.
