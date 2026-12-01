#!/usr/bin/env python3
"""Deterministic Industry-Benchmark Quality Gate for generate-brand-vi deliverables.

Pure Python 3 standard library only (zero third-party dependencies).
Audits a delivered Brand VI root directory before completion to guarantee:
  1. Flagship 4-piece suite completeness (*_BRAND_CASE_STUDY.png >= 1920px wide &
     long-scroll aspect >= 3.5x, *_BRAND_BOOK.pdf, *_BRAND_HUB.html, deliverables_package/).
  2. Bespoke outlined Bezier canonical SVGs (forbids raw OS-font <text>/<tspan> in
     symbol/emblem/wordmark/lockup SVGs and enforces real <path> geometry).
  3. True RGBA cutout transparency on *-rgba.png masters (IHDR color_type == 6 and
     transparent top-left studio background pixel).
  4. 100% delivery purity (zero leaked exploration drafts, _private_exploration
     references, rejected boards, or internal DAG/model telemetry strings).
"""

from __future__ import annotations

import argparse
import json
import re
import struct
import tempfile
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path

MARK_SVG_KEYWORDS = ("symbol", "emblem", "wordmark", "logotype", "lockup", "mark", "logo")
WORDMARK_KEYWORDS = ("wordmark", "logotype")

FORBIDDEN_FILE_PATTERNS = (
    re.compile(r"(^|[/_-])exp[_-]", re.IGNORECASE),
    re.compile(r"(^|[/_-])rejected([/_.-]|$)", re.IGNORECASE),
    re.compile(r"(^|[/_-])draft([/_.-]|$)", re.IGNORECASE),
    re.compile(r"exploration[_-]?board", re.IGNORECASE),
    re.compile(r"_private_exploration", re.IGNORECASE),
)

FORBIDDEN_TEXT_PATTERNS = (
    re.compile(r"MULTI-HOP\s+NODE", re.IGNORECASE),
    re.compile(r"DETERMINISTIC\s+COMPOSITE", re.IGNORECASE),
    re.compile(r"EXPLORATION\s+BOARD", re.IGNORECASE),
    re.compile(r"_private_exploration", re.IGNORECASE),
    re.compile(r"gpt-image-2\.6", re.IGNORECASE),
    re.compile(r"FORBIDDEN\s+HYPE", re.IGNORECASE),
    re.compile(r"deliverables_package/", re.IGNORECASE),
    re.compile(r"淘汰候选|草稿拼版|禁用浮夸营销词"),
)


def parse_png_header_and_top_left_alpha(path: Path) -> tuple[int, int, int, int | None] | None:
    """Return (width, height, color_type, top_left_alpha) using stdlib struct + zlib."""
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if len(data) < 33 or not data.startswith(b"\x89PNG\r\n\x1a\n"):
        return None
    offset = 8
    width = height = color_type = bit_depth = interlace = -1
    idat_chunks: list[bytes] = []
    while offset + 8 <= len(data):
        length = struct.unpack(">I", data[offset : offset + 4])[0]
        chunk_type = data[offset + 4 : offset + 8]
        chunk_data = data[offset + 8 : offset + 8 + length]
        offset += 12 + length
        if chunk_type == b"IHDR" and len(chunk_data) >= 13:
            width, height, bit_depth, color_type, _, _, interlace = struct.unpack(
                ">IIBBBBB", chunk_data[:13]
            )
        elif chunk_type == b"IDAT":
            idat_chunks.append(chunk_data)
            if sum(len(c) for c in idat_chunks) >= 65536:
                break
        elif chunk_type == b"IEND":
            break
    if width <= 0 or height <= 0:
        return None
    top_left_alpha: int | None = None
    if color_type == 6 and bit_depth == 8 and interlace == 0 and idat_chunks:
        try:
            decomp = zlib.decompressobj()
            raw = decomp.decompress(b"".join(idat_chunks), 5)
            if len(raw) >= 5:
                filter_type = raw[0]
                # On row 0, Sub(1), Up(2), Average(3), and Paeth(4) have prior=0, up=0 -> raw byte equals Recon!
                if filter_type in (0, 1, 2, 3, 4):
                    top_left_alpha = raw[4]
        except zlib.error:
            top_left_alpha = None
    return width, height, color_type, top_left_alpha


