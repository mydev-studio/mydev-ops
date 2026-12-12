---
name: blameless-postmortem
description: >-
  Writes a concise, blameless Google SRE-style postmortem after any Sev-1 or
  recurring Sev-2 incident: normalized timeline, 5 Whys Root Cause Analysis,
  and 1-3 concrete preventive action items saved to
  docs/06-ops/<slug>/incidents/POSTMORTEM-<YYYY-MM-DD>.md.
---

# Blameless Postmortem (`blameless-postmortem`)

Every production outage should permanently make the system harder to break again. Keep postmortems sharp (1–2 pages) and focused on systemic fixes, never self-blame.

## Required Structure (`templates/POSTMORTEM.template.md`)
1. **Header Metadata:** Incident Date, Severity (`Sev-1 | Sev-2`), Detection-to-Containment Duration (MTTR), and exact User Impact.
2. **Normalized Timeline:** Concise chronological bullet points from first error/alert → containment → verified recovery.
3. **5 Whys Root Cause Analysis:** Drill past surface symptoms (*"API threw 500"*) down to the systemic guard that was missing (*"Migration dropped column in 1 deploy because Expand & Contract check was bypassed"*).
4. **Max 1–3 Concrete Action Items (`ACT-01..`):**
   - Each item MUST map to a real artifact (e.g., permanent regression test in `tests/`, updated alert rule in `OPS_PLAYBOOK.md`, or CI guard in `.github/workflows/`).
   - Optionally file GitHub Issues via **GitHub MCP** if configured.

## Output
Save to `<workspace-root>/docs/06-ops/<slug>/incidents/POSTMORTEM-<YYYY-MM-DD>.md`.
