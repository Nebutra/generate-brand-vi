---
name: generate-brand-vi
description: Create or migrate a modular brand/VI kit and production asset pipeline for a repo, app, system, product, organization, or campaign. Use when Codex is asked to design a visual identity, define brand strategy and verbal identity, replace an existing brand, generate logo/icon/app-icon/hero/social/print/packaging/environment/motion-ready assets, build image-generation DAGs and prompts, translate brand philosophy into product-consumable files, audit old brand assets, or clean up legacy/rejected visual material.
---

# Generate Brand VI

## Core Idea

Create brand systems that behave like water: take the shape of the project, product surface, culture, and philosophy before hardening into assets. Do not start with a logo prompt. Start with the target structure, existing repo conventions, product consumption paths, and the brand's meaning.

**Clean Skill Boundary (`generate-brand-vi` → `generate-image`):**
`generate-brand-vi` owns **brand strategy, autonomous 90+ mark & bespoke logotype craft, 5-layer VI scope, book/page content architecture, brand editorial prompt engineering, multi-hop Brand Ref-DAG design, vision-read structured reconstruction, Behance case-study assembly, and repo integration**. It delegates **general-purpose scalable image generation and DAG execution** (`--dag-file` v3, multi-parent `refs:`, `--stage`, `--resume` content-hash invalidation, `grid:` slicing, `kind: render`, `trace_svg`, `kind: stitch`, contact sheets & galleries) directly to the companion `generate-image` skill — never duplicating provider/DAG engine logic.

## Non-Negotiable Industry-Benchmark Quality Bar (Zero User Nudging Required)

**Style (`风格`) and Benchmark Quality (`行业标杆作品质量`) are strictly orthogonal.** Aesthetic style and ecosystem modules adapt to the client's real stature and industry (`references/aesthetic-art-direction.md`), whereas visual taste, mark fluidity, editorial composition, and vector/typographic precision MUST rival **Pentagram / Wolff Olins / PlusX / Koto / Collins / Studio Dumbar** on **Run #1 without waiting for user reminders**. Read `references/benchmark-portfolio-knowhow.md` on Turn 1 and enforce all five iron laws by default:

