#!/usr/bin/env python3
"""Automated Quality Gate validator for MyDev Ops (Stage 6).

Python 3.9+ stdlib only. Zero external dependencies.
Validates Stage 6 deliverables (OPS_PLAYBOOK.md, HEALTH_REVIEW.md,
NEXT_CYCLE.md, plus any incidents/POSTMORTEM-*.md), checks zero placeholders,
and enforces closed-loop contracts (ITERATE -> mydev-plan Delta Spec;
SUNSET -> Graceful Disposition Checklist).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

REQUIRED_FILES = ("OPS_PLAYBOOK.md", "HEALTH_REVIEW.md", "NEXT_CYCLE.md")

PLACEHOLDER_PATTERNS = [
    (re.compile(r"\bTBD\b"), "TBD placeholder"),
    (re.compile(r"\bTODO\b"), "TODO placeholder"),
    (re.compile(r"\bFIXME\b"), "FIXME placeholder"),
    (re.compile(r"lorem\s+ipsum", re.IGNORECASE), "Lorem ipsum placeholder"),
    (
        re.compile(r"<\s*(?:slug|Project / Feature Title|YYYY-MM-DD|https://\.\.\.|exact 1-click[^>]*|PRD target)>"),
        "Unfilled template angle-bracket placeholder",
    ),
    (re.compile(r"\[\s*(?:insert|isi di sini|placeholder)[^\]]*\]", re.IGNORECASE), "Unfilled bracket placeholder"),
]

FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
ACTION_ID_RE = re.compile(r"\bACT-\d{2,}\b")


def strip_code_blocks(text: str) -> str:
    return FENCED_CODE_RE.sub("", text)


def validate_ops_dir(ops_dir: Path) -> dict[str, Any]:
    ops_dir = ops_dir.resolve()
    errors: list[str] = []
    warnings: list[str] = []

    if not ops_dir.exists() or not ops_dir.is_dir():
        return {
            "status": "FAIL",
            "ops_dir": str(ops_dir),
            "errors": [f"Ops directory does not exist: {ops_dir}"],
            "warnings": [],
            "metrics": {},
        }

    # 1. Required files check
    contents: dict[str, str] = {}
    for filename in REQUIRED_FILES:
        fpath = ops_dir / filename
        if not fpath.is_file():
            errors.append(f"Missing required artifact: {filename}")
        else:
            text = fpath.read_text(encoding="utf-8", errors="replace")
            if not text.strip():
                errors.append(f"Artifact is empty: {filename}")
            contents[filename] = text

    # 2. Placeholder check across required files
    for filename, text in contents.items():
        clean = strip_code_blocks(text)
        for pattern, label in PLACEHOLDER_PATTERNS:
            if pattern.search(clean):
                errors.append(f"{filename}: contains unresolved {label}")

    # 3. OPS_PLAYBOOK.md checks
    if "OPS_PLAYBOOK.md" in contents:
        pb = contents["OPS_PLAYBOOK.md"].lower()
        if "alert" not in pb:
            errors.append("OPS_PLAYBOOK.md: missing Alert Routing section")
        if "rollback" not in pb and "kill-switch" not in pb:
            errors.append("OPS_PLAYBOOK.md: missing Emergency Rollback / Kill-Switch section")
        if "dependabot" not in pb and "renovate" not in pb and "dependency" not in pb:
            errors.append("OPS_PLAYBOOK.md: missing Automated Dependency Maintenance section")
        if "backup" not in pb and "budget" not in pb and "cost" not in pb:
            warnings.append("OPS_PLAYBOOK.md: consider documenting Backup Restore & Monthly Cost Drill")

    # 4. HEALTH_REVIEW.md checks
    if "HEALTH_REVIEW.md" in contents:
        hr = contents["HEALTH_REVIEW.md"].lower()
        if "uptime" not in hr and "error" not in hr:
            errors.append("HEALTH_REVIEW.md: missing Uptime / Error Rate reliability metrics")
        if "cost" not in hr and "budget" not in hr:
            errors.append("HEALTH_REVIEW.md: missing Monthly Cost vs Budget check")
        if "retention" not in hr and "churn" not in hr and "success metric" not in hr:
            errors.append("HEALTH_REVIEW.md: missing Retention / Churn / PRD Success Metrics review")

    # 5. NEXT_CYCLE.md checks (Decision enum + closed-loop branch contract)
    cycle_decision = "UNKNOWN"
    if "NEXT_CYCLE.md" in contents:
        nc = contents["NEXT_CYCLE.md"]
        nc_lower = nc.lower()

        decision_match = re.search(
            r"cycle\s+decision\*?\*?\s*:\*?\*?\s*`?(PERSIST|ITERATE|PIVOT|SUNSET)`?",
            nc,
            re.IGNORECASE,
        )
        if not decision_match:
            errors.append("NEXT_CYCLE.md: missing explicit 'Cycle Decision: PERSIST | ITERATE | PIVOT | SUNSET'")
        else:
            cycle_decision = decision_match.group(1).upper()

            if cycle_decision == "ITERATE":
                if "mydev-plan" not in nc_lower and "delta-spec" not in nc_lower and "delta spec" not in nc_lower:
                    errors.append(
                        "NEXT_CYCLE.md: ITERATE decision must include a Brownfield Delta Brief referencing mydev-plan / delta-spec"
                    )
            elif cycle_decision == "SUNSET":
                if not re.search(r"-\s*\[[ xX]\]", nc):
                    errors.append("NEXT_CYCLE.md: SUNSET decision must include a checkable Graceful Disposition checklist (- [ ])")
                if "export" not in nc_lower and "billing" not in nc_lower and "archive" not in nc_lower:
                    errors.append("NEXT_CYCLE.md: SUNSET checklist must cover user data export, billing stop, or repo archive")

    # 6. Optional Postmortem validation (if any incidents exist)
    postmortem_count = 0
    inc_dir = ops_dir / "incidents"
    if inc_dir.is_dir():
        for pm in sorted(inc_dir.glob("POSTMORTEM-*.md")):
            postmortem_count += 1
            pm_text = pm.read_text(encoding="utf-8", errors="replace")
            pm_lower = pm_text.lower()
            if "root cause" not in pm_lower and "5 whys" not in pm_lower:
                errors.append(f"incidents/{pm.name}: missing Root Cause Analysis / 5 Whys section")
            if not ACTION_ID_RE.search(pm_text):
                errors.append(f"incidents/{pm.name}: missing concrete preventive action items (expected ACT-01, ...)")

    metrics = {
        "cycle_decision": cycle_decision,
        "postmortems_count": postmortem_count,
    }

    return {
        "status": "PASS" if not errors else "FAIL",
        "ops_dir": str(ops_dir),
        "errors": errors,
        "warnings": warnings,
        "metrics": metrics,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Stage 6 operations artifacts for MyDev Ops.")
    parser.add_argument("ops_dir", help="Path to docs/06-ops/<slug> directory")
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
    args = parser.parse_args(argv)

    result = validate_ops_dir(Path(args.ops_dir))

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"STATUS: {result['status']} ({result['ops_dir']})")
        if result["metrics"]:
            m = result["metrics"]
            print(
                f"METRICS: decision={m['cycle_decision']} | postmortems={m['postmortems_count']}"
            )
        if result["errors"]:
            print("\nERRORS:")
            for err in result["errors"]:
                print(f"  - {err}")
        if result["warnings"]:
            print("\nWARNINGS:")
            for warn in result["warnings"]:
                print(f"  - {warn}")

    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
