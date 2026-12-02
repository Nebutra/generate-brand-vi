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
3. **Alternate At Least Six Distinct Editorial Spread Archetypes (Zero Repeated Page Chrome!):**
   Read `references/paradigm-polymorphism-and-spread-choreography.md`. **NEVER** bolt the identical `top header bar + 50/50 split + bottom footer bar + 5-swatch strip` onto every consecutive spread. Deliberately choreograph across **6 distinct spatial archetypes**:
   - *100% Continuous Panoramic Bleed* (single hero photograph or artwork crossing the center spine edge-to-edge with ZERO box header/footer chrome);
   - *Full-Bleed Chromatic Immersion Chapter Breaker* (entire spread flooded in brand signal color or dark cinema field with one sculptural mark or conviction);
   - *Gutter-Crossing Asymmetric Split (`72/28` or `30/70`)* (breaking mechanical 50/50 spine symmetry);
   - *Modular Triptych / Poster Wall / 16:9 Launch Film Storyboard / Social Feed Grid*;
   - *Monumental Quiet Manifesto (`65%+` pure negative space, zero tables)*;
   - *Precision Engineering / Blueprint / Token Matrix* (reserved strictly for technical governance spreads — never stamped onto narrative or photography spreads!).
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
6. **Single-Story Clarity, Living Cast/World Continuity & Zero Third-Party Prompt Leakage:**
   - **Zero Third-Party Names in Image Prompts (`No "Brand A × Brand B"`):** Never write peer brand or studio names (*"Teenage Engineering × Ableton × A24"*, *"Cursor / Linear"*, *"Gentle Monster"*) inside `spec.subject` or `spec.composition` — image models literally paint them onto hardware headers, gallery hanging banners, or page footers! Always translate style cues into pure observable material, lens, lighting, and typographic physics.
   - **Living Cast & World-Continuity Multi-Hop Binding:** Feed the promoted Wave-1 Panoramic World photograph (`@s03_panorama`) directly as Reference 2 into downstream Launch Film (`Wave 2`), Flagship Web Video Loop (`Wave 3`), Apparel/Workwear Lookbook (`Wave 4`), and Live Event/Spatial Stage (`Wave 4`) so the exact same human cast, architectural universe, and lighting DNA recur seamlessly across 5+ real-world media touchpoints like a unified agency campaign.
   - **Fast Lightweight-Ref Multipart Hygiene:** Stage **1–2 cohesive hero artifacts** per scene with prime-lens realism (`50mm/85mm`). Compress large Wave-1 PNG refs into lightweight `<= 1200px` JPEG anchors (`50–200 KB`), cap `refs:` to **2–3 orthogonal parents** per node, and pair bounded per-request timeouts (`60–75s`) with `--resume` retry passes so multi-wave trees finish reliably in minutes.

### Pillar 3 · Agent-in-the-Loop Evolutionary Tree-Search DAG Topology (`Expand → Compare → Crossover → Promote`)

**NEVER treat Stage A as a skinny 1-shot linear gamble** (`1 prompt -> 1 image -> pray`). A single static pass wastes the Agent's strongest capability — **multimodal comparative aesthetic judgment, hypothesis branching, trait crossover, and recursive refinement**.

Instead, orchestrate Stage A as a **growing, Agent-steered evolutionary search tree** (`45–80+` total generated nodes across 4–5 waves) where every **Keystone Node** branches horizontally, undergoes pairwise multimodal tournament critique (`read_file`), optionally breeds Depth-2/Depth-3 multi-parent crossover children, and promotes ONLY the highest-scoring winner (`>= 92/100`) to unlock downstream waves:

