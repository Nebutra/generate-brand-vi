# Industry-Benchmark Portfolio Know-How (Cold-Start Playbook)

> **Why this playbook is mandatory on Turn 1 (Zero User Nudging Required):**
> Users must NEVER have to remind the agent *"the quality regressed"*, *"don't use system fonts for the logo"*, *"it looks thin compared to Behance"*, or *"where are the UI / IP / merch / campaign scenes?"*.
>
> **Style (`风格`) and Benchmark Quality (`行业标杆作品质量`) are orthogonal.**
> - **Style** adapts to the client's industry (`Layer B` in `references/aesthetic-art-direction.md`: cool Swiss anodized aluminum for frontier computing vs. obsidian/alabaster/cinema-vermilion for contemporary film & art vs. tactile cotton/mineral for craft & hospitality).
> - **Benchmark Quality** NEVER drops. Every full Brand VI run must rival **Behance Featured / PlusX / Koto / Collins / Studio Dumbar / Pentagram / Gentle Monster** case studies on the **very first pass**.

---

## 1. The Five Non-Negotiable Laws of Benchmark Quality

| # | Benchmark Law | Amateur / Degraded Failure Mode (HARD BAN) | Top-Studio Execution Standard (ENFORCE BY DEFAULT) |
| :-: | :--- | :--- | :--- |
| **1** | **Bespoke Outlined Bézier Identity** | Typing the brand name (`颜子`, `超对称`, `SUSY`) in raw OS fonts (`PingFang SC`, `Songti SC`, `Inter`, `Helvetica`) inside HTML/SVG; OR settling for 15°-slanted sports/auto-parts italics with red speed stripes. | Engineer **custom sculptural CJK + Latin letterforms** (`90°` upright architectural tension, custom chisel terminals, ink-trap geometry, or ligatures) + a **90+ single-color emblem**, and trace both into `<path>`-only Bézier `.svg` masters (`zero <text>` tags). |
| **2** | **3-Layer Art-Direction Density** | **"假极简、真单薄" (Fake Minimalism, Real Thinness):** Single-layer CSS wireframes (`1px solid #ddd` boxes on flat beige/white) with tiny centered images and empty grey cards. | Compose with **3 simultaneous spatial layers**: (1) **Ground** (high-contrast obsidian / alabaster / signal fields + `2%–4%` giant typographic watermarks + split geometry), (2) **Mid** (precision Bento cards, `1px` hairlines, monospace kickers, pill tags, uncropped studio plates), (3) **Foreground** (true `RGBA` alpha-cutout 3D/sculptural breakouts with physical drop shadows). |
| **3** | **Domain-Complete Ecosystem Depth** | Stopping at "logo + color swatches + business card + tote bag" and calling it a VI system. | Automatically produce the full **Digital UI + Signature Expression Engine/IP + Tactile Packaging/Merch + Blockbuster Spatial/OOH** ecosystem native to the brand's track (Section 3). |
| **4** | **Defect-Free Production Physics** | Rectangular `heal_band` smudge patches over lighting gradients; trapped white background holes between legs/straps on cutouts; clipped character ears/pedestals; images overflowing PDF folios. | Clean text-free plates; **exterior + interior-pocket flood-fill RGBA keying** verified on `#0B0C0F`; `object-fit: contain` on isolated studio sheets/products; explicit CSS Grid row heights in print PDFs. |
| **5** | **4-Piece Flagship Deliverable Suite** | Delivering only exploration PNGs or only a sparse PDF, or leaking rejected 6-cell logo boards into the showcase. | Deliver **all 4 verified flagship artifacts** (`<BRAND>_BRAND_CASE_STUDY.png` at `2160px` width + `<BRAND>_BRAND_BOOK.pdf` + `<BRAND>_BRAND_HUB.html` + SHA-256 `deliverables_package/`) with **100% purity** (`scripts/audit_benchmark_quality.py`). |

---

## 2. Bespoke CJK & Latin Wordmark Craft (`Zero OS-Font Wordmarks`)

System fonts (`PingFang SC`, `Songti SC`, `Heiti`, `Inter`, `Helvetica`, `Georgia`) are strictly for **UI, headlines, and body copy (`A7`)** — NEVER for the **canonical brand logotype (`A2`)**.

