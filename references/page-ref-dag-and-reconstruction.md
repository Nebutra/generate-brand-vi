# Image 2.6 Page-First Ref-DAG & Vision-Read Structured Reconstruction

> **Why this workflow replaces blind HTML/CSS book layout:**
> Coding a 20–36 page Brand VI Manual directly in raw HTML/CSS from an LLM's imagination reliably degrades into stiff web-dashboard boxes, uniform borders, and programmer-style spacing — getting *worse* as page count increases.
>
> Conversely, **GPT Image 2.6 (`gpt-image-2.6-sunburst` / `gpt-image-2.6-flare`)** possesses strong native editorial graphic-design sensibility (asymmetric Swiss grids, monumental typographic scale contrast, negative-space tension, diagram composition, and art-directed photography), while deterministic vector/HTML/PDF tooling excels at **crisp selectable text, exact `.svg` geometry, and reproducible tokens**.
>
> Therefore, `generate-brand-vi` separates Brand Book & System creation into **two strictly ordered stages** built atop the general-purpose `generate-image` v3 DAG engine:
> 1. **Stage A · Image 2.6 Page-First Multi-Hop Ref-DAG:** Focus exclusively on **Content Design**, **Editorial Spread Prompt Design**, and **Multi-Hop DAG `--ref` Relationships** to generate **all Brand VI spreads as flat 2D visual reference pages** wave-by-wave.
> 2. **Stage B · Vision-Read Structured Reconstruction:** Call multimodal `read` on each approved reference spread image and **structurally reconstruct** its solved composition, proportions, grid rules, and imagery into vector-sharp PDF/HTML/SVG/token deliverables.

---

## 0. Clean Boundary Between `generate-brand-vi` and `generate-image`

Keep responsibilities strictly decoupled:

- **`generate-image` (General-Purpose Scalable Image & DAG Engine):**
  Owns provider routing (`gpt-image-2.6-sunburst` / `flare`), v3 `--dag-file` scheduling (`vars`, `defaults`, `blocks`, `spec`, `matrix`, `foreach`), multi-parent `refs: ["@a", "@b"]`, staged wave execution (`--stage`, `--only`, `--until`), content-hash caching and descendant invalidation (`--resume`), board auto-slicing (`grid:`), zero-cost local Chromium rendering (`kind: render`), SVG tracing (`trace_svg: true`), vertical/horizontal stitching (`kind: stitch`), and visual QA sheets (`contact_sheet.png`, `gallery.html`).
- **`generate-brand-vi` (Brand Strategy, VI Architecture & Reconstruction Layer):**
  Owns brand discovery, strategy & verbal engineering, autonomous 90+ Pool mark derivation, 5-layer composable VI scope, **Book/Spread Content Design**, **Editorial Prompt Engineering**, **Multi-Hop Brand Ref-DAG Topology**, **Vision-Read Structured Reconstruction**, canonical `.svg` / DTCG `tokens.json` / icon packaging, and repository integration — invoking `generate-image` via `scripts/run_brand_image_dag.py` (or `uv run generate-image --dag-file`) rather than reimplementing image/DAG mechanics.

---

## 1. Stage A · Image 2.6 Page-First Multi-Hop Ref-DAG

During Stage A, **do not write Brand Manual HTML/CSS layout code.** Concentrate 100% of effort on three pillars:

### Pillar 1 · Content Design (Book-Scale Architectural Scope)

1. **Book-Scale Completeness Derived From Essence:**
   Include every module genuinely coupled to the brand's core across **L0 Strategy & Verbal**, **L1 Core Visual Constitution** (Symbol, Wordmark, Color Ratios + WCAG, Typography Scale, Layout Programme), **L2 Expression Engines** (Dual Auxiliary Graphic Motifs, Technical Iconography, Photography/CMF Direction, Motion Physics), and **L3–L4 Real-World Touchpoints** (Digital Product UI + Tokens, Release/Social Cards, Desktop/Mobile Context, Industrial Hardware CMF, Print Stationery & Monographs, Onboarding/Carry, Summit/Event Collateral, HQ Spatial & Wayfinding, Keynote Stage, Production Colophon).
2. **One Coherent Thesis Per Double-Page Spread:**
   Design an authentic 20–30+ spread sequence where each `3:2` (or `16:9`) double-page spread carries **one clear visual proposition** with `45%–55%` active negative space.