def audit_canonical_svg(svg_path: Path) -> list[str]:
    errors: list[str] = []
    try:
        root = ET.parse(svg_path).getroot()
    except (ET.ParseError, OSError) as exc:
        return [f"{svg_path.name}: invalid SVG XML ({exc})"]
    if not root.tag.endswith("svg"):
        errors.append(f"{svg_path.name}: root element is not <svg>")
    if not root.get("viewBox"):
        errors.append(f"{svg_path.name}: missing viewBox attribute")

    tags = [el.tag.rsplit("}", 1)[-1] for el in root.iter()]
    stem_lower = svg_path.stem.lower()
    if any(k in stem_lower for k in MARK_SVG_KEYWORDS):
        if "text" in tags or "tspan" in tags:
            errors.append(
                f"{svg_path.name}: OS-font <text>/<tspan> forbidden in canonical mark/wordmark SVG; "
                "must be outlined bespoke Bezier <path> geometry"
            )
        vector_tags = {"path", "polygon", "circle", "rect", "ellipse", "polyline"}
        if not any(t in vector_tags for t in tags):
            errors.append(f"{svg_path.name}: contains no vector shape elements")
    if any(k in stem_lower for k in WORDMARK_KEYWORDS):
        path_d_len = sum(
            len(el.get("d", ""))
            for el in root.iter()
            if el.tag.rsplit("}", 1)[-1] == "path"
        )
        if path_d_len < 200:
            errors.append(
                f"{svg_path.name}: bespoke wordmark SVG path data too trivial ({path_d_len} chars < 200); "
                "trace genuine custom CJK/Latin letterforms"
            )
    return errors


def count_pdf_pages(pdf_path: Path) -> tuple[bool, int]:
    try:
        raw = pdf_path.read_bytes()
    except OSError:
        return False, 0
    if not raw.startswith(b"%PDF-"):
        return False, 0
    pages = len(re.findall(rb"/Type\s*/Page\b", raw))
    return True, pages


