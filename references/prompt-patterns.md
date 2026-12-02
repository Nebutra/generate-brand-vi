# Prompt Patterns

## Contents

Compiled contract; observable evidence; foundation, form-family, approved,
production-icon and background prompts; standing negatives; hygiene.

## Compiled Prompt Contract

Compile every related prompt in the same order. Keep the shared clauses stable
across siblings and change only the intended mechanism:

1. **Output intent:** identify the exact asset class and its native ratio.
2. **Invariant lock:** state geometry, proportion, counterform, posture, copy,
   or layout relationships that must not change.
3. **Reference roles:** state what each input controls and what it must not
   contribute.
4. **Single mechanism:** name one transformation such as ink overlap, paper
   layering, pixelation, fold, weave, or controlled color partition.
5. **Scene constraints:** state background, camera, light, depth, safe area, and
   whether the result is flat artwork or a physical object.
6. **Targeted negatives:** ban the likely failure modes for this exact node,
   followed by the standing global negatives.

Do not let sibling prompts drift between terse labels and long art direction.
Store shared clauses once in a prompt builder or DAG compiler when a batch is
large enough that manual repetition becomes error-prone.

## Observable Evidence, Not Style Labels

A named movement, era, or process may identify a research source, but it is not
a sufficient generation instruction. Expand it into observable rules:

- grid and alignment;
- scale hierarchy and negative-space ratio;
- shape inventory, line weight, rhythm, and orientation;
- palette roles and overlap behavior;
- substrate, ink, stitch, pixel, or material process;
- lighting and depth limits;
- boundary behavior: what may occur only inside the approved silhouette.

During review, ask whether the intended mechanism remains legible after hiding
the prompt. If two sibling outputs differ only by color, gloss, or noise, their
prompts do not define distinct mechanisms.

## Foundation Board Prompt

Use for mood, palette, and material before logo work:

```text
Create a <brand> material and palette reference board, not a logo.
Arrange <materials/metaphors> in a clean <layout style>.
Palette: <named colors>. Lighting: <direction/quality>.
Design feeling: <era/product/culture>. No text, no logo, no watermark.
```

## Form-Family Study Prompt

```text
Create a black-and-white identity study for <brand>, not a finished logo.
Business tension: <force A> versus/with <force B>.
Explore one formal operation only: <split/join/offset/phase/fold/repeat/shared-axis/etc>.
Apply it consistently to one wordmark fragment, one monogram or symbol, one
layout motif, and one motion keyframe sequence. Show construction relationships,
not materials or mockups. Avoid literal pictograms and these semantic
collisions: <specific nouns/category clichés>. No gradients, effects or generated prose.
```

Run this prompt separately for at least three operations. Do not ask one
generation to produce a random logo grid; each family needs a stated invariant.

## Approved Direction Prompt

```text
Refine the approved <brand> form family governed by <operation>.
Preserve these invariants: <geometry/spacing/relationship>.
Remove incidental object readings identified in review: <collisions>.
Produce a black-and-white primary mark and wordmark relationship at 16, 24,
32 and 48 px. No material, mockup, gradient, lighting or extra symbol.
```

## Production Icon Prompt

```text
Convert the approved <brand> mark into a production app icon asset.
Preserve the exact mark relationship: <shape + signal>.
Target: <desktop/mobile/web>. Output intent: <transparent/opaque/adaptive>.
Use <material/lighting/depth>. Readable at 48 px.
Do not add <extra stones/background/tile/text/old brand>.
```

## Background Prompt

```text
Create a <brand> <hero/social/onboarding> background using the approved mark and material references.
Composition: <where product screenshot/text will sit>.
Mood: <culture/product tone>. Keep low visual noise behind UI.
No generated text, no extra logos, no watermark.
```

## Bespoke 90°-Upright CJK + Latin Logotype Master Prompt (`gpt-image-2.6-sunburst` → `trace_svg`)

Never type `A2` canonical wordmarks in OS system fonts (`PingFang`, `Songti`, `Inter`). Generate pure monochrome custom letterforms and trace to `<path>`-only `.svg`:

```text
Pure flat 2D vector bespoke bilingual logotype master for "<Brand_ZH> <BRAND_EN>", rendered in solid pure jet-black ink (#000000) centered on an immaculate pure white (#FFFFFF) canvas with generous 22% outer margin.
Typography mechanism: strictly 90-degree upright architectural letterforms (ZERO 15-degree sports/automotive slant, ZERO red speed-underline bar) combining <sculpted contemporary Hei-Song stroke tension with razor-sharp chisel terminals / engineered geometric Neo-Grotesk with custom optical ink-traps> and custom-proportioned tracked uppercase Latin "<BRAND_EN>" <horizontally aligned / stacked cleanly beneath>.
Single unified monochrome black silhouette ready for deterministic Bezier SVG tracing. No standalone icon, no 3D embossing, no paper texture, no grey shading, no watermark.
```

## Museum-Grade Volumetric Brand IP & 10-Pose Sheet Prompts (When `b13` Selected)

When a media, cultural, entertainment, consumer, or youth brand includes an IP engine (`b13`), reject childish flat clipart; build **MEGA 1000% collector art-toy craft** on `#FFFFFF` for clean two-pass RGBA keying (`references/benchmark-portfolio-knowhow.md`):