```text
Wave 0 (w0_anchors, local kind:render, ¥0)
  ├── w0_symbol_3x2      (approved symbol centered on 1500×1000 opaque white)
  ├── w0_wordmark_3x2    (approved horizontal + stacked lockups on 1500×1000 opaque white)
  └── w0_palette_3x2     (canonical tonal proportion columns on 1500×1000 opaque white)
        │
        ▼
Wave 1 — TREE FAN-OUT ON MASTER DNA (K = 3 sibling hypotheses per keystone anchor)
  ├── p01_cover--{v1_split, v2_monolith, v3_poster}         ──┐
  │     └─► Agent read_file tournament → CROSSOVER/MUTATE     ├─► PROMOTE winner (e.g. @p01_cover--r2_merge)
  │         p01_cover--r2_merge <- [w0_*, @v1, @v2]         ──┘
  ├── p02_index_grid--{v1_carbon_left, v2_swiss_column}     ──► PROMOTE winner (@p02_index_grid--v1)
  └── p04_material--{v1_curtain_wall, v2_macro_cnc, v3_sun} ──► PROMOTE winner (@p04_material--r2)
        │  (Losing siblings quarantined in _private_exploration/ — ¥0 cached rerun via --resume)
        ▼
Wave 2 — CORE CONSTITUTION (1–2 branches on structural spreads; 2–3 on Color / Sub-Brand / Type Hero spreads)
  ├── p03..p08           <- [w0_*, @p01_winner, @p02_winner]
  ├── p09_color--{v1,v2} <- [w0_palette_3x2, @p02_winner, @p04_winner]  ──► PROMOTE winner
  └── p10_type--{v1,v2}  <- [w0_wordmark_3x2, @p02_winner, @p09_winner]  ──► PROMOTE winner
        │
        ▼
Wave 3 — EXPRESSION & DIGITAL HEROES (K = 2–3 branches on flagship Auxiliary Graphics, Console UI & Sculpture/IP)
  ├── p11_aux--{v1_phase, v2_lattice, v3_wave}  ──► PROMOTE / CROSSOVER winner
  ├── p12_icons                                 <- [w0_symbol_3x2, @p06_winner, @p10_winner]
  ├── p13_ui--{v1_dark_rail, v2_split_canvas}   ──► PROMOTE winner
  └── p14..p15--{v1, v2, v3} (Mobile + Kinetic/Sculpture Hero branches) ──► PROMOTE winners
        │
        ▼
Wave 4 — PHYSICAL, HARDWARE & SPATIAL HEROES (K = 2–3 camera/lighting/material branches on every flagship scene)
  └── p16..p20--{v1_macro, v2_three_quarter, v3_architectural} ──► Agent tournament + R2 crossover ──► PROMOTE top 20–24 spreads to Stage B!
```

#### The Four-Operator Agent DAG Loop (How the Agent Actively Drives the Tree)

At each wave boundary, execute this concrete **4-operator evolutionary loop**:

1. **`BRANCH` (Divergent Fan-Out at Keystone Nodes):**
   Never gamble a keystone spread (`p01_cover`, `p04_material_world`, `p11_auxiliary_graphics`, `p13_console_ui`, `p15_sculpture_or_ip`, `p16_hardware_cmf`, `p19_hq_spatial`, `p20_keynote`) on a single draw. Author `variants:` (`K = 2–3`, or `K = 3–4` for cover/material roots) that vary **one meaningful structural axis** per sibling (e.g., split ratio, camera focal length, lighting direction, material surface, or spatial framing — never redundant cosmetic synonyms).
2. **`EVALUATE` (Multimodal Pairwise Tournament Critique):**
   Run `--stage <wave_r1> --resume --execute`, inspect `contact_sheet.png` AND full-resolution candidates via `read_file`, and score siblings **head-to-head** against the brand's register, mark geometry fidelity, and compositional poise. Record concise private decisions in `_private_exploration/dag_tournament_log.md` (NEVER surfaced in client deliverables).
3. **`CROSSOVER / MUTATE` (Dynamic Depth-2 / Depth-3 DAG Expansion):**
   When Branch A nails lighting/material truth while Branch B nails framing/geometry (or when every Round-1 sibling scores `< 92/100`), **dynamically append Depth-2 crossover children** to the DAG YAML (or `variants:` in `brand-image-spec.json`) referencing BOTH winning parents with orthogonal roles (`Reference 1` = canonical mark, `Reference 2` = Branch A lighting/material, `Reference 3` = Branch B framing/proportions), then run ONLY the new wave via `--stage <wave_r2> --resume --execute` (`--resume` keeps all Round-1 nodes cached at ¥0!).