3. **Alternate Five Editorial Spread Tempos (Never Repeat One Template):**
   - *Split-Polarity Contrast Spread* (e.g., 42/58 or 50/50 dark/light division);
   - *Swiss Engineering Blueprint Spread* (drafting hairlines, clearspace `2x`, optical scale ladder, 4×4 icon grid);
   - *Monumental Typographic / Color Field Spread* (oversized display specimen, edge-to-edge Albers/Vignelli color columns);
   - *Native Product UI / Digital Ecosystem Spread* (full-bleed product interface + token rail, social/poster showcase);
   - *Asymmetric Edge-Bleed Photography + Spec Spread* (60–72% art-directed studio/architectural photo paired with a calm editorial column or bar).
4. **Zero Performative Meta-Pages & Zero Draft Leakage:**
   Never include rejected exploration candidates, internal pipeline/DAG telemetry labels, or performative "Ablation Proof / Anti-Blanding Audit" chapters inside the book.

### Pillar 2 · Editorial Spread Prompt Design (6 Golden Rules for `gpt-image-2.6`)

Use `gpt-image-2.6-sunburst` as the default model for precision editorial grids, typography specimens, blueprints, UI spreads, and multi-ref synthesis (`gpt-image-2.6-flare` is optional for pure atmospheric photography plates). Enforce six prompt rules on every spread:

1. **Flat 2D Edge-to-Edge Spread Canvas Lock (Ban 3D Book-on-Table Mockups):**
   Every spread prompt MUST lock a **pure 2D graphic design canvas** filling 100% of the frame (with at most a whisper-thin 1px vertical spine hairline at `x = 50%`) and explicitly ban *"3D open book mockup resting on a desk, curved pages, gutter shadow, page-edge thickness, perspective tilt."* That dedicates 100% of pixels to page design and yields distortion-free 2D geometry for Stage B reconstruction.
2. **Target-Ratio Opaque Anchor Pre-Padding (`Wave 0`, `kind: render`, ¥0):**
   - **Aspect-ratio rule:** On `mox` and similar edit endpoints, **the first `--ref` image's aspect ratio overrides `-r`**. Feeding a `1:1` (`1024×1024`) symbol PNG into a `3:2` spread task pulls the generated page into a `1:1` square.
   - **RGBA alpha rule:** Never pass a `--background transparent` RGBA PNG as `--ref` (dark strokes over `(0,0,0,0)` alpha flatten onto black).
   - **Mandatory fix:** In `stage: w0_anchors`, use local `kind: render` (`width: 1500, height: 1000` for `3:2`, or `1600×900` for `16:9`, opaque `#FFFFFF` background, ¥0 cost) to render canonical symbol, wordmark lockups, and palette proportion bars at the **exact target spread ratio**. Every downstream node then inherits exact spread proportions automatically.
3. **Explicit Orthogonal Reference Role Binding:**
   When a task consumes 2–6 upstream `refs:`, state what each reference governs in the opening sentence of `subject:` — e.g.:
   - `Reference 1 (@w0_symbol_3x2)` → exact symbol silhouette & counterform cutout only;
   - `Reference 2 (@w0_wordmark_3x2)` → exact bespoke CJK/Latin wordmark letterforms & lockup spacing;
   - `Reference 3 (@p02_index_grid)` → interior book margin grid, 1px hairline weight, and bottom folio rhythm (do NOT copy its text);
   - `Reference 4 (@p04_material_world)` → Kelvin daylight temperature, concrete/metal/paper surface truth;
   - `Reference 5 (@p12_auxiliary_graphics)` → auxiliary graphic motif applied onto physical/event collateral.
4. **Monumental Scale Contrast & Copy Restraint:**
   Place exact short Chinese/English display headlines, chapter numbers, and key callout metrics inside quotes (`"02"`, `"视觉系统总览 · INDEX"`, `"1.42 ms"`). Keep body copy concise (2–3 calm lines, never dense walls of tiny paragraphs), because Stage B replaces body/spec text with crisp selectable typography.
5. **Anti-Seesaw Subject-Native Register Lock:**
   Encode all 5 register axes from `references/aesthetic-art-direction.md` directly inside shared `blocks:` (typography skeleton, chromatic temperature + singular signal accent ratio, Kelvin lighting, material vocabulary, layout grammar) and ban opposite-category tropes in `blocks.negatives`.
6. **Single-Story Clarity on Physical/Spatial Spreads:**
   Even when a Wave-4 node references 5–6 upstream parents, stage **1–2 cohesive hero artifacts** with prime-lens optical realism (`50mm/85mm`), never a crowded 7-item tabletop dump.

### Pillar 3 · Multi-Hop DAG Ref Topology (`Wave 0 → Wave 4`)

