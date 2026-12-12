---
name: incident-triage-contain
description: >-
  Google SRE Contain-Before-Investigate incident workflow for solo developers.
  Prioritizes rapid service recovery (proposing rollback, feature kill-switch,
  or status page update with human approval) before correlating Sentry MCP /
  runtime logs and git history to isolate root cause.
---

# Incident Triage & Containment (`incident-triage-contain`)

When production breaks for a solo developer, panic debugging on a live outage prolongs downtime. Always **restore service first, investigate second**.

## 3-Step Calm Incident Protocol

### Step 1: Contain First (Restore Service)
1. Read `docs/06-ops/<slug>/OPS_PLAYBOOK.md` and `docs/05-deploy/<slug>/DEPLOY_RUNBOOK.md` immediately.
2. Classify severity:
   - **Sev-1:** `/health` down, DB unreachable, auth broken, or payment/core loop failing for users.
   - **Sev-2:** Non-fatal error spike, degraded performance, or single non-critical edge bug.
3. For **Sev-1**, propose the fastest safe containment action via `ask_question` (*NEVER execute blindly*):
   - **Option A:** Trigger 1-command **Instant Rollback** to the prior known-good release.
   - **Option B:** Flip **Feature Flag / Kill-Switch** to isolate the broken path.
   - **Option C:** Update **Public Status Page** to stop support email floods while investigating.

### Step 2: Correlate & Isolate Root Cause
1. Query **Sentry MCP** (or runtime logs) for grouped stack traces, affected user count, and exact first-seen release tag.
2. Cross-reference with **PostHog MCP** (if available) to check which user cohort/feature flag is impacted.
3. Cross-reference with `git log` / **GitHub MCP** to pinpoint the exact commit or env/migration change matching the incident timestamp.

### Step 3: Safe Remediation Path
- Never hot-patch production directly without a test. Route the minimal fix + permanent regression test through local verification (`mydev-build` / `mydev-test`) and safe deploy (`mydev-deploy`), then proceed to **`blameless-postmortem`**.
