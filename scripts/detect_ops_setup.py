#!/usr/bin/env python3
"""Post-launch operations, dependency bot & telemetry detector for MyDev Ops (Stage 6).

Python 3.9+ stdlib only. Zero external dependencies.
Detects Renovate/Dependabot configs, installed Sentry/PostHog/analytics SDKs,
upstream Stage 5 LIVE_VERIFIED deploy reports, Stage 1 PRD baselines, and
existing postmortem logs.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

DEP_BOT_FILES = [
    (".github/dependabot.yml", "Dependabot"),
    (".github/dependabot.yaml", "Dependabot"),
    ("renovate.json", "Renovate"),
    (".github/renovate.json", "Renovate"),
    ("renovate.json5", "Renovate"),
]

RELEASE_STATUS_RE = re.compile(
    r"release\s+status\*?\*?\s*:\*?\*?\s*`?(LIVE_VERIFIED|ROLLED_BACK|FAILED)`?",
    re.IGNORECASE,
)


def _read_text_safe(path: Path) -> str:
    if not path.is_file():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def detect_ops_setup(workspace: Path, home_dir: Path | None = None) -> dict[str, Any]:
    root = workspace.resolve()
    if not root.exists() or not root.is_dir():
        raise FileNotFoundError(f"Workspace path does not exist or is not a directory: {root}")

    home = (home_dir or Path.home()).resolve()

    dep_bots = [
        {"file": rel, "tool": label}
        for rel, label in DEP_BOT_FILES
        if (root / rel).is_file()
    ]

    manifest_blob = (
        _read_text_safe(root / "package.json")
        + "\n"
        + _read_text_safe(root / "pyproject.toml")
        + "\n"
        + _read_text_safe(root / "requirements.txt")
        + "\n"
        + _read_text_safe(root / "go.mod")
    ).lower()

    telemetry_sdks: list[str] = []
    for needle, label in (
        ("sentry", "Sentry"),
        ("posthog", "PostHog"),
        ("plausible", "Plausible"),
        ("opentelemetry", "OpenTelemetry"),
        ("logtail", "Logtail / Better Stack"),
        ("honeybadger", "Honeybadger"),
    ):
        if needle in manifest_blob:
            telemetry_sdks.append(label)

    stage5_deploys: list[dict[str, str]] = []
    deploy_root = root / "docs" / "05-deploy"
    if deploy_root.is_dir():
        for folder in sorted(deploy_root.iterdir()):
            if not folder.is_dir():
                continue
            rr_text = _read_text_safe(folder / "RELEASE_REPORT.md")
            m = RELEASE_STATUS_RE.search(rr_text)
            status = m.group(1).upper() if m else ("MISSING" if not rr_text else "UNKNOWN")
            stage5_deploys.append(
                {
                    "path": folder.relative_to(root).as_posix(),
                    "release_status": status,
                    "has_handoff": "yes" if (folder / "HANDOFF.md").is_file() else "no",
                }
            )

    stage1_prds: list[str] = []
    plan_root = root / "docs" / "01-plan"
    if plan_root.is_dir():
        for prd in sorted(plan_root.glob("*/PRD.md")):
            stage1_prds.append(prd.relative_to(root).as_posix())

    postmortems: list[str] = []
    ops_root = root / "docs" / "06-ops"
    if ops_root.is_dir():
        for pm in sorted(ops_root.glob("*/incidents/POSTMORTEM-*.md")):
            postmortems.append(pm.relative_to(root).as_posix())

    companions: dict[str, dict[str, Any]] = {}
    for key, plugin_name in (("mybiz_research", "mybiz-research"), ("mydev_plan", "mydev-plan")):
        found_path: Path | None = None
        for cand in (
            root / ".agents" / "plugins" / plugin_name,
            home / ".gemini" / "config" / "plugins" / plugin_name,
        ):
            if cand.is_dir() and ((cand / "plugin.json").is_file() or (cand / ".claude-plugin" / "plugin.json").is_file()):
                found_path = cand
                break
        companions[key] = {
            "installed": found_path is not None,
            "path": str(found_path) if found_path else None,
        }

    return {
        "workspace": str(root),
        "dependency_bots": dep_bots,
        "telemetry_sdks": telemetry_sdks,
        "upstream_stage5_deploys": stage5_deploys,
        "baseline_stage1_prds": stage1_prds,
        "existing_postmortems": postmortems,
        "companions": companions,
    }


def format_markdown(data: dict[str, Any]) -> str:
    lines = [
        "# Stage 6 Operations & Telemetry Scan",
        f"- **Workspace:** `{data['workspace']}`",
        "- **Dependency Automation:** "
        + (", ".join(f"{b['tool']} (`{b['file']}`)" for b in data["dependency_bots"]) or "None configured"),
        "- **Detected Telemetry / Analytics SDKs:** "
        + (", ".join(data["telemetry_sdks"]) or "None detected"),
        "- **Baseline Stage 1 PRDs (`docs/01-plan/`):** "
        + (", ".join(f"`{p}`" for p in data["baseline_stage1_prds"]) or "None"),
        f"- **Recorded Incident Postmortems:** `{len(data['existing_postmortems'])}`",
    ]
    comps = data.get("companions", {})
    lines.append(
        f"- **Companion `mydev-plan` Installed:** `{'yes' if comps.get('mydev_plan', {}).get('installed') else 'no'}`"
    )
    lines.append(
        f"- **Companion `mybiz-research` Installed:** `{'yes' if comps.get('mybiz_research', {}).get('installed') else 'no'}`"
    )
    lines.append("\n## Upstream Stage 5 Releases (`docs/05-deploy/`)")
    if not data["upstream_stage5_deploys"]:
        lines.append("- None detected")
    else:
        for d in data["upstream_stage5_deploys"]:
            lines.append(
                f"- `{d['path']}` -> Status: `{d['release_status']}` (HANDOFF: `{d['has_handoff']}`)"
            )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Detect ops automation, telemetry SDKs, and Stage 5 handoffs.")
    parser.add_argument("path", nargs="?", default=".", help="Workspace root directory (default: .)")
    parser.add_argument("--home", default=None, help="Optional home directory override")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Output format")
    args = parser.parse_args(argv)

    try:
        result = detect_ops_setup(
            Path(args.path),
            home_dir=Path(args.home) if args.home else None,
        )
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        print(format_markdown(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