Structure the page DAG into **5 topological waves** (`--stage`) so foundational visual DNA locks first and cascades cleanly across 4–6 hops:

```text
Wave 0 (w0_anchors, local kind:render, ¥0)
  ├── w0_symbol_3x2      (approved symbol centered on 1500×1000 opaque white)
  ├── w0_wordmark_3x2    (approved horizontal + stacked lockups on 1500×1000 opaque white)
  └── w0_palette_3x2     (canonical tonal proportion columns on 1500×1000 opaque white)
        │
        ▼
Wave 1 (w1_master_dna — inspect & approve via read_file BEFORE Wave 2!)
  ├── p01_cover          <- [w0_symbol_3x2, w0_wordmark_3x2, w0_palette_3x2]
  ├── p02_index_grid     <- [p01_cover, w0_symbol_3x2, w0_palette_3x2]        (Master Editorial Grid)
  └── p04_material_world <- [w0_symbol_3x2, w0_palette_3x2, p01_cover]        (Master CMF & Kelvin World)
        │
        ▼
Wave 2 (w2_core_constitution — Philosophy, Verbal, Blueprint, Wordmarks, Polarity, Color, Type, Grid)
  ├── p03..p08           <- [w0_*, p02_index_grid, p01_cover]
  ├── p09_color_system   <- [w0_palette_3x2, p02_index_grid, p04_material_world]
  ├── p10_typography     <- [w0_wordmark_3x2, p02_index_grid, p09_color_system]
  └── p11_layout_grammar <- [p01_cover, p02_index_grid, p09_color_system, p10_typography]
        │
        ▼
Wave 3 (w3_expression_digital — Auxiliary Graphics, Icons, Release Cards, Console UI, Workspace, Mobile, Motion)
  ├── p12_aux_graphics   <- [w0_symbol_3x2, p06_blueprint, p09_color_system, p11_layout_grammar]
  ├── p13_icon_system    <- [w0_symbol_3x2, p06_blueprint, p10_typography, p02_index_grid]
  ├── p14_release_cards  <- [w0_symbol_3x2, w0_wordmark_3x2, p11_layout_grammar, p12_aux_graphics, p10_typography]
  ├── p15_console_ui     <- [w0_symbol_3x2, w0_wordmark_3x2, p09_color_system, p10_typography, p13_icon_system]
  └── p16..p18           <- [p15_console_ui, p04_material_world, p02_index_grid, ...]
        │
        ▼
Wave 4 (w4_physical_spatial — Hardware CMF, Print/Monograph, Onboarding, Summit, HQ Spatial, Keynote & Colophon)
  └── p19..p24           <- 4–6 parent synthesis across [w0_*, p01, p02, p04, p12, p14, p19]
```

#### Staged Execution & Selective Rerun Commands

Execute wave-by-wave via `scripts/run_brand_image_dag.py` (which forwards directly to `generate-image`):

```bash
# 1. Free dry-run validation (checks acyclic graph, task count, and estimated cost)
python3 scripts/run_brand_image_dag.py --dag-file brand-pages-ref-dag.yaml --output-dir ref_pages

# 2. Render Wave 0 (¥0 local 3:2 anchors) + Wave 1 Master DNA spreads, then inspect with read_file!
python3 scripts/run_brand_image_dag.py --dag-file brand-pages-ref-dag.yaml --output-dir ref_pages \
  --stage w1_master_dna --resume --execute

# 3. Advance wave-by-wave after visual QA (--resume caches upstream waves at ¥0)
python3 scripts/run_brand_image_dag.py --dag-file brand-pages-ref-dag.yaml --output-dir ref_pages \
  --stage w2_core_constitution --resume --execute
python3 scripts/run_brand_image_dag.py --dag-file brand-pages-ref-dag.yaml --output-dir ref_pages \
  --stage w3_expression_digital --resume --execute
python3 scripts/run_brand_image_dag.py --dag-file brand-pages-ref-dag.yaml --output-dir ref_pages \
  --stage w4_physical_spatial --resume --execute

# 4. Surgically regenerate any single spread that drifted without touching accepted siblings
python3 scripts/run_brand_image_dag.py --dag-file brand-pages-ref-dag.yaml --output-dir ref_pages \
  --only p12_aux_graphics --execute
```

---

## 2. Stage B · Vision-Read → Structured Reconstruction

Once all `image 2.6` reference spreads (`p01..pN`) pass full-resolution visual QA, convert them from **pixel reference blueprints** into **production-grade structured deliverables** (`BRAND_BOOK.pdf`, self-contained `BRAND_HUB.html`, canonical `.svg` vectors, W3C DTCG `tokens.json` / `tokens.css`, platform icon ramp):