def audit_delivery_root(
    root: Path,
    min_case_width: int = 1920,
    min_case_aspect: float = 3.5,
    min_pdf_pages: int = 6,
) -> tuple[list[str], dict[str, object]]:
    errors: list[str] = []
    summary: dict[str, object] = {"root": str(root)}
    if not root.is_dir():
        return [f"delivery root not found: {root}"], summary

    pkg_dir = root / "deliverables_package"
    search_root = pkg_dir if pkg_dir.is_dir() else root

    # 1. Case-Study Long Scroll check
    case_candidates = sorted(
        set(root.glob("*CASE_STUDY*.png")) | set(search_root.glob("*CASE_STUDY*.png"))
    )
    if not case_candidates:
        errors.append("missing flagship Behance long scroll (*_BRAND_CASE_STUDY.png)")
    else:
        cs_path = case_candidates[0]
        parsed = parse_png_header_and_top_left_alpha(cs_path)
        if parsed is None:
            errors.append(f"{cs_path.name}: invalid PNG file")
        else:
            w, h, _, _ = parsed
            summary["caseStudy"] = {"file": cs_path.name, "width": w, "height": h}
            if w < min_case_width:
                errors.append(
                    f"{cs_path.name}: width {w}px < benchmark minimum {min_case_width}px"
                )
            if (h / max(w, 1)) < min_case_aspect:
                errors.append(
                    f"{cs_path.name}: height/width ratio {h / max(w, 1):.2f} < {min_case_aspect} "
                    "(must be a multi-section Case-Study long scroll)"
                )

    # 2. Brand Book PDF check
    pdf_candidates = sorted(
        set(root.glob("*BRAND_BOOK*.pdf"))
        | set(root.glob("*MANUAL*.pdf"))
        | set(search_root.glob("*BRAND_BOOK*.pdf"))
    )
    if not pdf_candidates:
        errors.append("missing flagship Monograph PDF (*_BRAND_BOOK.pdf)")
    else:
        pdf_path = pdf_candidates[0]
        valid_pdf, page_count = count_pdf_pages(pdf_path)
        summary["brandBookPdf"] = {"file": pdf_path.name, "pages": page_count}
        if not valid_pdf:
            errors.append(f"{pdf_path.name}: invalid PDF header")
        elif page_count < min_pdf_pages:
            errors.append(
                f"{pdf_path.name}: only {page_count} page(s) < minimum {min_pdf_pages}"
            )

    # 3. Interactive Brand Hub HTML check
    hub_candidates = sorted(
        set(root.glob("*BRAND_HUB*.html")) | set(search_root.glob("*BRAND_HUB*.html"))
    )
    if not hub_candidates:
        errors.append("missing flagship Interactive Web Hub (*_BRAND_HUB.html)")
    else:
        hub_path = hub_candidates[0]
        hub_text = hub_path.read_text(encoding="utf-8", errors="replace")
        summary["brandHubHtml"] = {"file": hub_path.name, "bytes": len(hub_text.encode("utf-8"))}
        if len(hub_text) < 1024:
            errors.append(f"{hub_path.name}: HTML hub suspiciously small ({len(hub_text)} chars)")
        for pat in FORBIDDEN_TEXT_PATTERNS:
            if match := pat.search(hub_text):
                errors.append(
                    f"{hub_path.name}: forbidden draft/telemetry string {match.group(0)!r}"
                )

    # 4. Canonical SVGs & Wordmark check
    canon_dir = search_root / "canonical"
    svg_files = sorted(canon_dir.glob("*.svg")) if canon_dir.is_dir() else sorted(search_root.rglob("*.svg"))
    summary["canonicalSvgCount"] = len(svg_files)
    if not svg_files:
        errors.append("no canonical .svg vector masters found in deliverables package")
    else:
        has_wordmark_svg = any(
            any(k in p.stem.lower() for k in WORDMARK_KEYWORDS) for p in svg_files
        )
        if not has_wordmark_svg:
            errors.append(
                "missing bespoke canonical wordmark .svg (*-wordmark-*.svg); "
                "do not rely on raw OS system fonts for the brand logotype"
            )
        for svg_p in svg_files:
            errors.extend(audit_canonical_svg(svg_p))

    # 5. RGBA Cutout Integrity check
    rgba_files = sorted(search_root.rglob("*-rgba.png"))
    summary["rgbaCutoutCount"] = len(rgba_files)
    for rgba_p in rgba_files:
        parsed = parse_png_header_and_top_left_alpha(rgba_p)
        if parsed is None:
            errors.append(f"{rgba_p.name}: invalid PNG")
            continue
        _, _, color_type, top_left_alpha = parsed
        if color_type != 6:
            errors.append(
                f"{rgba_p.name}: expected RGBA PNG (color_type=6), got color_type={color_type}"
            )
        elif top_left_alpha is not None and top_left_alpha > 10:
            errors.append(
                f"{rgba_p.name}: top-left studio corner pixel is opaque (alpha={top_left_alpha}); "
                "run exterior + interior-pocket flood-fill RGBA keying"
            )

    # 6. Package Purity & Manifest check
    manifest_path = search_root / "brand-asset-manifest.json"
    if not manifest_path.is_file():
        errors.append("missing brand-asset-manifest.json in deliverables package")
    else:
        try:
            manifest_raw = manifest_path.read_text(encoding="utf-8")
            json.loads(manifest_raw)
            for pat in FORBIDDEN_TEXT_PATTERNS:
                if match := pat.search(manifest_raw):
                    errors.append(
                        f"brand-asset-manifest.json: forbidden telemetry/draft string {match.group(0)!r}"
                    )
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"brand-asset-manifest.json: invalid JSON ({exc})")

    for file_p in sorted(search_root.rglob("*")):
        if not file_p.is_file() or file_p.name.startswith("."):
            continue
        rel_posix = file_p.relative_to(search_root).as_posix()
        for pat in FORBIDDEN_FILE_PATTERNS:
            if pat.search(rel_posix):
                errors.append(
                    f"deliverables package purity violation (draft/rejected file leaked): {rel_posix}"
                )
                break

    return errors, summary


def _make_minimal_png(width: int, height: int, rgba: tuple[int, int, int, int]) -> bytes:
    """Create a tiny valid RGBA PNG using only stdlib struct + zlib for self-test."""
    def chunk(ctype: bytes, cdata: bytes) -> bytes:
        crc = zlib.crc32(ctype + cdata) & 0xFFFFFFFF
        return struct.pack(">I", len(cdata)) + ctype + cdata + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    # Build minimal scanlines: 1 pixel row repeated via zlib (super fast even for large dimensions if small width/height, so use compact dims with custom min thresholds or 64x256 in self-test? Even better: 40x160 or real 1920x6800? Wait: 1920*4 = 7680 zero bytes * 6800 = 52MB uncompressed, compresses in ~40ms, or 40ms is tiny, let's check!)
    row = b"\x00" + bytes(rgba) * width
    raw = row * height
    idat = zlib.compress(raw, level=1)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")


