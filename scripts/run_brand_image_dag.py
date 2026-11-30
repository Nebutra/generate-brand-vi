#!/usr/bin/env python3
"""Run a Brand VI DAG by delegating to an installed generate-image skill."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def candidate_backends() -> list[Path]:
    here = Path(__file__).resolve().parent.parent
    candidates = []
    if configured := os.environ.get("GENERATE_IMAGE_SKILL"):
        candidates.append(Path(configured).expanduser())
    candidates.extend(
        [
            here.parent / "generate-image",
            Path.home() / ".gemini/skills/generate-image",
            Path.home() / ".agents/skills/generate-image",
            Path.home() / ".codex/skills/generate-image",
            Path.home() / ".claude/skills/generate-image",
        ]
    )
    return candidates


def resolve_backend() -> Path:
    for candidate in candidate_backends():
        if (candidate / "pyproject.toml").is_file() and (
            candidate / "src/generate_image"
        ).is_dir():
            return candidate.resolve()
    searched = "\n  - ".join(str(path) for path in candidate_backends())
    raise SystemExit(
        "generate-image backend not found. Set GENERATE_IMAGE_SKILL or install it at one of:\n"
        f"  - {searched}"
    )


def verify_dag_ready_for_execution(dag: Path, report: Path) -> None:
    dag_bytes = dag.read_bytes()
    dag_text = dag_bytes.decode("utf-8", errors="replace")
    if report.is_file():
        report_data = json.loads(report.read_text(encoding="utf-8"))
        actual_hash = hashlib.sha256(dag_bytes).hexdigest()
        if report_data.get("dagSha256") != actual_hash:
            raise SystemExit(
                "DAG differs from its compilation report; recompile before execution"
            )
        if report_data.get("draft") is True:
            raise SystemExit(
                "compiled DAG still contains draft placeholders; resolve the spec and recompile"
            )
        return

    # Native generate-image v3 YAML DAGs (vars / defaults / blocks / spec / multi-stage pages):
    # guard against unresolved TBD draft placeholders even without a sidecar report.
    if "TBD" in dag_text:
        raise SystemExit(
            "DAG still contains draft placeholders (TBD); resolve placeholders before execution"
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo", default=".", help="Repository containing the brand kit"
    )
    parser.add_argument(
        "--dag-file",
        default="resources/brand/brand-vi-exploration-dag.yaml",
        help="DAG path relative to --repo, or an absolute path",
    )
    parser.add_argument(
        "--output-dir",
        default="resources/brand/generated",
        help="Output directory relative to --repo, or an absolute path",
    )
    parser.add_argument(
        "--report-file",
        help="Optional compilation report path; defaults beside the DAG when present",
    )
    parser.add_argument("--provider", default="mox", help="generate-image provider")
    parser.add_argument(
        "--model",
        help="Optional generate-image model override (e.g. gpt-image-2.6-sunburst)",
    )
    parser.add_argument("--concurrency", type=int, default=4)
    parser.add_argument("--on-failure", choices=("skip", "fail-fast"), default="skip")
    parser.add_argument(
        "--stage",
        help="Execute only the named DAG stage (plus transitive upstream dependencies)",
    )
    parser.add_argument(
        "--only",
        help="Comma-separated task IDs to execute (plus transitive upstream dependencies)",
    )
    parser.add_argument(
        "--only-roots",
        action="store_true",
        help="Execute only root anchor tasks with zero upstream dependencies",
    )
    parser.add_argument(
        "--until",
        help="Execute only the subgraph required to reach the target task ID",
    )
    parser.add_argument(
        "--resume",
        action="store_true",
        help="Enable generate-image content-hash caching and descendant invalidation",
    )
    parser.add_argument(
        "--var",
        action="append",
        default=[],
        metavar="KEY=VALUE",
        help="Override a v3 DAG variable (repeatable)",
    )
    parser.add_argument(
        "--max-cost",
        type=float,
        help="Hard upfront CNY budget ceiling forwarded to generate-image",
    )
    parser.add_argument(
        "--no-gallery",
        action="store_true",
        help="Skip auto-building contact_sheet.png and gallery.html",
    )
    parser.add_argument(
        "--execute",
        action="store_true",
        help="Make real billed API calls; without this flag only a dry-run is performed",
    )
    parser.add_argument(
        "--json", action="store_true", help="Request machine-readable output"
    )
    args = parser.parse_args()

    if shutil.which("uv") is None:
        raise SystemExit("uv is required to run the generate-image backend")

    repo = Path(args.repo).expanduser().resolve()
    dag = Path(args.dag_file).expanduser()
    dag = dag if dag.is_absolute() else repo / dag
    output = Path(args.output_dir).expanduser()
    output = output if output.is_absolute() else repo / output
    if not dag.is_file():
        raise SystemExit(f"DAG file not found: {dag}")
    report = (
        Path(args.report_file).expanduser()
        if args.report_file
        else dag.with_suffix(".report.json")
    )
    report = report if report.is_absolute() else repo / report
    if args.execute:
        verify_dag_ready_for_execution(dag, report)
    output.mkdir(parents=True, exist_ok=True)

    backend = resolve_backend()
    command = [
        "uv",
        "run",
        "--project",
        str(backend),
        "--no-sync",
        "generate-image",
        "--dag-file",
        str(dag),
        "--output-dir",
        str(output),
        "--provider",
        args.provider,
        "--concurrency",
        str(args.concurrency),
        "--on-failure",
        args.on_failure,
    ]
    if args.model:
        command.extend(["--model", args.model])
    if args.stage:
        command.extend(["--stage", args.stage])
    if args.only:
        command.extend(["--only", args.only])
    if args.only_roots:
        command.append("--only-roots")
    if args.until:
        command.extend(["--until", args.until])
    if args.resume:
        command.append("--resume")
    for var_pair in args.var:
        command.extend(["--var", var_pair])
    if args.max_cost is not None:
        command.extend(["--max-cost", str(args.max_cost)])
    if args.no_gallery:
        command.append("--no-gallery")
    if not args.execute:
        command.append("--dry-run")
    if args.json:
        command.append("--json")

    print(f"generate-image backend: {backend}", file=sys.stderr)
    print(f"mode: {'execute' if args.execute else 'dry-run'}", file=sys.stderr)
    return subprocess.run(command, cwd=backend, check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