```text
# 1. Hero Studio Master (1:1, pure #FFFFFF cyclorama -> Two-Pass RGBA Cutout)
Museum-grade MEGA 1000% designer art-toy 3D full-body studio portrait of "<IP_Name>" for <Brand>, standing centered from head to toe with 12% margin on a seamless pure flat white (#FFFFFF) background.
Reference 1 locks exact canonical emblem geometry on <chest/accessory>; Reference 2 locks exact brand palette (<matte obsidian / ceramic alabaster / CNC anodized silver / translucent signal visor>).
Materiality: tactile matte vinyl, tailored composite architectural coat/attire, precision CNC-milled metal hardware, subtle realistic contact shadow under feet only. Strictly zero enclosed grey shadows between ankles or straps. No text, no pedestal, no dark backdrop.

# 2. 10-Pose Character Turnaround & Domain Action Sheet (3:2, pure #FFFFFF)
Clean 2-row × 5-column studio character turnaround and action sheet (10 full-body figures total) on pure solid white (#FFFFFF). Reference 1 locks 100% identical character proportions, attire, hardware, and colors.
Row 1: FRONT, SIDE, BACK orthographic turnaround views, plus 2 domain-specific studio actions (<Action_4>, <Action_5>).
Row 2: 5 distinct expressive domain actions (<Action_6> .. <Action_10>) with crisp minimal English monospace labels beneath each figure and generous white spacing so zero ears, props, or feet clip.
```

## Flat-2D Brand Manual Spread Prompt (`gpt-image-2.6` Page-First Ref-DAG)

Use when generating reference pages/spreads for a Brand VI Manual (`references/page-ref-dag-and-reconstruction.md` & `references/paradigm-polymorphism-and-spread-choreography.md`). Always pre-pad Wave-0 canonical anchors to the exact spread aspect ratio (`1500×1000` opaque `#FFFFFF` for `3:2`) so `--ref` preserves landscape framing, and **NEVER put third-party brand or studio names (`"Brand A × Brand B"`) inside image-generation `subject:` or `composition:` fields** (image models literally print them as fake collab banners, logos, or footers — translate every aesthetic cue into pure observable material, lighting, typography, and color physics!):

```text
Flat 2D edge-to-edge horizontal brand identity manual double-page spread filling 100% of the frame (NOT a 3D mockup of an open book on a desk, NO curved pages, NO gutter shadow, NO outer table background).
Reference 1 locks exact canonical symbol geometry and counterforms; Reference 2 locks exact bespoke wordmark letterforms; Reference 3 locks <paradigm-native visual/typographic grammar OR Wave-1 panoramic world cast & lighting DNA (do NOT copy its text)>; Reference 4 locks <material/lighting or chromatic ratio>.
Spread spatial archetype: <choose 1 of the 6 non-repeating archetypes — e.g., 100% Continuous Panoramic Bleed (zero header/footer box chrome) / Full-Bleed Chromatic Immersion Chapter Breaker / Gutter-Crossing 72:28 Asymmetric Split / 3-Panel Poster Wall or 6-Frame 16:9 Launch Film / Monumental Quiet Manifesto (65%+ pure air) / Precision Specification Plate>.
Typography & hierarchy: monumental scale contrast with exact quoted display strings "<Title>" and "<Metric>", calibrated strictly to the brand's selected paradigm and 5-axis Subject-Native Register.
No 3D book on table, no page curl, no third-party brand logos or collab banners, no repetitive header/footer box chrome on panoramic spreads, no boxed SaaS cards, no dense unreadable micro-text walls, no watermarks.
```

## Standing Negative Constraints (append to every generation prompt)

Ban the AI-slop and cheap-CGI mockup signatures explicitly; models default to them:

```text
No purple-blue gradients, no floating gradient orbs, no glassmorphism,
no sparkle/star AI icons, no fake 3D depth or bevels, no neon edge glow
or backlit laser lines, no waxy plastic specular sheen, no sterile
centered Canva flat-lay grid, no crowded multi-product tabletop dump,
no watermark, no generated filler text.
```

## Art-Directed Photography & Mockup Discipline

See `references/aesthetic-art-direction.md` for the full operating system. For every physical mockup or material study:
- Prefer **single-source natural directional light** (window raking light, overcast architectural skylight) with soft fall-off and real ambient occlusion over flat studio softbox or glowing rim highlights.
- Specify **optical prime-lens shallow depth of field** (`50mm` / `85mm` at `f/2.0–f/2.8`), off-axis editorial angles, and graceful edge-bleed cropping rather than infinite CGI sharpness and dead-center symmetry.
- Introduce **tactile physical friction** (uncoated paper grain, ink absorption into cotton fibers, woven textile texture, subtle matte patina, candid human interaction) and **editorial ink pigments** rather than raw max-saturation digital RGB primaries.
- When passing multiple upstream DAG references (`A + B + C → D`), assign **orthogonal visual roles** (Geometry + Lighting/Tonal Grade + Substrate Texture + Spatial World) to keep the composition sparse and single-subject — never cram 5–7 separate objects onto one table.

## Prompt Hygiene

- Name colors and materials; do not rely on vague “modern” alone.
- State product context: developer tool, consumer app, operational SaaS, game, venue, etc.
- State what must stay fixed and what may vary.
- Use “not a logo” for foundation boards to prevent premature marks.
- Use “approved mark” for downstream outputs to prevent drift.
- Never include a concrete object metaphor unless the brand is intentionally
  pictorial and collision review has approved that object.
- Prefer verbs and spatial relationships over nouns: interrupt, align, retain,
  reverse, attenuate, branch, rejoin, offset, phase and contain.