### Reliable Bespoke Logotype Pipeline
1. **Prompt Pure Black-on-White Custom Letterforms (`gpt-image-2.6-sunburst`):**
   - Generate dedicated `3:2` or `16:9` logotype masters in **pure `#000000` ink on solid `#FFFFFF`** (zero mockup textures, zero gradients, zero 2-color patchwork).
   - For **Chinese + Latin logotypes**, specify **90° upright architectural posture** (`strictly 90-degree vertical stems, ZERO cheap 15-degree sports/automotive slant, ZERO red speed-underline bars`) and a **concrete sculptural stroke mechanism**:
     - *Contemporary Sculpted Hei-Song (`现代雕刻黑宋`):* Crisp architectural horizontal/vertical stems fused with razor-sharp high-tension wedge/chisel terminals and unified geometric Latin capitals below/beside;
     - *Precision Geometric / Neo-Grotesk Ligature (`精密几何定制黑体`):* Uniform engineered stroke weight with custom optical ink-traps, sliced aperture continuity, or elevated structural crossbars (*Braun / Stripe / 毕学锋 / 广煜* lineage).
   - Produce both **Horizontal (`*-wordmark-horizontal`)** and **Stacked (`*-wordmark-stacked`)** proportions.
2. **ECD 90+ Gate & Deterministic Bézier Tracing:**
   - Reject any candidate with garbled CJK strokes, generic system-font appearance, or slanted esports styling.
   - Trace accepted high-res monochrome masters via `generate_image.trace.trace_image_to_svg` into clean `<path>`-only `.svg` files (`*-wordmark-horizontal.svg`, `*-wordmark-stacked.svg`), inspect rendered SVGs at both `1000px` and `24px`, and derive crisp light (`#FFFFFF`) and dark (`#0D0E11`) variants.

---

## 3. Automatic Domain-Calibrated Flagship Ecosystem Matrix

Never wait for the user to ask for UI screens, IP action sheets, packaging families, or OOH campaigns. Select the brand's primary track and build **every flagship proof surface** in that column:

| Ecosystem Layer | Track A · Frontier Tech / AI / Software / Hardware *(PlusX · Linear · Vercel · Teenage Engineering)* | Track B · Culture / Media / Cinema / Consumer / Youth *(Behance Featured · Koto · Gentle Monster · MEGA IP)* | Track C · Luxury / Craft / Architecture / Hospitality *(Aesop · ICICLE · Studio Frith · Kinfolk)* |
| :--- | :--- | :--- | :--- |
| **1. Core Vector Identity** | 90+ Topological/Geometric Symbol + Bespoke Outlined Neo-Grotesk/CJK Wordmarks (`hz` + `st`) + `16–1024px` Icon/Favicon Ramp | 90+ Rotational/Woven Emblem + 90°-Upright Sculpted Hei-Song CJK/Latin Wordmarks (`hz` + `st`) + `16–1024px` Icon/Favicon Ramp | 90+ Heraldic Monogram/Seal + Sculpted High-Contrast Editorial Wordmarks (`hz` + `st`) + Stamp/Favicon Ramp |
| **2. Color & Type Specimen** | Architectural Neutral (`#FFFFFF`/`#0E1116`/Anodized Silver) + 1 Surgical Signal Hue + Bilingual UI/Mono Scale + WCAG Pairs | High-Tension Super-Color Matrix (Obsidian + Gallery Alabaster + Signal Hue + Metallic Hardware) + Display `Aa` Specimen | Calibrated Mineral/Pigment Palette + Tactile Paper Stock Pairing + Editorial Serif/Sans Bilingual Hierarchy |
| **3. Signature Expression Engine** | **Dual Parametric Auxiliary Graphics** (vector wireframe/field motifs) + **16-Icon Custom Vector Grid (`24px` stroke discipline)** | **Museum-Grade Volumetric Brand IP (`MEGA 1000%` Art-Toy Craft):** Matte vinyl + textile/ceramic + CNC metal + optical visor + brand mark; **Hero RGBA Master** + **10-Pose Studio Turnaround/Action Sheet** (`Front/Side/Back + 7 domain actions`) + **3D Product Empty States** (`Offline/Creating/Empty`) | **Bespoke Material/Botanical/Architectural Etching or Pattern System** + Custom Editorial Section Ornaments & Numbering |
| **4. Real Digital Product UI** | **5K Desktop Operational Console / AI Workbench UI** + **Mobile Companion App Trio** + W3C DTCG Tokens + Release Cards | **3-Phone Mobile App Ecosystem** (3D Breakout Splash/Feed + Core Ticketing/Transaction + 3D Badge Profile) + **27" 5K Desktop Archive/Streaming UI** + DTCG Tokens | **Flagship Editorial E-Commerce / Booking Web Experience** + **3-Phone Mobile Concierge/Lookbook UI** + DTCG Tokens |
| **5. Tactile Packaging & Merch** | Industrial Compute Hardware CMF Unit / DevKit Rigid Box + Anodized Metal Badge + 400gsm Cotton Blind-Deboss Card + Cloth Monograph | **VIP Press/Collector Kit** (heavy tote bag + obsidian/signal rigid drawer box + badge lanyard) + **Edition `001/500` Beveled Optical Acrylic Collector Case** + **8-Piece Kiss-Cut Matte Vinyl Sticker Pack** + 350gsm Letterpress Card & Linen Monograph | Rigid Blind-Deboss Gift Box + Woven Grosgrain Ribbon + Glass/Ceramic Vessel Packaging + Numbered Cotton Certificate & Clothbound Catalog |
| **6. Spatial & Campaign KVs** | Fair-Faced Concrete & Glass HQ Lobby + Wayfinding Pylon + Widescreen Keynote Launch Stage | **3 Blockbuster 16:9 Plates:** Architectural Street OOH Billboard Triptych + Atmospheric Night Studio/Craft Suite + Premiere/Festival Stage & Museum Wayfinding | Architectural Limestone/Timber Flagship Facade + Gallery Exhibition Space + Outdoor Cultural Campaign Poster Wall |

