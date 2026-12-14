#!/usr/bin/env python3
"""Unit tests for MyDev Ops scripts (detect_ops_setup.py & validate_ops.py)."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from detect_ops_setup import detect_ops_setup, format_markdown
from validate_ops import validate_ops_dir


def _write_valid_ops(ops_dir: Path, *, decision: str = "ITERATE") -> None:
    (ops_dir / "OPS_PLAYBOOK.md").write_text(
        """# OPS PLAYBOOK: Solo Invoice Tracker

## 1. Fatigue-Free Alert Routing
- Critical Sev-1 -> Telegram Push; Warning Sev-2 -> Discord digest.

## 2. Emergency Containment Commands
- Instant Rollback: `vercel rollback`
- Kill-Switch: Toggle `ENABLE_BILLING=false`

## 3. Automated Dependency Maintenance
- Renovate configured (`renovate.json`) with grouped weekly PRs.

## 4. Backup Restore & Monthly Cost Drill
- Quarterly restore test; monthly budget cap $25/mo.
""",
        encoding="utf-8",
    )

    (ops_dir / "HEALTH_REVIEW.md").write_text(
        """# HEALTH & RETENTION REVIEW

- **Uptime:** 99.96%, Error rate < 0.1%
- **Monthly Cost vs Budget:** $12/mo vs $25/mo ceiling (ON_BUDGET)
- **Retention & PRD Success Metrics:** 14/10 weekly active freelancers; 28% drop-off on invoice PDF export.
""",
        encoding="utf-8",
    )

    if decision == "ITERATE":
        next_body = """# NEXT CYCLE DECISION

- **Cycle Decision:** `ITERATE`

## Brownfield Delta Brief for Stage 1 (`mydev-plan`)
Feed into `mydev-plan` (`delta-spec`) for `invoice-tracker-v1-1`:
1. Add one-click PDF export requested by 6 paying freelancers.
"""
    elif decision == "SUNSET":
        next_body = """# NEXT CYCLE DECISION

- **Cycle Decision:** `SUNSET`

## Graceful Disposition Checklist (NIST)
- [ ] Notify users 30 days ahead and provide self-serve data export.
- [ ] Cancel active billing subscriptions and archive repository.
- [ ] Tear down PaaS/DB infrastructure to $0/mo.
"""
    else:
        next_body = f"# NEXT CYCLE DECISION\n- **Cycle Decision:** `{decision}`\n"

    (ops_dir / "NEXT_CYCLE.md").write_text(next_body, encoding="utf-8")


class TestDetectOpsSetup(unittest.TestCase):
    def test_detects_renovate_sentry_posthog_and_live_release(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "renovate.json").write_text('{"extends":["config:recommended"]}', encoding="utf-8")
            (root / "package.json").write_text(
                json.dumps({"dependencies": {"@sentry/nextjs": "8.0.0", "posthog-js": "1.200.0"}}),
                encoding="utf-8",
            )
            dep = root / "docs" / "05-deploy" / "invoice-tracker"
            dep.mkdir(parents=True)
            (dep / "RELEASE_REPORT.md").write_text("- **Release Status:** `LIVE_VERIFIED`\n", encoding="utf-8")
            (dep / "HANDOFF.md").write_text("# Handoff\n", encoding="utf-8")

            res = detect_ops_setup(root)
            self.assertEqual(res["dependency_bots"][0]["tool"], "Renovate")
            self.assertIn("Sentry", res["telemetry_sdks"])
            self.assertIn("PostHog", res["telemetry_sdks"])
            self.assertEqual(res["upstream_stage5_deploys"][0]["release_status"], "LIVE_VERIFIED")
            self.assertIn("Renovate", format_markdown(res))

    def test_detects_companion_mydev_plan_and_mybiz_research(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_ws, tempfile.TemporaryDirectory() as tmp_home:
            ws = Path(tmp_ws)
            home = Path(tmp_home)
            for pname in ("mydev-plan", "mybiz-research"):
                pdir = home / ".gemini" / "config" / "plugins" / pname
                pdir.mkdir(parents=True)
                (pdir / "plugin.json").write_text(f'{{"name":"{pname}"}}', encoding="utf-8")

            res = detect_ops_setup(ws, home_dir=home)
            self.assertTrue(res["companions"]["mydev_plan"]["installed"])
            self.assertTrue(res["companions"]["mybiz_research"]["installed"])
            md = format_markdown(res)
            self.assertIn("Companion `mydev-plan` Installed:** `yes`", md)
            self.assertIn("Companion `mybiz-research` Installed:** `yes`", md)


class TestValidateOps(unittest.TestCase):
    def test_valid_iterate_closed_loop_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ops_dir = Path(tmp)
            _write_valid_ops(ops_dir, decision="ITERATE")
            res = validate_ops_dir(ops_dir)
            self.assertEqual(res["status"], "PASS", res["errors"])
            self.assertEqual(res["metrics"]["cycle_decision"], "ITERATE")

    def test_valid_sunset_disposition_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ops_dir = Path(tmp)
            _write_valid_ops(ops_dir, decision="SUNSET")
            res = validate_ops_dir(ops_dir)
            self.assertEqual(res["status"], "PASS", res["errors"])
            self.assertEqual(res["metrics"]["cycle_decision"], "SUNSET")

    def test_iterate_without_mydev_plan_reference_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ops_dir = Path(tmp)
            _write_valid_ops(ops_dir, decision="ITERATE")
            (ops_dir / "NEXT_CYCLE.md").write_text(
                "# NEXT CYCLE\n- **Cycle Decision:** `ITERATE`\nBuild cool new stuff.\n",
                encoding="utf-8",
            )
            res = validate_ops_dir(ops_dir)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("mydev-plan" in e for e in res["errors"]))

    def test_sunset_without_disposition_checklist_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ops_dir = Path(tmp)
            _write_valid_ops(ops_dir, decision="SUNSET")
            (ops_dir / "NEXT_CYCLE.md").write_text(
                "# NEXT CYCLE\n- **Cycle Decision:** `SUNSET`\nJust turn it off.\n",
                encoding="utf-8",
            )
            res = validate_ops_dir(ops_dir)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("checklist" in e.lower() for e in res["errors"]))

    def test_postmortem_validation_enforces_5whys_and_action_ids(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ops_dir = Path(tmp)
            _write_valid_ops(ops_dir, decision="PERSIST")
            inc_dir = ops_dir / "incidents"
            inc_dir.mkdir()
            (inc_dir / "POSTMORTEM-2026-12-12.md").write_text(
                "# Postmortem\nThings broke and we fixed them.\n",
                encoding="utf-8",
            )
            res = validate_ops_dir(ops_dir)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("5 Whys" in e for e in res["errors"]))
            self.assertTrue(any("ACT-01" in e for e in res["errors"]))


if __name__ == "__main__":
    unittest.main()