4. **`PROMOTE & PRUNE` (Clean Winner Binding):**
   Set `promotedVariant: "<winner_id>"` in `brand-image-spec.json` (or bind downstream `refs:` directly to `@<winner_task_id>`). Downstream waves inherit ONLY the promoted winner; losing siblings stay quarantined in `_private_exploration/` and are never handed to Stage B or `deliverables_package/`.

#### Staged Tree Execution & Dynamic Expansion Commands

Execute wave-by-wave via `scripts/run_brand_image_dag.py` (which forwards directly to `generate-image`):

```bash
# 1. Free dry-run validation (checks acyclic tree, branchGroups, task count, and estimated cost)
python3 scripts/run_brand_image_dag.py --dag-file brand-pages-ref-dag.yaml --output-dir _private_exploration/ref_pages

# 2. Round 1 Fan-Out on Wave 1 Master DNA branches -> inspect all siblings via read_file!
python3 scripts/run_brand_image_dag.py --dag-file brand-pages-ref-dag.yaml --output-dir _private_exploration/ref_pages \
  --stage w1_master_dna_r1 --resume --execute

# 3. Append Depth-2 crossover/refinement children (w1_master_dna_r2) based on visual critique & run (--resume caches R1 at ¥0!)
python3 scripts/run_brand_image_dag.py --dag-file brand-pages-ref-dag.yaml --output-dir _private_exploration/ref_pages \
  --stage w1_master_dna_r2 --resume --execute

# 4. Promote Wave-1 winners, then advance Waves 2 -> 3 -> 4 with selective branching & tournament pruning
python3 scripts/run_brand_image_dag.py --dag-file brand-pages-ref-dag.yaml --output-dir _private_exploration/ref_pages \
  --stage w2_core_constitution --resume --execute
python3 scripts/run_brand_image_dag.py --dag-file brand-pages-ref-dag.yaml --output-dir _private_exploration/ref_pages \
  --stage w3_expression_digital --resume --execute
python3 scripts/run_brand_image_dag.py --dag-file brand-pages-ref-dag.yaml --output-dir _private_exploration/ref_pages \
  --stage w4_physical_spatial --resume --execute

# 5. Surgically branch or re-roll any single spread without disturbing accepted winners
python3 scripts/run_brand_image_dag.py --dag-file brand-pages-ref-dag.yaml --output-dir _private_exploration/ref_pages \
  --only p16_hardware--r2_crossover --resume --execute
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
   - **Identity Marks & Diagrams (Inline SVG Gradient Deduplication):** Always inject the **true canonical `.svg` paths** (`fill-rule="evenodd"`, bespoke wordmark vectors, crisp inline SVG drafting lines/icons) — never crop low-res rasterized logos out of a spread image. When embedding an inline SVG containing `<linearGradient id="...">` multiple times inside a single multi-page HTML-to-PDF document, **deduplicate gradient IDs per instance** (`grad_1`, `grad_2`, …) so Chromium PDF never drops gradient fills on later spreads.
   - **Typography, Copy & Third-Party Sanitization:** Render all Chinese/English headlines, body copy, token names, hex codes, and folios as **real selectable DOM/PDF typography** calibrated to the exact visual weight, tracking, and placement seen in the `image 2.6` reference spread. **Sanitize 100% of third-party reference brand/studio names** inherited from Stage-A art-direction prompts (never let *"Cursor / Linear / Ramp / Pentagram / Teenage Engineering"* leak into client subtitles, PDF footers, Brand Hub HTML, or `design-tokens.json` `$description` strings!).
   - **Photographic & Material Regions (Contact-Sheet Edge Audit):** For photographic halves/plates, either crop the clean text-free photographic region at full resolution OR generate a dedicated text-free photographic plate referenced from that spread. **Build and visually inspect a contact sheet of ALL harvested photo crops via `read_file` BEFORE compiling the PDF** to catch any stray 8px text/sky/header edge fragments.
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
