# HEALTH & RETENTION REVIEW: <Project / Feature Title>

- **Slug:** `<slug>`
- **Review Window:** `<e.g., Day 30 Post-Launch (YYYY-MM-DD to YYYY-MM-DD)>`
- **Baseline PRD Metrics:** `docs/01-plan/<slug>/PRD.md`

---

## 1. Operational Reliability & Cost Health
- **Uptime:** `<e.g., 99.95% (0 Sev-1 outages)>`
- **Error Rate (Sentry/Logs):** `<e.g., < 0.2% requests, 0 unresolved P0 exceptions>`
- **Monthly Infra & API Cost vs Budget:** `<Actual $X/mo vs Budget Ceiling $Y/mo — ON_BUDGET | OVER_BUDGET>`
- **Dependency & Backup Hygiene:** `<All critical security updates merged; latest backup verified>`

## 2. Real Product Metrics vs `PRD.md` Success Metrics (No Vanity Numbers)
| Metric | PRD Target | Observed Reality | Gap / Signal |
| :--- | :---: | :---: | :--- |
| Primary Success Metric | `<PRD target>` | `<Observed number>` | `<On track / Below target>` |
| Onboarding / Activation Rate | `<Target>` | `<Observed>` | `<Drop-off step if any>` |
| Retention / Churn Signal | `<Target>` | `<Observed>` | `<Top exit-survey / churn reason>` |

## 3. Triaged User Feedback (Real Friction vs Noise)
### High-Signal Real Friction (Actionable)
1. `<Recurring bug, onboarding blocker, or paid-user churn driver with evidence>`

### Parked Noise / One-Off Requests (Do Not Chase Yet)
- `<Unvalidated one-off feature request parked in Icebox>`