def self_test() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        good = Path(tmp) / "good"
        canon = good / "deliverables_package" / "canonical"
        canon.mkdir(parents=True)

        # Valid 1920x6800 Case Study PNG (compresses to ~15 KB in ~25ms at level 1)
        (good / "DEMO_BRAND_CASE_STUDY.png").write_bytes(
            _make_minimal_png(1920, 6800, (11, 12, 15, 255))
        )
        # Valid 6-page PDF stub
        pdf_pages = b"\n".join(b"<< /Type /Page >>" for _ in range(6))
        (good / "DEMO_BRAND_BOOK.pdf").write_bytes(b"%PDF-1.7\n" + pdf_pages + b"\n%%EOF\n")
        # Valid HTML Hub
        (good / "DEMO_BRAND_HUB.html").write_text(
            "<!DOCTYPE html><html><body>" + ("<section>Clean Brand Showcase</section>" * 40) + "</body></html>",
            encoding="utf-8",
        )
        # Valid outlined symbol + bespoke wordmark SVGs
        (canon / "demo-emblem.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><path d="M10 10 H90 V90 H10 Z"/></svg>',
            encoding="utf-8",
        )
        long_d = "M10 10 C20 20, 40 20, 50 10 " * 12
        (canon / "demo-wordmark-horizontal.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 120"><path d="{long_d}"/></svg>',
            encoding="utf-8",
        )
        # Valid transparent RGBA cutout
        (canon / "demo-ip-rgba.png").write_bytes(_make_minimal_png(16, 16, (0, 0, 0, 0)))
        (good / "deliverables_package" / "brand-asset-manifest.json").write_text(
            json.dumps({"brand": "Demo", "deliverables": []}), encoding="utf-8"
        )

        good_errors, _ = audit_delivery_root(good)
        if good_errors:
            print("audit self-test good fixture failed:", good_errors)
            return 1

        # Degraded fixture: OS-font <text> wordmark, small case study, opaque *-rgba.png, leaked draft & telemetry
        bad = Path(tmp) / "bad"
        bad_canon = bad / "deliverables_package" / "canonical"
        bad_canon.mkdir(parents=True)
        (bad / "BAD_BRAND_CASE_STUDY.png").write_bytes(_make_minimal_png(1200, 800, (255, 255, 255, 255)))
        (bad / "BAD_BRAND_BOOK.pdf").write_bytes(b"%PDF-1.7\n<< /Type /Page >>\n%%EOF\n")
        (bad / "BAD_BRAND_HUB.html").write_text(
            "<!DOCTYPE html><html><body>EXPLORATION BOARD · MULTI-HOP NODE" + ("x" * 1200) + "</body></html>",
            encoding="utf-8",
        )
        (bad_canon / "bad-wordmark-horizontal.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 80"><text font-family="Songti SC">品牌</text></svg>',
            encoding="utf-8",
        )
        (bad_canon / "bad-ip-rgba.png").write_bytes(_make_minimal_png(16, 16, (255, 255, 255, 255)))
        (bad_canon / "exp_draft_logo.png").write_bytes(_make_minimal_png(8, 8, (0, 0, 0, 255)))
        (bad / "deliverables_package" / "brand-asset-manifest.json").write_text("{}", encoding="utf-8")

        bad_errors, _ = audit_delivery_root(bad)
        expected_substrings = [
            "width 1200px < benchmark minimum",
            "only 1 page(s)",
            "EXPLORATION BOARD",
            "OS-font <text>/<tspan> forbidden",
            "top-left studio corner pixel is opaque",
            "purity violation",
        ]
        for sub in expected_substrings:
            if not any(sub in err for err in bad_errors):
                print(f"audit self-test missed expected error {sub!r}; got: {bad_errors}")
                return 1

    print("benchmark quality audit self-test passed")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", help="Path to Brand VI delivery root directory")
    parser.add_argument("--min-case-width", type=int, default=1920)
    parser.add_argument("--min-case-aspect", type=float, default=3.5)
    parser.add_argument("--min-pdf-pages", type=int, default=6)
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--self-test", action="store_true", help="Run built-in benchmark audit fixtures")
    args = parser.parse_args()

    if args.self_test:
        return self_test()
    if not args.root:
        parser.error("root directory is required unless --self-test is passed")

    errors, summary = audit_delivery_root(
        Path(args.root).expanduser().resolve(),
        min_case_width=args.min_case_width,
        min_case_aspect=args.min_case_aspect,
        min_pdf_pages=args.min_pdf_pages,
    )
    payload = {"ok": not errors, **summary, "errors": errors}
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    elif errors:
        print(f"BENCHMARK AUDIT FAILED ({len(errors)} violation(s)):")
        for err in errors:
            print(f"  - {err}")
    else:
        print(
            f"BENCHMARK AUDIT PASSED: {summary.get('caseStudy')} | "
            f"{summary.get('brandBookPdf')} | SVGs={summary.get('canonicalSvgCount')} | "
            f"RGBA={summary.get('rgbaCutoutCount')}"
        )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
