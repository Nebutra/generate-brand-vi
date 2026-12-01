#!/usr/bin/env python3
"""Compile stable Brand VI exploration or production prompts into a DAG."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

PROMPT_VERSION = "brand-vi-prompt-v2"
DEFAULT_MODEL = "gpt-image-2.6-sunburst"
DEFAULT_NEGATIVES = [
    "no logo board or contact sheet",
    "no secondary candidate",
    "no caption or generated explanatory text",
    "no watermark",
    "no mockup unless the task explicitly requests one",
    "no decorative glow, glass, bevel, extrusion, or unrelated texture",
    "no literal category pictogram or familiar trademark imitation",
]
SPREAD_NEGATIVES = [
    "no 3D open book mockup resting on a desk",
    "no curved pages, gutter shadow, or perspective tilt",
    "no boxed SaaS pricing cards",
    "no dense unreadable micro-text walls",
    "no decorative neon glow or glassmorphism",
    "no rejected candidates or internal pipeline debug labels",
    "no watermark",
]


def slug(value: str) -> str:
    result = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    if not result:
        raise ValueError(f"cannot derive an id from {value!r}")
    return result


def lines(values: list[str]) -> str:
    return (
        "; ".join(value.strip() for value in values if value.strip()) or "none supplied"
    )


def prompt_hash(prompt: str) -> str:
    return hashlib.sha256(prompt.encode("utf-8")).hexdigest()


def prompt_contract(
    *,
    task: str,
    strategy: str,
    invariants: list[str],
    reference_roles: list[str],
    mechanism: str,
    scene: str,
    negatives: list[str],
) -> str:
    sections = [
        f"TASK\n{task}",
        f"STRATEGY\n{strategy}",
        f"INVARIANT LOCK\n{lines(invariants)}",
        f"REFERENCE AUTHORITY\n{lines(reference_roles)}",
        f"ONE VARIATION MECHANISM\n{mechanism}",
        f"OUTPUT AND SCENE\n{scene}",
        f"NEGATIVE CONSTRAINTS\n{lines([*negatives, *DEFAULT_NEGATIVES])}",
    ]
    return "\n\n".join(sections)


def task_record(
    task_id: str,
    ratio: str,
    prompt: str,
    refs: list[str] | None = None,
    asset_class: str | None = None,
    stage: str | None = None,
    model: str | None = None,
) -> dict[str, Any]:
    record: dict[str, Any] = {
        "id": task_id,
        "name": task_id,
        "ratio": ratio,
        "prompt": prompt,
    }
    if stage:
        record["stage"] = stage
    if model:
        record["model"] = model
    if refs:
        record["refs"] = refs
    if asset_class:
        record["assetClass"] = asset_class
    return record


def exploration_references(
    spec: dict[str, Any],
    direction: dict[str, Any],
    asset_kind: str,
) -> tuple[list[str], list[str]]:
    entries = [
        *spec.get("explorationReferences", {}).get(asset_kind, []),
        *direction.get("references", []),
    ]
    paths = []
    roles = []
    for index, entry in enumerate(entries, start=1):
        if not isinstance(entry, dict) or not isinstance(entry.get("path"), str):
            raise ValueError(  # noqa: TRY004
                f"{asset_kind} exploration references require path/role objects"
            )
        role = entry.get("role")
        if not isinstance(role, str) or not role.strip():
            raise ValueError(f"{asset_kind} reference {entry['path']} requires a role")
        paths.append(entry["path"])
        prohibited = entry.get("prohibited", "must not be copied as client identity")
        roles.append(f"Reference {index} controls only {role}; it {prohibited}.")
    if not roles:
        roles.append(
            "No visual reference controls form at exploration stage; use only the approved strategy and operation."
        )
    return paths, roles


def validate_spec(spec: dict[str, Any], allow_placeholders: bool = False) -> None:
    if spec.get("schemaVersion") != 1:
        raise ValueError("brand image spec schemaVersion must equal 1")
    if not isinstance(spec.get("brand"), str) or not spec["brand"].strip():
        raise ValueError("brand image spec requires a brand")
    if not allow_placeholders and "TBD" in json.dumps(spec, ensure_ascii=False):
        raise ValueError(
            "brand image spec still contains TBD; resolve it or pass --allow-placeholders for a draft"
        )
    for key in ("symbolDirections", "wordmarkDirections"):
        directions = spec.get(key, [])
        if directions and len(directions) < 3:
            raise ValueError(
                f"{key} must contain at least three structurally distinct directions"
            )
        ids = [slug(str(direction.get("id", ""))) for direction in directions]
        if len(ids) != len(set(ids)):
            raise ValueError(f"{key} contains duplicate ids")


def compile_exploration(spec: dict[str, Any]) -> list[dict[str, Any]]:
    brand = spec["brand"]
    philosophy = spec.get("philosophy", "")
    invariants = spec.get("invariants", [])
    negatives = spec.get("negativeConstraints", [])
    tasks = []
    for direction in spec.get("symbolDirections", []):
        direction_id = slug(direction["id"])
        refs, reference_roles = exploration_references(spec, direction, "symbol")
        prompt = prompt_contract(
            task=f"Create exactly one isolated black-and-white symbol candidate for {brand}.",
            strategy=f"Brand philosophy: {philosophy}. Business tension: {direction['tension']}.",
            invariants=invariants,
            reference_roles=reference_roles,
            mechanism=f"Use only {direction['operation']}. Distinctive rule: {direction['distinctiveRule']}.",
            scene="One centered flat black symbol on pure white, square 1:1. No wordmark, letters, board, scene, or mockup.",
            negatives=negatives,
        )
        tasks.append(
            task_record(
                f"symbol-{direction_id}",
                "1:1",
                prompt,
                refs,
                "symbol-exploration",
            )
        )
    for direction in spec.get("wordmarkDirections", []):
        direction_id = slug(direction["id"])
        refs, reference_roles = exploration_references(spec, direction, "wordmark")
        prompt = prompt_contract(
            task=f"Create exactly one isolated custom wordmark spelling {brand} with exact readable letters.",
            strategy=f"Brand philosophy: {philosophy}. Typographic tension: {direction['tension']}.",
            invariants=invariants,
            reference_roles=[
                *reference_roles,
                "No external typeface is a form donor unless the spec explicitly approves it.",
            ],
            mechanism=f"Use only {direction['operation']}. Distinctive rule: {direction['distinctiveRule']}.",
            scene="One flat black wordmark on pure white, wide 3:1. No symbol, alphabet, board, scene, or mockup.",
            negatives=negatives,
        )
        tasks.append(
            task_record(
                f"wordmark-{direction_id}",
                "3:1",
                prompt,
                refs,
                "wordmark-exploration",
            )
        )
    return tasks


def compile_production(
    spec: dict[str, Any],
    approved_symbol: str | None,
    approved_wordmark: str | None,
) -> list[dict[str, Any]]:
    if not approved_symbol and not approved_wordmark:
        raise ValueError(
            "production stage requires --approved-symbol and/or --approved-wordmark"
        )
    brand = spec["brand"]
    invariants = spec.get("invariants", [])
    negatives = spec.get("negativeConstraints", [])
    tasks: list[dict[str, Any]] = []
    canonical_refs: list[str] = []

    if approved_symbol:
        prompt = prompt_contract(
            task=f"Create the production-clean raster master for the approved {brand} symbol.",
            strategy="Preserve the approved identity; this is cleanup, not redesign.",
            invariants=[
                *invariants,
                "preserve exact silhouette, counterforms, proportion, posture, and orientation",
            ],
            reference_roles=[
                "Reference 1 is the approved canonical symbol and controls all geometry."
            ],
            mechanism="Remove generation debris and normalize only edge clarity.",
            scene="One centered flat symbol on transparent or pure white 1:1 as specified; no wordmark or surrounding layout.",
            negatives=negatives,
        )
        tasks.append(
            task_record(
                "symbol-production-master",
                "1:1",
                prompt,
                [approved_symbol],
                "symbol-master",
            )
        )
        canonical_refs.append("@symbol-production-master")

    if approved_wordmark:
        prompt = prompt_contract(
            task=f"Create the production-clean raster master for the approved {brand} wordmark.",
            strategy="Preserve the approved lettering; this is cleanup, not a new type direction.",
            invariants=[
                *invariants,
                "preserve exact letter anatomy, spacing rhythm, terminals, and baseline",
            ],
            reference_roles=[
                "Reference 1 is the approved canonical wordmark and controls all lettering geometry."
            ],
            mechanism="Remove generation debris and normalize only edge clarity.",
            scene="One flat wordmark on transparent or pure white 3:1 as specified; no symbol or surrounding layout.",
            negatives=negatives,
        )
        tasks.append(
            task_record(
                "wordmark-production-master",
                "3:1",
                prompt,
                [approved_wordmark],
                "wordmark-master",
            )
        )
        canonical_refs.append("@wordmark-production-master")

    if approved_symbol and approved_wordmark:
        for orientation, ratio, composition in (
            (
                "horizontal",
                "3:1",
                "symbol left, wordmark right, optically balanced clear space",
            ),
            (
                "vertical",
                "1:1",
                "symbol above, wordmark below, optically balanced clear space",
            ),
        ):
            prompt = prompt_contract(
                task=f"Compose one {orientation} {brand} lockup from the approved masters.",
                strategy="Combine approved assets without redrawing either one.",
                invariants=[
                    *invariants,
                    "preserve both masters byte-faithfully in visible geometry",
                ],
                reference_roles=[
                    "Reference 1 controls symbol geometry; reference 2 controls wordmark geometry."
                ],
                mechanism=f"Use only this composition: {composition}.",
                scene=f"One flat {orientation} lockup on a plain field at {ratio}; no alternative layout or mockup.",
                negatives=negatives,
            )
            tasks.append(
                task_record(
                    f"lockup-{orientation}",
                    ratio,
                    prompt,
                    canonical_refs,
                    "lockup-master",
                )
            )

    for family in spec.get("skinFamilies", []):
        family_id = slug(family["id"])
        canonical = (
            "@symbol-production-master"
            if approved_symbol
            else "@wordmark-production-master"
        )
        ratio = family.get("ratio", "1:1" if approved_symbol else "3:1")
        anchor_prompt = prompt_contract(
            task=f"Establish a non-deliverable {family['name']} rendering anchor for {brand}.",
            strategy=family["usage"],
            invariants=[*invariants, "preserve the canonical identity"],
            reference_roles=[
                "Reference 1 controls identity geometry; the anchor may control only composition and rendering language."
            ],
            mechanism=family["anchorMechanism"],
            scene=family["scene"],
            negatives=negatives,
        )
        anchor_id = f"skin-anchor-{family_id}"
        tasks.append(
            task_record(anchor_id, ratio, anchor_prompt, [canonical], "family-anchor")
        )
        for child in family.get("children", []):
            child_id = slug(child["id"])
            child_prompt = prompt_contract(
                task=f"Create one {brand} {family['name']} skin master: {child['name']}.",
                strategy=child.get("usage", family["usage"]),
                invariants=[
                    *invariants,
                    "preserve the canonical silhouette, counterforms, proportion, and orientation",
                ],
                reference_roles=[
                    "Reference 1 controls exact identity geometry.",
                    "Reference 2 controls only family composition, light, depth, and rendering language.",
                ],
                mechanism=child["mechanism"],
                scene=family["scene"],
                negatives=negatives,
            )
            tasks.append(
                task_record(
                    f"skin-{family_id}-{child_id}",
                    ratio,
                    child_prompt,
                    [canonical, f"@{anchor_id}"],
                    "symbol-skin-master"
                    if approved_symbol
                    else "wordmark-variant-master",
                )
            )

    available_refs = {
        "symbol": "@symbol-production-master" if approved_symbol else None,
        "wordmark": "@wordmark-production-master" if approved_wordmark else None,
        "horizontal-lockup": "@lockup-horizontal"
        if approved_symbol and approved_wordmark
        else None,
        "vertical-lockup": "@lockup-vertical"
        if approved_symbol and approved_wordmark
        else None,
    }
    for application in spec.get("productionApplications", []):
        application_id = slug(application["id"])
        requested_refs = application.get(
            "references", ["symbol" if approved_symbol else "wordmark"]
        )
        refs = []
        reference_roles = []
        for index, reference_name in enumerate(requested_refs, start=1):
            reference = available_refs.get(reference_name)
            if not reference:
                raise ValueError(
                    f"application {application_id} requests unavailable reference {reference_name!r}"
                )
            refs.append(reference)
            reference_roles.append(
                f"Reference {index} is the approved {reference_name} and controls exact visible identity geometry."
            )
        application_prompt = prompt_contract(
            task=f"Create one production application for {brand}: {application['name']}.",
            strategy=application["usage"],
            invariants=[
                *invariants,
                "preserve every referenced identity master without redrawing",
            ],
            reference_roles=reference_roles,
            mechanism=application["mechanism"],
            scene=application["scene"],
            negatives=negatives,
        )
        tasks.append(
            task_record(
                f"application-{application_id}",
                application["ratio"],
                application_prompt,
                refs,
                application.get("assetClass", "brand-application"),
            )
        )
    return tasks


def compile_pages(
    spec: dict[str, Any],
    approved_symbol: str | None,
    approved_wordmark: str | None,
    palette_anchor: str | None = None,
) -> list[dict[str, Any]]:
    """Compile a multi-wave Image 2.6 Page-First Ref-DAG from spec['referencePages']."""
    if not approved_symbol and not approved_wordmark:
        raise ValueError(
            "pages stage requires --approved-symbol and/or --approved-wordmark "
            "(pre-rendered on target-ratio opaque canvases, e.g. 1500x1000 3:2)"
        )
    pages = spec.get("referencePages", [])
    if not pages:
        raise ValueError("pages stage requires a non-empty referencePages list in spec")

    brand = spec["brand"]
    philosophy = spec.get("philosophy", "")
    invariants = spec.get("invariants", [])
    negatives = [*spec.get("negativeConstraints", []), *SPREAD_NEGATIVES]

    root_refs: dict[str, tuple[str, str]] = {}
    if approved_symbol:
        root_refs["symbol"] = (
            approved_symbol,
            "controls exact canonical symbol geometry and counterform cutouts only",
        )
    if approved_wordmark:
        root_refs["wordmark"] = (
            approved_wordmark,
            "controls exact bespoke wordmark letterforms and lockup spacing only",
        )
    if palette_anchor:
        root_refs["palette"] = (
            palette_anchor,
            "controls exact tonal palette proportions and singular signal accent only",
        )

    known_page_ids: dict[str, str] = {}
    unpromoted_branched: set[str] = set()
    tasks: list[dict[str, Any]] = []
    default_ratio = spec.get("spreadRatio", "3:2")

    def resolve_refs(
        page_label: str, requested_refs: list[Any]
    ) -> tuple[list[str], list[str]]:
        refs: list[str] = []
        reference_roles: list[str] = []
        for idx, ref_entry in enumerate(requested_refs, start=1):
            if isinstance(ref_entry, dict):
                ref_key = str(ref_entry["ref"])
                custom_role = ref_entry.get("role")
            else:
                ref_key = str(ref_entry)
                custom_role = None

            if ref_key in root_refs:
                path_or_id, default_role = root_refs[ref_key]
                refs.append(path_or_id)
                reference_roles.append(
                    f"Reference {idx} ({ref_key}) {custom_role or default_role}."
                )
            else:
                clean_key = slug(ref_key.lstrip("@"))
                if clean_key in unpromoted_branched:
                    raise ValueError(
                        f"page {page_label!r} references branched parent {ref_key!r} which has no "
                        "promotedVariant yet; visually inspect sibling branches via read_file, "
                        "set promotedVariant on the parent (or reference an explicit branch id)"
                    )
                upstream_task_id = known_page_ids.get(clean_key)
                if not upstream_task_id:
                    raise ValueError(
                        f"page {page_label!r} references unknown or forward page {ref_key!r}; "
                        "order referencePages and variants topologically across waves"
                    )
                refs.append(f"@{upstream_task_id}")
                role_desc = (
                    custom_role
                    or f"inherits editorial margin grid, folio rhythm, or world continuity from {upstream_task_id} without copying its text"
                )
                reference_roles.append(
                    f"Reference {idx} (@{upstream_task_id}) {role_desc}."
                )
        return refs, reference_roles

    for page in pages:
        raw_id = slug(str(page["id"]))
        task_id = raw_id if raw_id.startswith("p") else f"page-{raw_id}"
        if task_id in known_page_ids.values() or raw_id in known_page_ids:
            raise ValueError(f"duplicate referencePages id: {page['id']!r}")

        wave = str(page.get("stage") or page.get("wave") or "w2_core_constitution")
        ratio = str(page.get("ratio") or default_ratio)
        model = str(page.get("model") or DEFAULT_MODEL)
        base_requested_refs = page.get(
            "references",
            [key for key in ("symbol", "wordmark", "palette") if key in root_refs],
        )
        variants = page.get("variants")

        if not variants:
            if not base_requested_refs:
                raise ValueError(
                    f"reference page {page['id']!r} requires at least one reference"
                )
            refs, reference_roles = resolve_refs(str(page["id"]), base_requested_refs)
            flat_canvas_scene = (
                f"Flat 2D edge-to-edge horizontal brand identity manual double-page spread ({ratio}), "
                "pure 2D graphic design layout filling 100% of the frame across left and right pages "
                "with a subtle 1px spine hairline at 50%; NOT a 3D book on a desk. "
                f"Layout & visual rhythm: {page['layout']}"
            )
            prompt = prompt_contract(
                task=f"Design flat-2D Brand VI Manual reference spread '{page['title']}' for {brand}.",
                strategy=f"Brand philosophy: {philosophy}. Spread thesis: {page['thesis']}.",
                invariants=[
                    *invariants,
                    "45–55% active architectural negative space, monumental display-to-caption scale contrast",
                ],
                reference_roles=reference_roles,
                mechanism=page.get("mechanism", page["thesis"]),
                scene=flat_canvas_scene,
                negatives=negatives,
            )
            tasks.append(
                task_record(
                    task_id=task_id,
                    ratio=ratio,
                    prompt=prompt,
                    refs=refs,
                    asset_class=page.get("assetClass", "reference-spread"),
                    stage=wave,
                    model=model,
                )
            )
            known_page_ids[raw_id] = task_id
            known_page_ids[task_id] = task_id
            continue

        if not isinstance(variants, list):
            raise ValueError(f"page {page['id']!r}: variants must be an array")

        branch_map: dict[str, str] = {}
        for v_idx, variant in enumerate(variants, start=1):
            if not isinstance(variant, dict):
                raise ValueError(
                    f"page {page['id']!r}: variants[{v_idx - 1}] must be an object"
                )
            raw_vid = slug(str(variant.get("id") or f"v{v_idx}"))
            branch_task_id = f"{task_id}--{raw_vid}"
            if branch_task_id in known_page_ids.values():
                raise ValueError(f"duplicate branch task id: {branch_task_id!r}")
            v_wave = str(variant.get("stage") or variant.get("wave") or wave)
            v_ratio = str(variant.get("ratio") or ratio)
            v_model = str(variant.get("model") or model)
            v_requested_refs = variant.get("references", base_requested_refs)
            if not v_requested_refs:
                raise ValueError(
                    f"branch {branch_task_id!r} requires at least one reference"
                )
            refs, reference_roles = resolve_refs(branch_task_id, v_requested_refs)
            v_layout = str(variant.get("layout") or page["layout"])
            v_thesis = str(variant.get("thesis") or page["thesis"])
            v_mechanism = str(
                variant.get("mechanism") or page.get("mechanism") or v_thesis
            )
            flat_canvas_scene = (
                f"Flat 2D edge-to-edge horizontal brand identity manual double-page spread ({v_ratio}), "
                "pure 2D graphic design layout filling 100% of the frame across left and right pages "
                "with a subtle 1px spine hairline at 50%; NOT a 3D book on a desk. "
                f"Layout & visual rhythm: {v_layout}"
            )
            prompt = prompt_contract(
                task=(
                    f"Design flat-2D Brand VI Manual reference spread '{page['title']}' "
                    f"(tree branch '{raw_vid}') for {brand}."
                ),
                strategy=f"Brand philosophy: {philosophy}. Spread thesis: {v_thesis}.",
                invariants=[
                    *invariants,
                    "45–55% active architectural negative space, monumental display-to-caption scale contrast",
                ],
                reference_roles=reference_roles,
                mechanism=v_mechanism,
                scene=flat_canvas_scene,
                negatives=negatives,
            )
            rec = task_record(
                task_id=branch_task_id,
                ratio=v_ratio,
                prompt=prompt,
                refs=refs,
                asset_class=str(
                    variant.get("assetClass")
                    or page.get("assetClass")
                    or "reference-spread-branch"
                ),
                stage=v_wave,
                model=v_model,
            )
            rec["branchGroup"] = task_id
            rec["branchId"] = raw_vid
            tasks.append(rec)
            branch_map[raw_vid] = branch_task_id
            known_page_ids[slug(branch_task_id)] = branch_task_id
            known_page_ids[branch_task_id] = branch_task_id

        promoted = page.get("promotedVariant")
        if promoted is not None:
            promoted_key = slug(str(promoted))
            if promoted_key not in branch_map:
                raise ValueError(
                    f"page {page['id']!r}: promotedVariant {promoted!r} not in variants {sorted(branch_map)}"
                )
            winner_id = branch_map[promoted_key]
            known_page_ids[raw_id] = winner_id
            known_page_ids[task_id] = winner_id
        else:
            unpromoted_branched.add(raw_id)
            unpromoted_branched.add(task_id)

    return tasks


def yaml_quote(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def dump_yaml(tasks: list[dict[str, Any]], stage: str = "exploration") -> str:
    output = [
        "# Compiled by compile_brand_image_dag.py for the generate-image v3 DAG engine.",
        "defaults:",
        f"  model: {yaml_quote(DEFAULT_MODEL)}",
        '  background: "opaque"',
        "tasks:",
    ]
    for task in tasks:
        output.extend(
            [
                f"  - id: {yaml_quote(task['id'])}",
                f"    name: {yaml_quote(task['name'])}",
                f"    ratio: {yaml_quote(task['ratio'])}",
            ]
        )
        if task.get("stage"):
            output.append(f"    stage: {yaml_quote(task['stage'])}")
        if task.get("model"):
            output.append(f"    model: {yaml_quote(task['model'])}")
        if task.get("refs"):
            output.append("    refs:")
            output.extend(f"      - {yaml_quote(ref)}" for ref in task["refs"])
        output.append(
            "    prompt: |-\n"
            + "\n".join(
                f"      {line}" if line else "" for line in task["prompt"].splitlines()
            )
        )
    return "\n".join(output) + "\n"


def compilation_report(
    stage: str,
    tasks: list[dict[str, Any]],
    dag_text: str | None = None,
) -> dict[str, Any]:
    branch_groups: dict[str, list[str]] = {}
    for task in tasks:
        if bg := task.get("branchGroup"):
            branch_groups.setdefault(str(bg), []).append(str(task["id"]))
    report = {
        "schemaVersion": 1,
        "stage": stage,
        "promptVersion": PROMPT_VERSION,
        "draft": any("TBD" in task["prompt"] for task in tasks),
        "taskCount": len(tasks),
        "branchGroups": branch_groups,
        "tasks": [
            {
                "id": task["id"],
                "stage": task.get("stage"),
                "assetClass": task.get("assetClass"),
                "branchGroup": task.get("branchGroup"),
                "branchId": task.get("branchId"),
                "ratio": task["ratio"],
                "refs": task.get("refs", []),
                "promptHash": prompt_hash(task["prompt"]),
            }
            for task in tasks
        ],
    }
    if dag_text is not None:
        report["dagSha256"] = hashlib.sha256(dag_text.encode("utf-8")).hexdigest()
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", required=True, type=Path)
    parser.add_argument(
        "--stage",
        choices=("exploration", "production", "pages"),
        required=True,
    )
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--approved-symbol")
    parser.add_argument("--approved-wordmark")
    parser.add_argument("--palette-anchor")
    parser.add_argument("--allow-placeholders", action="store_true")
    args = parser.parse_args()

    spec = json.loads(args.spec.read_text(encoding="utf-8"))
    validate_spec(spec, args.allow_placeholders)
    if args.stage == "exploration":
        tasks = compile_exploration(spec)
    elif args.stage == "production":
        tasks = compile_production(spec, args.approved_symbol, args.approved_wordmark)
    else:
        tasks = compile_pages(
            spec,
            args.approved_symbol,
            args.approved_wordmark,
            args.palette_anchor,
        )
    if not tasks:
        raise SystemExit(f"{args.stage} compilation produced no tasks")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    dag_text = dump_yaml(tasks, args.stage)
    args.output.write_text(dag_text, encoding="utf-8")
    report_path = args.report or args.output.with_suffix(".report.json")
    report_path.write_text(
        json.dumps(
            compilation_report(args.stage, tasks, dag_text),
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(args.output)
    print(report_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
