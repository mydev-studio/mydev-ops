---
name: build-measure-learn-loop
description: >-
  30/60/90-day strategic Build-Measure-Learn decision skill that closes the
  6-stage MyDev Studio loop. Evaluates HEALTH_REVIEW.md objectively and outputs
  NEXT_CYCLE.md with one decisive verdict: PERSIST, ITERATE (Brownfield Delta
  Brief back to mydev-plan), PIVOT, or Graceful SUNSET (NIST Disposition).
---

# Build–Measure–Learn Loop (`NEXT_CYCLE.md`)

Forces honest, periodic reality checks so solo developers double down on what works, iterate cleanly on verified friction, or kill zombie projects gracefully before burning months.

## Required Inputs
- `docs/06-ops/<slug>/HEALTH_REVIEW.md`
- `docs/01-plan/<slug>/PRD.md` (`Success Metrics` & `Icebox V2+`)
- Template: `templates/NEXT_CYCLE.template.md`

## Choose Exactly ONE Decisive Verdict

1. **`PERSIST` *(Cash-Flow / Steady-State Product)*:**
   - Metrics meet or steadily approach targets, reliability is high, cost is within budget, and no major new feature is needed.
   - Action: Stay in low-touch weekly maintenance mode (`OPS_PLAYBOOK.md`) and set the next 60/90-day review date.

2. **`ITERATE` *(Closed Loop -> Stage 1 `mydev-plan` Brownfield Delta Spec)*:**
   - Core product has real usage/retention, AND `HEALTH_REVIEW.md` proves 1–3 concrete friction points or validated `Icebox` upgrades worth shipping in `V1.1` / `V2`.
   - Action: Write a tight **Brownfield Iteration Brief** (target slug `<slug>-v1-1`, max 1–3 evidence-backed priorities, explicit Out-of-Scope) ready to invoke **`mydev-plan` (`plan-orchestrator` + `delta-spec`)** directly!

3. **`PIVOT` *(Problem/Segment Mismatch)*:**
   - Core loop fails to retain users despite clean UX, but feedback/behavior reveals an adjacent acute problem worth validating.
   - Action: Document the invalidated assumption and new hypothesis; if `mybiz-research` is installed (per `notes/00-ops-scan.md`), explicitly queue **`mybiz-research` (`research-orchestrator` / `jobs-to-be-done` / `mom-test`)** as the immediate next invocation before returning to `mydev-plan`.

4. **`SUNSET` *(NIST Graceful Disposition)*:**
   - Zero sustained traction after honest iteration, negative ROI/burn, or solved one-off client/personal need.
   - Action: Include the mandatory **Graceful Disposition Checklist** (`>= 30-day` user notice, self-serve data export, cancel/refund subscriptions, archive repo, tear down PaaS/DB/DNS/keys to `$0/mo`).

## Output
Save to `<workspace-root>/docs/06-ops/<slug>/NEXT_CYCLE.md`.
