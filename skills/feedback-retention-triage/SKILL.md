---
name: feedback-retention-triage
description: >-
  Anti-vanity product analytics and user feedback triage for solo founders.
  Compares real retention, activation, churn exit surveys, and operational
  costs against PRD.md Success Metrics—separating High-Signal Real Friction
  from one-off feature noise at docs/06-ops/<slug>/HEALTH_REVIEW.md.
---

# Feedback & Retention Triage (`feedback-retention-triage`)

Prevents solo developers from chasing loud one-off feature requests while ignoring silent onboarding drop-offs or churn.

## Evidence Gathering
1. Read `docs/01-plan/<slug>/PRD.md` (`Success Metrics` & `Icebox V2+`) and `SPEC.md` (monthly budget ceiling).
2. Pull real signals from available sources:
   - **PostHog MCP** (or product analytics): activation funnel, onboarding drop-off step, D7/D30 retention, cohort usage.
   - **Sentry MCP** / uptime logs: real reliability & user-facing error rates.
   - **Centralized Feedback / Exit Surveys / GitHub Issues:** Cancellation reasons and recurring user pain points.
   - **Billing / Infra Dashboards:** Actual monthly spend vs budget ceiling.
   - *(If telemetry is incomplete, explicitly state what data is missing — never fabricate metrics.)*

## Real Friction vs. Noise Filter
- **High-Signal Real Friction (Prioritize):**
  - Bugs blocking the Golden Path or billing flow
  - Onboarding steps where `> 30%` of new users drop off
  - Recurring complaints cited by **multiple paying/active users** or exit-survey churn reasons
- **Noise (Park in Icebox):**
  - One-off requests from non-target personas or free users who never completed the Golden Path
  - Cosmetic wishlist items with zero retention impact

## Output
Save blunt, evidence-backed analysis to `<workspace-root>/docs/06-ops/<slug>/HEALTH_REVIEW.md` using `templates/HEALTH_REVIEW.template.md`.