1. **Page-First `image 2.6` Composition & Anti-Monotony Paradigm Polymorphism (`Zero Blind Programmer Cards, Zero One-Template Lock-In`):**
   - **HARD BAN:** Never write Brand Book spreads or Case-Study section HTML/CSS from an LLM's imagination before `gpt-image-2.6` has generated the visual reference spreads — AND **never stamp one fixed visual template** (e.g., repeating the identical `top header bar + 50/50 Swiss hairline split + bottom footer bar + 5-swatch strip` across every client or every consecutive spread!).
   - **Standard:** Read `references/paradigm-polymorphism-and-spread-choreography.md` on Turn 1. First conduct a **live primary-source category audit** (8–15 real contemporary category flagships' live SVGs, font stacks, hexes, and copy registers — zero pre-trained 2013 logo clichés). Select a brand-native **editorial paradigm** from the 6 orthogonal agency paradigms (*Swiss Instrument / Kinetic Chromatic Poster / Literary Editorial / Living Software & Web / Tactile Pop-Culture & Packaging / Neo-Brutalist Experimental*), alternate **at least 6 distinct spatial spread archetypes** (including 100% continuous gutter-crossing panoramic bleeds with zero box chrome, full-bleed chromatic immersion breakers, `72/28` asymmetric splits, triptych/motion storyboards, and rich brand-world touchpoints like web flagship, packaging unboxing, workwear/merch, launch film, and keynote/expo spaces), generate all spreads via Stage A (`gpt-image-2.6` Evolutionary Tree-Search Ref-DAG), and ONLY THEN perform **1:1 Vision-Read Structured Reconstruction** (`Stage B`).
2. **Sculptural 95+ Free-Standing Visual Mark & Harmonized Bespoke Logotype (`Zero App-Icon Squircle Traps, Zero Sub-App Collisions, Zero OS-Font Wordmarks`):**
   - **HARD BAN:**
     - **Never enclose a corporate/holding Masterbrand mark inside a rounded square or app-icon squircle** (`[Blue Squircle + White Letter]` screams utility SaaS sub-app like *腾讯文档 / 钉钉*, NEVER a Masterbrand!);
     - **Never default to a lazy first-initial (`T`, `A`, `B`) that collides with the client's own sub-product icons** (*e.g., Tencent Docs wavy-T, WeChat bubbles*) or category neighbors (*Tesla, Smartisan, Meta, OpenAI*);
     - **Never hand-code multi-piece boxy polygon logos in raw Python `<path>` coordinates**, never type canonical `A2` wordmarks in OS system fonts (`PingFang`, `Songti`, `Inter`) or `<svg><text>`, and never clone a previous client's book template (`AXIOM · 00`, cover seams, or mascot deck).
   - **Standard:** Audit existing sub-brand & competitor marks first; visually explore & refine **unbounded, free-standing sculptural silhouettes** via `gpt-image-2.6` grounded in the brand's unique etymology & kinetic philosophy (*Chermayeff / Grignani / Kamon / 韩家英*), pair with a structurally harmonized bespoke CJK + Latin wordmark, upscale `4×` with smooth spline/Bezier tracing, and verify clean curves at both `1024px` and `16px`.
3. **Stature-Authentic Ecosystem Scope (`Never Force Corporate/Tech Masterbrands Into Toy-Mascot Templates`):**
   - Match module selection to the entity's **actual institutional stature** (`references/benchmark-portfolio-knowhow.md` §3):
     - **Global Tech / AI / Cloud / Enterprise Masterbrands** (*Tencent, OpenAI, Sony, Stripe, SUSY — Pentagram / Wolff Olins / PlusX standard*): Lead with **Masterbrand + Sub-Brand Lockup Architecture**, **Parametric Auxiliary Graphic Systems**, **16-Icon Optical Vector Grid**, **Native Console/Mobile Product UI + DTCG Tokens**, **Motion Physics**, **Industrial/Architectural CMF**, **Cotton Blind-Deboss Print & Monograph**, and **HQ Campus / Global Keynote Spatial Systems**. Never hijack a flagship corporate identity with a cartoonish gamer-goggle toy mascot, sticker pack, or doll catalog (if heritage IP exists, treat it with restrained museum/industrial-design object dignity on at most 1 dedicated spread).
     - **Youth / Entertainment / Designer-Toy / IP-First Consumer Brands:** Deploy volumetric character IP, 10-pose turnarounds, empty states, collector packaging, and street OOH KVs — still designed page-first via `image 2.6` rather than cookie-cutter HTML cards.
4. **Defect-Free Production Physics:**
   - Never crop device bezels, studio objects, or typography (`object-fit` parity with the reference spread); ban `heal_band` rectangular smudge patches; lock print grid row heights so nothing overflows folios; eliminate CJK single-character headline orphans.
5. **Default 4-Piece Flagship Deliverable Suite + Programmatic Quality Gate:**
   - Deliver **`<BRAND>_BRAND_BOOK.pdf`** (20+ spreads / 40+ pages reconstructed 1:1 from Stage A `image 2.6` spreads), **`<BRAND>_BRAND_CASE_STUDY.png`** (`2160px` wide retina editorial showcase), **`<BRAND>_BRAND_HUB.html`**, and **`deliverables_package/` + `brand-asset-manifest.json`** — passing **`scripts/audit_benchmark_quality.py`** + **`scripts/validate_brand_asset_manifest.py`** AND side-by-side visual parity audit (`read_file` comparing `image 2.6` reference spread vs reconstructed PDF spread).

## Workflow

1. **Read the existing system first.**
   - Inspect repo style docs, asset folders, app configs, icon build scripts, locale/product names, README/social images, and current brand terms.
   - If the repo is unfamiliar, run `scripts/scan_brand_assets.py <repo> --brand-term <old> --brand-term <new>` for an inventory seed.

2. **Select modules and define the target material list before generating.**
   - Select composable VI modules from `references/vi-deliverables.json`. Use a scene profile only to seed optional candidates, then decide each item from actual consumption. Never model completeness as a linear `core/digital/full` ladder.
   - Mark every selected item `required`, `optional`, `not-applicable`, or `external-handoff`; inventory deliverables item by item rather than collapsing them into broad categories.
   - Create an inventory of every slot the product consumes: SVG, PNG, ICNS, ICO, app config icons, favicons, splash images, README/hero/social backgrounds, mobile adaptive icons, in-app logos, docs images, and generated source masters.
   - Consider the 5-layer composable catalog: **L0 Strategy & Verbal (`S1-S2`)**, **L1 Core Visual Constitution (`A1-A4, A7-A8`)**, **L2 Substitutable Expression Engines (`A5-A6, A9-A11, B13`)**, **L3 Modular Touchpoints (`B1-B19, C1-C14`)** spanning physical, editorial/pitch (`B14`), modern social/content (`B15`), events/broadcast (`B16`), generic digital/web (`B17`), hardware/cleanroom (`B18`), e-commerce (`B19`), and AI SaaS product/trust (`C1-C14`), plus **L4 Governance & Delivery (`G1`: Book-scale PDF Manual, Interactive Web Brand Hub, Tokens & Handoffs)**. Include every module genuinely coupled to the brand's essence rather than arbitrarily thinning a system down, and honor each module's fulfillment tier (`full-auto` / `visual-ready-handoff` / `external-specialist`).
   - Use `references/asset-taxonomy.md` for common slots and sizes.
   - When C1-C14 items are selected, use `references/ai-saas-acceptance.md` to turn static scope rows into state, flow, accessibility, trust, token-parity, and product-consumption evidence.
   - Identify build commands and generated outputs. Do not replace only the visible logo while leaving compiled assets stale.
   - When the user asks to produce or deliver a VI, record item decisions in `brand-vi-scope.json`, then run `scripts/compile_brand_vi_scope.py` to compile `brand-vi-production-plan.json` using `references/production-routing.json`. Every item needs a requirement, producer, output, dependency gate, status, and acceptance check. Use item overrides for heterogeneous surfaces; never apply one module route blindly to every child.
   - When an approved mark must support many campaigns, product states, materials, or cultural contexts, select a configurable Logo Skin module from `references/logo-skin-system.md`. Keep symbol skins, wordmark variants, lockups, applications, and mockups as separate asset classes.

3. **Distill strategy and philosophy into VI rules.**
   - Establish the evidence level: supplied facts, repo evidence, stakeholder hypothesis, or research-backed finding. Do not invent market research or claim legal clearance.
   - Abstract the brand IP from the product's business scenario — what the product does or means for its buyers. Never promote an incidental metaphor (from internal docs, the agent's own process language, or this skill's documentation) into the client brand's IP.
   - Name, language variants, tone, design philosophy, cultural references, material metaphors, shape grammar, palette, typography, imagery, motion if relevant, and negative constraints.
   - Position against the current aesthetic landscape with `references/trends-2026.md`; ground craft decisions in `references/design-theory.md`; enforce monograph-grade editorial pacing, pigment restraint, delivery purity, and art-directed mockup realism via `references/aesthetic-art-direction.md`; pull stage-appropriate visual references via `references/inspiration-sources.md`.
   - Apply `references/research-evidence.md`: prefer primary sources, label hypotheses and aesthetic references, date time-sensitive claims, and never repeat unsupported quantitative precision.
   - Treat user aesthetic direction as product strategy, not decoration.
   - Write or update a `visual-identity.md` / `brand-vi-inventory.md` style document before mass generation.
   - Use `references/workflow.md` for the decision gates.

4. **Derive iconic mark & bespoke logotype architecture via an Autonomous Top-Agency "90+ Pool" Loop.**
   - Read `references/logo-craft-and-aesthetics.md`, `references/benchmark-portfolio-knowhow.md`, and `references/design-theory.md` before exploring any mark or wordmark.
   - Explore across genuinely distinct **iconic mark archetypes** — (1) Pure Sculptural Wordmark / Optical-Quirk Logotype (no gratuitous abstract icon!), (2) Monogram / Rotational Ambigram / Letter-Fused Wit, (3) Topological Interlock / Op-Art Continuity, (4) Heraldic Radial / *Kamon* Crest — rather than 6 variations of sliced squares or parallelograms.
   - Lock both the standalone symbol AND the **bespoke 90°-upright CJK/Latin wordmarks (`horizontal` + `stacked`)** in **pure single-color monochrome** first — banning 2-color patchwork splits, 15°-slanted esports italics, and raw OS system-font `<text>` wordmarks.
   - **Autonomous Executive Creative Director (ECD) Gate (No Human in the Loop by default):** Unless the user explicitly requests step-by-step co-review, do NOT stop after rough Round 1 boards to ask the user to pick or approve Step 2. Score every candidate privately on the 100-point rubric in `references/logo-craft-and-aesthetics.md`; **NEVER pick a 60-point logo out of 30-point drafts.** Hard-reject mediocre boards, pivot archetypes, and run refinement sprints until you have a genuine **90+ finalist pool**, select the strongest 90+ symbol and bespoke wordmark masters, deterministically trace clean `<path>`-only `.svg` vectors (`trace_image_to_svg`), and immediately drive the rest of the agency pipeline (Wave-0 anchors → flagship product UI / IP / packaging / campaign plates → reference spreads → structured reconstruction → Behance Case-Study long scroll → visual & script QA) autonomously to finished delivery.

5. **Design and steer an Agent-in-the-Loop Evolutionary Tree-Search Ref-DAG via `generate-image` (Page-First `image 2.6` Workflow).**
   - Read `references/page-ref-dag-and-reconstruction.md`, `references/generation-dag.md`, and `references/prompt-patterns.md` before building any production or book DAG.
   - **NEVER blindly hand-code Brand Book / VI Manual page layouts in raw HTML/CSS from imagination** (which degrades into stiff dashboard boxes as page count grows), and **do NOT treat Stage A as a skinny 1-shot straight-line DAG** that gambles keystone spreads on a single draw. Instead, execute the **Two-Stage Evolutionary Tree-Search Ref-DAG → Vision-Read Structured Reconstruction** pipeline:
     - **Stage A — Agent-in-the-Loop Evolutionary Tree-Search `image 2.6` DAG (`BRANCH → EVALUATE → CROSSOVER/MUTATE → PROMOTE`):** Scale the DAG intentionally into a multi-branch tournament tree (`45–80+` nodes across Waves 0–4, leveraging `--stage` + `--resume` so cached winners cost ¥0) so the Agent's multimodal judgment actively designs and evolves the graph between waves:
       - *Wave 0 (`w0_anchors`, local `kind: render`, ¥0):* Pre-render approved canonical symbol, wordmark lockups, and palette bars onto **opaque solid-white canvases at the exact target spread aspect ratio** (e.g., `1500×1000` for `3:2`) so `--ref` endpoints never warp spread ratios into `1:1` squares or flatten RGBA alpha onto black.
       - *Wave 1 (`w1_master_dna_r1` → `r2` crossover):* Fan out `K = 3` distinct structural hypotheses for Cover (`p01`), Master Editorial Grid (`p02`), and Architectural Material/Kelvin World (`p04`); run pairwise multimodal `read_file` critique; synthesize Depth-2 multi-parent crossover children combining winning traits (e.g., Branch A lighting + Branch B framing) until `>= 92/100`, then promote ONLY the winning branches (`promotedVariant`) as Wave-2 parents.
       - *Waves 2–4 (`w2_core_constitution` → `w3_expression_digital` → `w4_physical_spatial`):* Advance wave-by-wave (`--stage ... --resume`), branching `K = 2–3` compositional/camera/material variants on every high-leverage hero spread (Auxiliary Graphics, Flagship UI, IP/Sculpture, Industrial Hardware CMF, HQ Atrium, Keynote Stage), pruning losers cleanly into `_private_exploration/`, and promoting the final 20–24 winning spreads.
     - **Stage B — Vision-Read Structured Reconstruction:** After all promoted winning `image 2.6` reference spreads pass visual QA, call `read_file` on each winning spread image to extract its solved composition, split ratios, hairline coordinates, typographic hierarchy, and photographic crops, then reconstruct 1:1 into crisp, vector-accurate, selectable structured deliverables (`BRAND_BOOK.pdf`, `BRAND_CASE_STUDY.png`, `BRAND_HUB.html`, `.svg` masters, W3C DTCG `tokens.json`) and verify reconstructed PDF pages side-by-side against the reference spreads.
   - For structured spec compilation (`brand-image-spec.json`), `scripts/compile_brand_image_dag.py` supports `--stage exploration`, `--stage production`, and `--stage pages` (including native `variants:` tree branching, same-node Depth-2/3 crossover refs, and the `promotedVariant` winner-binding gate); `scripts/run_brand_image_dag.py` forwards all v3 flags (`--stage`, `--resume`, `--only`, `--var`, `--model`, `--max-cost`) directly to `generate-image`.
   - Pass the internal ECD 90+ Gate (or explicit human review when requested by the user) before placing any downstream production or page-DAG tasks behind a mark master.

6. **Generate, judge, and promote assets.**
   - Use `scripts/run_brand_image_dag.py` to invoke the sibling/installed `generate-image` skill (`mox` / `gpt-image-2.6-sunburst` by default, reusing global `MOX_API_KEY`). Run without `--execute` first for a free dry-run plan; pass `--execute` (and `--stage` / `--resume`) for billed waves, honoring budget gates when required.
   - Set `GENERATE_IMAGE_SKILL` only when auto-discovery cannot locate the backend. Do not copy credentials or vendor a second `generate-image` implementation into this skill.
   - Promote only approved masters into an `approved/` or equivalent stable directory.
   - Treat API success as `generated`, never as `accepted`. Visually inspect every wave at full resolution (`read_file`), freeze accepted nodes via `--resume`, and surgically rerun visual outliers (`--only <id>`). If an accepted parent changes visually, content-hash invalidation and `scripts/update_brand_asset_state.py` invalidate its descendants automatically.
   - Record formal outputs and non-deliverable dependencies (such as Wave-0 anchors and reference spread blueprints) in `brand-asset-manifest.json`, and validate with `scripts/validate_brand_asset_manifest.py` before reporting production completion.
   - Keep rejected explorations out of the product path; remove or quarantine them so future agents cannot accidentally consume them.
   - A rejected mark blocks only tasks declaring `mark-approved`. Continue strategy, verbal identity, typography, color, tokens, AI product patterns, accessibility, trust and governance work that does not depend on the mark.

7. **Convert into production-ready assets and handoffs.**
   - Produce a clean SVG master through deliberate vector editing or a verified deterministic tracing workflow when raster output is not enough. Record the method and inspect counters, point count, viewBox, small-size behavior, and source fidelity.
   - When the user asks to expand approved logo lettering into A-Z/a-z, a brand display font, or installable TTF/WOFF2, read `subskills/extend-wordmark-font/SKILL.md` completely and follow its mother-glyph, control-glyph, DAG, vectorization, compilation, and binary-validation gates. Do not introduce an unrelated base font unless the user explicitly approves it as a form source.
   - Export all required bitmap sizes and platform formats. Use existing repo icon scripts when present.
   - For desktop icons, verify alpha/transparent intent; for mobile icons, respect platform-specific opaque/adaptive requirements.
   - Produce editable templates and specifications where supported. For trademark clearance, font licensing, print proofs, packaging dielines, environmental engineering, original music, and construction files, create a precise external-handoff brief unless qualified tooling and source data are available.

8. **Integrate and verify.**
   - Replace source assets, generated assets, app config references, in-app components, documentation, and localized product names.
   - Run relevant asset scripts, type checks, tests, JSON validation, image/file checks, and legacy scans.
   - Visually inspect critical assets in context, especially dock/app icons and first-run/empty states.
   - Validate each asset class at its native target ratio and dimensions. Regenerate an incompatible master rather than normalizing it with a crop that changes the approved composition.
   - Read `references/consumer-integration.md`. Keep the design workspace outside the product repo; import only approved canonical assets, required derivatives, evidence, licenses, manifest, and operational `AGENTS.md` guidance.
   - Run manifest validation (`scripts/validate_brand_asset_manifest.py --production-complete`) AND the deterministic benchmark quality gate (`scripts/audit_benchmark_quality.py <delivery_root>`) before claiming delivery. Add a repo-side `brand-check` for checksums, stale derivatives, legacy references, SVG/font structure, and consumer paths.

9. **Commit only after hygiene.**
   - Scan for legacy names, rejected paths, stale generated outputs, and old remote/upstream references when a full brand migration is requested.
   - If committing, stage only intended files and summarize verification honestly.

## Useful Resources

- `scripts/audit_benchmark_quality.py`: deterministic pre-delivery benchmark quality gate (enforces `<path>`-only bespoke SVGs with zero OS-font `<text>` tags, verified RGBA transparency, `2160px` Case-Study long scroll + PDF + Hub completeness, and zero draft/telemetry leakage).
- `scripts/scan_brand_assets.py`: inventory likely brand files and text hits in a repo.
- `scripts/create_brand_vi_scaffold.py`: create a neutral brand-VI scaffold in a target repo.
- `scripts/compile_brand_vi_scope.py`: recompile an edited item-level scope without overwriting identity strategy or image work.
- `scripts/run_brand_image_dag.py`: zero-config adapter for the installed `generate-image` backend; dry-run by default.
- `scripts/compile_brand_image_dag.py`: compile exploration or post-approval production DAGs from one stable prompt contract and emit prompt/reference hashes.
- `scripts/validate_brand_asset_manifest.py`: dependency, status, file, outlined-SVG, PNG-dimension, aspect-ratio, and acceptance validator for production manifests.
- `scripts/update_brand_asset_state.py`: calculate output metadata, record review state, sync terminal plan state, and invalidate descendants after canonical changes.
- `references/benchmark-portfolio-knowhow.md`: mandatory Turn-1 cold-start playbook for Behance-Featured / PlusX / Koto craft density, bespoke CJK/Latin Bézier wordmarks, domain-complete flagship asset matrices, two-pass RGBA cutout keying, layout micro-physics, and the 4-piece deliverable contract.
- `references/paradigm-polymorphism-and-spread-choreography.md`: anti-template polymorphism playbook defining 6 orthogonal agency visual paradigms, the 6-archetype anti-monotony intra-book spread choreography law (banning repetitive `header + 50/50 + footer + 5-swatch` chrome), richer brand-world touchpoint menus (web flagship, packaging unboxing, workwear/merch, launch film, keynote/social), and the mandatory live primary-source category audit gate.
- `references/workflow.md`: detailed process, decision gates, and “water-shape” interpretation.
- `references/asset-taxonomy.md`: product-consumable asset checklist.
- `references/ai-saas-acceptance.md`: testable C1-C14 product-flow, state, accessibility, trust, lifecycle, ecosystem, motion, and sound acceptance profiles.
- `references/vi-deliverables.json`: machine-readable A1-B13 deliverable catalog and composable scene profiles.
- `references/production-routing.json`: producer, output, phase, and gate routing for every A/B/C module.
- `references/production-contract.md`: definition of done and resumable gate semantics for full production requests.
- `references/brand-asset-manifest.schema.json`: machine-readable asset/dependency/QA manifest contract.
- `references/generation-dag.md`: DAG design, `generate-image` v3 delegation, and multi-hop consistency patterns.
- `references/page-ref-dag-and-reconstruction.md`: Two-stage Image 2.6 Page-First Multi-Hop Ref-DAG (Content Design + Editorial Spread Prompt Design + Wave 0–4 Ref Topology) and Vision-Read Structured Reconstruction workflow.
- `references/prompt-patterns.md`: prompt architecture for professional visual generation and flat-2D editorial spreads.
- `references/logo-skin-system.md`: configurable mark-variant families, dependency roles, and asset-class boundaries.
- `references/validation.md`: QA, integration, and legacy cleanup checks.
- `references/consumer-integration.md`: canonical/derivative/evidence packaging, product consumption, fonts, licenses, Agent rules, and repo-side checks.
- `references/trends-2026.md`: current aesthetic trends — rising, falling, and trend-tracking sources.
- `references/design-theory.md`: durable identity theory — strategy frameworks, distinctive-asset science, craft criteria, verification battery, verbal identity.
- `references/logo-craft-and-aesthetics.md`: anti-tangram clipart laws, the 4 true archetypes of iconic marks (*Logo Modernism*, Chermayeff, Kamon, optical-quirk wordmarks/ambigrams), single-color mastery, and ruthless reject-all-6 gate.
- `references/aesthetic-art-direction.md`: delivery purity iron law, monograph editorial pacing & whitespace, pigment vs. raw RGB physics, studio mockup realism, and aesthetic multi-hop DAG role separation.
- `references/research-evidence.md`: evidence levels, source hierarchy, freshness, conflict, and quantitative-claim discipline.
- `references/inspiration-sources.md`: reference galleries mapped to pipeline stages, GitHub brand-as-code ecosystem (DESIGN.md schema, icon slot canon, DTCG tokens), and AI-era anti-slop practice.
- `subskills/extend-wordmark-font/SKILL.md`: derive an A-Z/a-z display alphabet from approved wordmark glyphs, then produce PNG/SVG glyphs and TTF/WOFF2 packages.

## Guardrails

- Do not derive the brand IP from the skill's own process metaphors or other incidental language; the mark must abstract the product's business scenario and pass the one-sentence buyer test (`references/design-theory.md`).
- Do not accept AI-slop defaults: purple-blue gradient orbs, glassmorphism, sparkle icons, fake 3D depth, default-grotesk typography. Ban them in prompts and reject them in review.
- Do not ship brand color pairings that fail WCAG 2.2 AA contrast; emit palettes as verified foreground/background pairs.
- Do not let rejected exploration files remain in the product-consumable asset tree — and NEVER place rejected exploration boards, unapproved candidates, or internal DAG/node/pipeline debug labels inside a client-facing Brand Book, VI Manual, or Showcase.
- Do not turn internal quality criteria, negative-prompt DO-NOT rules, or evaluation lenses (such as Element-Removal / grayscale ablation, anti-blanding audits, DAG dependency diagrams, red-strikethrough "FORBIDDEN HYPE VOCABULARY / 禁用浮夸营销词" lectures, defensive anti-collision notes, or internal package paths like `deliverables_package/`) into client-facing chapters, modules, manifesto footnotes, or "PASS" proof pages. Internalize them silently during private critique to reject and iterate weak assets; client-facing manuals must speak strictly in positive, authoritative institutional language — never performatively display internal DO-NOT workload in place of craft.
- Do not fall into the **"Seesaw Overcorrection Trap"** by substituting one hardcoded aesthetic skin (e.g. warm beige cotton/travertine/terracotta/Songti/flared-serif fashion styling) for another (cyberpunk neon). Strictly separate **Universal Craft Invariants** (breathing space, readability, physical light realism, delivery purity) from **Subject-Native Aesthetic Register** (typography skeleton, chromatic temperature, lighting Kelvin, material vocabulary, layout grammar), and privately pass the **1-Second Blind Category-Read Test** in `references/aesthetic-art-direction.md` before building downstream assets.
- Do not preserve old brand remotes, names, docs, or assets when the user asks for a complete migration.
- Do not confuse compatibility code named `legacy` with visual legacy assets; inspect context before deleting.
- Do not introduce a landing-page aesthetic into operational software unless the product surface actually calls for it.
- Do not present strategy hypotheses as research, trademark searches as legal opinions, screen color as a print proof, concept packaging as a production dieline, or environment mockups as construction drawings.
- Do not use one-off image outputs as final vectors when the repo needs SVG or platform icon formats.
- Do not encode a product noun, feature, or metaphor as a literal pictogram merely because it is easy to prompt. Formal relationships must survive without the explanatory story.
- Do not allow a single generated core-mark candidate to become the parent of downstream assets before passing the internal ECD 90+ pool review (or explicit user approval when co-reviewing).
- Do not report exploration images as a delivered Brand VI. A production request ends only with item-level `complete`, `blocked`, `not-applicable`, or `external-handoff` status.
- Do not count family anchors, reference boards, rejected candidates, or QA evidence as deliverables.
- Do not blindly hand-code multi-page Brand Books or VI Manuals in raw HTML/CSS from scratch without visual reference spreads; always generate coherent flat-2D editorial reference pages first via `gpt-image-2.6` Multi-Hop Ref-DAG (`references/page-ref-dag-and-reconstruction.md`), then `read` each reference page image to perform structured reconstruction.
- Do not feed `1:1` or transparent RGBA images as `--ref` into landscape spread generation nodes; pre-render opaque target-aspect-ratio Wave-0 anchors (`kind: render`, e.g., `1500×1000` for `3:2`) so downstream `--ref` spreads preserve exact framing and dark-stroke integrity.
- Do not make a style name carry the prompt — and **NEVER put third-party brand or studio names (`"Brand A × Brand B"`) inside image-generation `subject:` / `composition:` prompts** (image models print them as fake collab banners, logos, or footers); always translate aesthetic cues into observable geometry, material, lighting, and typographic physics.
- Do not use a material board, logo board, or multi-asset composition as the parent of unsettled symbol or wordmark geometry.