> **Register Guard on Mascots (`b13`):** Never force a character mascot onto pure B2B infrastructure, compilers, or enterprise security (Track A), and never deliver a childish Clip-Art cartoon when Track B calls for an IP — always execute Track B IP at **museum/collector designer-toy craft (`MEGA 1000%` / Gentle Monster sculptural standard)**.

---

## 4. Clean RGBA Cutout & Zero-Defect Layout Engineering

### A. Exterior + Enclosed Interior-Pocket RGBA Keying (Mandatory for Breakout Heroes)
Generating 3D characters or hardware directly with `--background transparent` often flattens rim light or dark silhouettes, whereas naive 4-corner flood-fill on `#FFFFFF` studio masters **leaves ugly white studio islands trapped inside closed loops** (between ankles/legs, under headphone bands, inside bag handles, under scarves).

Always run **Two-Pass Studio-White Keying** and visually verify on `#0B0C0F`:
1. **Pass 1 (Exterior Flood-Fill):** Seed BFS flood-fill from all 4 image borders across studio-white pixels (`min(R,G,B) >= 238` and `max(R,G,B) - min(R,G,B) <= 14`).
2. **Pass 2 (Enclosed Studio-White Pocket Sweep):** Scan interior connected components matching **pure neutral studio cyclorama white** (`min(R,G,B) >= 245` and channel spread `<= 6`, distinguishing cool/neutral studio `#FAFAFA–#FFFFFF` from warm cream product surfaces like `RGB(234, 227, 222)` or eyeballs bounded by dark irises) OR explicitly seed enclosed background coordinates inspected via `read_file`, then apply a `1px` anti-aliased alpha ramp along matte edges.
3. **Mandatory Dark-Ground Proof:** Composite the resulting `*-rgba.png` onto `#0B0C0F` obsidian and inspect via `read_file` before embedding in any Cover, Spread, or Case-Study section.

### B. Zero Rectangular Smudge Patching (`HARD BAN on heal_band`)
Never hide unwanted AI caption text on a studio plate by stretching a rectangular strip of adjacent background pixels (`heal_band`) — over directional studio gradients or wood/stone grain, it leaves an unmistakable amateur smudge rectangle. Instead:
- Prompt clean text-free photography plates from the start (`zero bottom caption bar, zero page numbers`);
- Use exact edge-bleed framing; or
- Regenerate the single plate cleanly via `generate-image` (`--ref` locking the hero subject).

