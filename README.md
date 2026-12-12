# MyDev Ops (`mydev-ops`)

> **Part of [MyDev Studio](https://github.com/mydev-studio)** — 6 Modular AI Agent Plugins for Solo Software Developers.

`mydev-ops` adalah plugin **Tahap 6 (Calm Production Operations, Contain-First Incident Response & Blameless Postmortem, Grouped Dependency & Cost Hygiene, Feedback/Retention Triage, & Build–Measure–Learn Loop)** untuk **Antigravity** dan **Claude Code** (`plugin.json` + `.claude-plugin/plugin.json`).

Menutup lingkaran penuh 6 tahap **MyDev Studio**: membaca **`docs/05-deploy/<slug>/`** (`LIVE_VERIFIED`), menjaga produksi tetap tenang tanpa *alert fatigue* dan *PR spam*, lalu mengarahkan produk secara objektif ke **`PERSIST`**, **`ITERATE`** (*Brownfield Delta Brief* kembali ke **Tahap 1 `mydev-plan`**), **`PIVOT`**, atau **`SUNSET`** (*Graceful Disposition* ala NIST).

---

## Fitur Utama

- **3 Mode Operasional (`ops-orchestrator`):**
  - *Mode A (Day-1 Ops Setup):* Alert routing anti-fatigue, Renovate/Dependabot grouped weekly, jadwal backup restore, & `OPS_PLAYBOOK.md`.
  - *Mode B (Incident Mode):* Protokol **Contain-Before-Investigate** (rollback/kill-switch dengan izin manusia → Sentry/logs/git RCA) + **Blameless 5-Whys Postmortem**.
  - *Mode C (30/60/90-Day Review):* Audit uptime, biaya bulanan vs budget, retention/churn vs `PRD.md` Success Metrics → `HEALTH_REVIEW.md` & `NEXT_CYCLE.md`.
- **Closed-Loop Feedback ke Tahap 1 (`ITERATE` → `mydev-plan`):** Memastikan fitur V1.1/V2 lahir dari bukti nyata (*Real Friction*), bukan tebakan.
- **NIST Graceful Disposition (`SUNSET`):** Checklist penutupan bermartabat (notifikasi user 30 hari, ekspor data, stop billing, arsip repo, matikan infra hingga `$0/mo`).
- **Zero-MCP Core:** Skrip Python 3.9+ stdlib (`detect_ops_setup.py`, `validate_ops.py`) tanpa API key (tersedia `mcp_config.optional.json` untuk Sentry, PostHog, GitHub, & Linear MCP).

---

## Struktur Komponen

### 1. 6 Skills Modular (`skills/`)
1. **`ops-orchestrator`** *(Entry Point Utama)* — Menjalankan Mode A (Setup), Mode B (Incident), atau Mode C (30/60/90-Day Review).
2. **`incident-triage-contain`** — Protokol Google SRE *Contain-Before-Investigate* (*human-in-the-loop* sebelum eksekusi ke prod).
3. **`blameless-postmortem`** — Timeline, *5 Whys* RCA, & 1–3 action item preventif (`ACT-01..`).
4. **`maintenance-dep-hygiene`** — Renovate/Dependabot grouped weekly, alert routing anti-fatigue, audit biaya & backup restore drill.
5. **`feedback-retention-triage`** — Memisahkan *Real User Friction* vs *Noise* terhadap `PRD.md` Success Metrics.
6. **`build-measure-learn-loop`** — Vonis strategis `PERSIST` / `ITERATE` / `PIVOT` / `SUNSET` di `NEXT_CYCLE.md`.

### 2. 3 Subagents Spesialis (`agents/`)
- **`sre-incident-responder`** — Spesialis containment, Sentry/log RCA, & blameless postmortem.
- **`maintenance-steward`** — Penjaga otomatisasi dependensi, alert routing, budget, & backup restore.
- **`product-retention-analyst`** — Analis anti-sycophancy penantang *vanity metrics* & penentu `NEXT_CYCLE.md`.

---

## Konvensi Output di Project (`docs/06-ops/`)

```text
<project-root>/docs/06-ops/<slug>/
├── notes/
│   └── 00-ops-scan.md
├── incidents/
│   └── POSTMORTEM-<YYYY-MM-DD>.md
├── OPS_PLAYBOOK.md
├── HEALTH_REVIEW.md
└── NEXT_CYCLE.md
```

---

## Instalasi

### Windows (PowerShell)
```powershell
irm https://raw.githubusercontent.com/mydev-studio/mydev-ops/main/install.ps1 | iex
```

### macOS / Linux / WSL / Git Bash
```bash
curl -fsSL https://raw.githubusercontent.com/mydev-studio/mydev-ops/main/install.sh | bash
```

### Verifikasi Script Lokal
```bash
python -m unittest discover -s scripts -p "test_*.py" -v
```
