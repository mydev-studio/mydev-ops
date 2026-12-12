# Scoped Rules: `mydev-ops` (MyDev Studio — Stage 6: Operations, Incident Response, Maintenance & Iteration Loop)

> **Scope Boundary:** These rules apply **only** when executing Stage 6 post-launch operations, incident triage, blameless postmortems, dependency/cost maintenance, feedback/retention analysis, or Build–Measure–Learn reviews via `mydev-ops`. Do **not** let these rules interfere with unrelated Stage 1–5 workflows.

---

## 1. Deterministic Output Contract (`docs/06-ops/`)

All Stage 6 operational deliverables MUST be written to the active project root under:

```text
<workspace-root>/docs/06-ops/<slug>/
├── notes/
│   └── 00-ops-scan.md                    # Detected Renovate/Dependabot, Sentry/PostHog, Stage 5 & Stage 1 links
├── incidents/
│   └── POSTMORTEM-<YYYY-MM-DD>.md        # Created whenever a production incident occurs
├── OPS_PLAYBOOK.md                       # Fatigue-free alert routing, emergency rollback/kill-switch, dep & backup cadence
├── HEALTH_REVIEW.md                      # Uptime/errors, monthly cost vs budget, real retention/churn vs PRD Success Metrics
└── NEXT_CYCLE.md                         # Decision (PERSIST | ITERATE | PIVOT | SUNSET) + Delta Brief -> mydev-plan / Sunset Plan
```

Fallback order:
1. Active project/workspace root: `<workspace-root>/docs/06-ops/<slug>/`
2. Explicit user path override if specified in the prompt
3. No active workspace fallback: `~/.gemini/antigravity/scratch/docs/06-ops/<slug>/`

---

## 2. Hard Operational Guardrails

1. **Contain-Before-Investigate (Incident Discipline):** During a live production incident, restore service FIRST (propose instant rollback, feature flag kill-switch, or status page update) before running deep root-cause forensics.
2. **Human-in-the-Loop on Production Actions:** NEVER execute destructive production commands, live rollbacks, DB restores, billing cancellations, or infra teardowns autonomously without explicit user approval via `ask_question`.
3. **Anti-Alert-Fatigue & Anti-PR-Spam:** Always separate Critical alerts (immediate push/SMS) from Warnings (async Discord/Email digest), and configure grouped weekly dependency updates (Renovate/Dependabot) — NEVER enable blind auto-merge on major bumps without green CI.
4. **Anti-Vanity & Anti-Sycophancy Reviews:** During 30/60/90-day health reviews, judge performance bluntly against `docs/01-plan/<slug>/PRD.md` Success Metrics, retention/churn, and real monthly burn — never flatter vanity signup counts or hide a zombie product.
5. **Closed-Loop Contract (Stage 6 -> Stage 1):**
   - If `Cycle Decision` is **`ITERATE`**, `NEXT_CYCLE.md` MUST provide a concrete, evidence-backed **Brownfield Iteration Brief** (max 1–3 priorities) ready to feed straight into **`mydev-plan` (`delta-spec`)**.
   - If `Cycle Decision` is **`SUNSET`**, `NEXT_CYCLE.md` MUST include a **Graceful Disposition Checklist** (user notice, data export, billing stop, repo archive, infra teardown).
6. **Zero Placeholders & Bilingual Adaptive:** Zero `TBD`/`TODO`/template placeholders; match user prompt language (Indonesian or English).