### C. Cropping, Print Grid & Typography Micro-Discipline
1. **`object-fit` Integrity Law:**
   - **Isolated Studio Products & Sheets** (`10-pose turnaround`, `3 empty states`, `8-piece sticker sheet`, `acrylic collector case`, `VIP packaging family`): MUST use `object-fit: contain` on a matched studio background color with `12–24px` internal padding so ears, pedestals, and die-cut white borders are **100% unclipped**.
   - **Environmental Photography** (`street OOH`, `museum wayfinding`, `night studio`, `keynote/premiere stage`): Use `object-fit: cover` with deliberate `object-position` so focal signage/logos are never sliced.
2. **CSS Grid Row Lock in Fixed-Size PDF Spreads:**
   - Inside fixed `1500×1000` print canvases, a `display: grid` container with `<img style="height:100%">` will expand past its `height` unless `grid-template-rows: <exact_px>` AND `min-height: 0` are set on the grid/images (and never write duplicate `position: absolute; ... position: relative;` on the same element). Always leave `>= 56px` clean margin above bottom `P.01 / P.02` folios.
3. **CJK Headline Single-Character Orphan Check:**
   - Visually inspect every rendered section (`cs_01..cs_10.png` and `page-1..N.png`): if a Chinese headline wraps 1–2 trailing characters onto a second line (`...沉闷` / `外壳`), adjust `font-size`, container `max-width`, or insert an intentional semantic `<br/>`.

---

## 5. The Default 4-Piece Flagship Deliverable Architecture

For every full Brand VI production request, build and verify all four synchronized deliverables:

1. **`<BRAND>_BRAND_CASE_STUDY.png` (`2160px` Wide Behance-Featured Long Scroll):**
   - Compose **9–11 rhythmic modular sections** (`1440px` CSS width rendered via `render_html_to_png(..., width=1440, height=sec_h, scale=1.5)` → `2160px` crisp retina PNGs):
     - `01 Hero Breakout Cover` → `02 Strategic Thesis & 3-Pillar Architecture` → `03 Bespoke Outlined Logotype & Emblem Construction (ZERO draft boards!)` → `04 Super-Color & Bilingual Type Specimen` → `05 Multi-Platform Mobile & 5K Desktop Product UI` → `06 Signature Expression Engine / Collector IP Hero Breakout` → `07 IP 10-Pose Sheet & Empty States (or Auxiliary Graphics & 16-Icon Grid)` → `08 Packaging Family, Collector Case & Stickers/Print` → `09 Blockbuster OOH, Studio & Stage Campaign Triptych` → `10 Signal Brand Colophon`.
   - Inspect **every individual section PNG via `read_file`** to fix any clipping, cutout hole, or orphan BEFORE stitching vertically into `<BRAND>_BRAND_CASE_STUDY.png`.
2. **`<BRAND>_BRAND_BOOK.pdf` (Landscape `300×200mm` `3:2` Monograph Manual):**
   - Built via **Stage A (`gpt-image-2.6` Page-First Multi-Hop Ref-DAG)** → **Stage B (`Vision-Read` Structured Reconstruction)** (`references/page-ref-dag-and-reconstruction.md`), rasterized via `pdftoppm -png -r 144`, and inspected spread-by-spread via `read_file`.
3. **`<BRAND>_BRAND_HUB.html` (Self-Contained Interactive Web Brand Hub):**
   - Zero external broken links; embeds canonical vectors, interactive/scrollable showcase, and token specs.
4. **`deliverables_package/` + `brand-asset-manifest.json`:**
   - Contains `canonical/` (outlined Bézier `.svg`s + `RGBA`/opaque masters), `derivatives/icons/` (`16px–1024px` + `favicon.ico` + squircles), `photography/` (clean 4K plates), `tokens/` (W3C DTCG `.json` + `.css`), and top-level flagship files — verified by `scripts/audit_benchmark_quality.py` and `scripts/validate_brand_asset_manifest.py` with **zero** `_private_exploration/` or rejected candidates leaked.