### Step-by-Step Reconstruction Protocol

1. **Multimodal Visual Decomposition (`read_file` Every Reference Page):**
   Inspect each generated reference spread (`p01..pN`) in batches via `read_file` and record its exact visual layout specification before writing any HTML/CSS/SVG:
   - **Canvas & Column Geometry:** Exact split ratios (e.g., `42% obsidian left / 58% white right`, `68% full-bleed photo left / 32% spec column right`, `2×2 zero-gap quadrant matrix`), outer margin percentages, and 1px hairline coordinates (`top`, `bottom`, `spine`).
   - **Typographic Scale & Contrast:** Exact hierarchy between monumental display numerals/titles, tracked monospace kickers, concise 2–3 line prose blocks, tabular spec rows, and bottom `P.01 / P.02` folios.
   - **Diagram & Vector Anatomy:** Exact drafting callouts (`45°` axis, `2x` clearspace frame, Bezier easing plot, 4×4 24px icon grid, color proportion bars).
2. **Asset Layer Separation (Vectors + Crisp Type + Clean Photographic Plates):**
   - **Identity Marks & Diagrams:** Always inject the **true canonical `.svg` paths** (`fill-rule="evenodd"`, bespoke wordmark vectors, crisp inline SVG drafting lines/icons) — never crop low-res rasterized logos out of a spread image.
   - **Typography & Copy:** Render all Chinese/English headlines, body copy, token names, hex codes, and folios as **real selectable DOM/PDF typography** calibrated to the exact visual weight, tracking, and placement seen in the `image 2.6` reference spread.
   - **Photographic & Material Regions:** For photographic halves/plates (e.g., `p04` concrete & CNC aluminum, `p16` workspace, `p19` hardware node, `p20` stationery/monograph, `p22` summit pass, `p23` HQ lobby), either crop the clean text-free photographic region at full resolution OR generate a dedicated full-resolution text-free photographic plate referenced from that spread (`--ref ref_pages/p19_compute_hardware_cmf.png`) so embedded photography has maximum pixel density and zero baked-in caption artifacts.
3. **Side-by-Side Parity Audit (Reference Image vs. Reconstructed PDF Page):**
   - Render the structured book to PDF (`generate_image.render.render_html_to_pdf`) and rasterize every PDF page (`pdftoppm -png -r 120`).
   - Visually compare (`read_file`) the reconstructed PDF pages against the `image 2.6` reference spreads:
     - Check that **zero layout regression** occurred (did not collapse dramatic asymmetric splits back into timid centered boxes or padded gray cards);
     - Check **zero typography defects** (no single-character widows/orphans, no overlapping SVG labels, high-contrast folios over photographic corners);
     - Check **100% delivery purity** (zero rejected exploration files, zero internal DAG/model/stage strings).
4. **Anti-Degradation Benchmark Quality Gate (Style ≠ Quality — Ban Sparse HTML Wireframes & Smudge Patches):**
   - **Never confuse minimalism or cultural restraint with low craft density ("假极简、真单薄"):** Typing a brand's core Chinese/Latin logotype in default OS system fonts (`Songti SC`, `PingFang SC`, `Georgia`) over bare flat-colored CSS divs and thin `1px` borders looks like an unfinished student wireframe, NOT an agency identity. Always render core brand logotypes as **true bespoke engineered/traced `.svg` vector artwork**, and maintain **multi-layer Behance-Featured / top-studio visual density** (rich dark/light/accent ground contrast, subtle oversized typographic watermarks, precision Bento/modular elevation, and breakout alpha-cutout or prime-lens studio hero imagery).
   - **Zero rectangular smudge patching:** Never paste resized rectangular background strips over directional lighting or textured photographs (`heal_band` box smudges). Use clean text-free photographic plates, exact edge-bleed crops, or deterministic corner flood-fill RGBA cutouts (`1:1` pure `#FFFFFF` studio master → anti-aliased alpha).
   - **Full-spectrum commercial asset richness:** For media, consumer, entertainment, cultural, and IP-capable brands, pair the Monograph PDF (`BRAND_BOOK.pdf`) with a cohesive **Behance-Featured Case-Study Showcase (`BRAND_CASE_STUDY.png` + `BRAND_HUB.html`)** uniting bespoke vector marks, volumetric/2D IP turnaround & action/empty-state systems, real mobile/desktop product UI mockups, collector packaging & merch suites, and blockbuster OOH/spatial scenes.
