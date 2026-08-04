---
name: venturesquare-design-system
description: Public VentureSquare brand/design system skill for creating VentureSquare-branded presentations, web pages, documents, reports, and visual assets. Use when applying VentureSquare official colors, typography, logo rules, PPT/HTML/document layout patterns, or when checking whether a design follows the public VentureSquare design guide.
---

# VentureSquare Design System

Public AgentSkill for applying VentureSquare's official visual identity to presentations, web pages, documents, reports, and other public-safe design artifacts.

Use this skill when:
- creating or reviewing VentureSquare-branded PPT/Slides, HTML pages, reports, one-pagers, PDFs, or visual assets
- applying VentureSquare official colors, typography, logo usage, and layout rules
- checking whether a design follows the public VentureSquare design guide
- generating public-facing brand materials that must avoid internal/private VentureSquare context

Do **not** use this skill for internal operations, credentials, private memos, HR/finance/legal details, unreleased business data, or Google Workspace permission policy. Those belong in private/internal skills.

## Canonical references

Read `VS_DESIGN_SYSTEM.md` for detailed brand rules, layout patterns, official company information, and editorial guidance. Read `DESIGN.md` for machine-readable normative tokens.

Repository roles:
- Private management source: `https://github.com/mse-lang/venturesquare-design-system`
- Canonical public distribution: `https://github.com/VScommonBot/venturesquare-design-system`

Agents without access to the private source must use the canonical public distribution. Public materials are released only after source, rights, privacy, accessibility, and validation checks pass.

## Official identity

- Brand: VentureSquare / 벤처스퀘어
- Tagline: `Connect, Build, Grow`
- Positioning: `Venture Square, Korea's Startup Hub` / `대한민국 스타트업 허브`
- Core pillars: connection, accumulation, trust

## Color tokens

Use the official palette first:

- Main Blue: `#0032CD` — primary accent, logo slash, headers, key messages
- Deep Navy: `#001E96` — dark primary backgrounds and serious emphasis
- Brand Black: `#212121` — text, dark sections, cover backgrounds
- Mint Accent: `#55FFF0` — sparse highlight only, usually 1–2 uses per page/slide
- White: `#FFFFFF` — primary canvas
- Light Gray: `#F2F2F2` — table headers, disabled boxes, section separation
- Border Gray: `#D9D9D9` — borders and dividers
- Mid Gray: `#7F7F7F` — decorative rules, disabled visuals, chart support; not small text

Avoid generic AI purple/blue gradients, neon glows, random decorative colors, and pure black `#000`.

## Typography

- Primary family: Pretendard
- Korean headlines: Pretendard Bold
- Body: Pretendard Regular/Medium
- Fallback: Noto Sans KR
- Korean body line height: 150–160%
- Korean headline line height: 120–130%
- Use tabular figures or bold numeric emphasis for KPIs.

## Logo lock and variant selection: mandatory

The VentureSquare logo is a fixed brand asset. It must not be recreated, approximated, or modified. Select the correct approved logo variant for the background and production context.

Use only approved logo assets that are either SVG or transparent-background PNG. VentureSquare may have multiple approved variants; select the correct one by background, color mode, language, and layout—not by convenience.

- `벤처스퀘어_Logo.svg` — primary vector logo source for production artwork and web use. Prefer this wherever SVG is supported.
- `assets/venturesquare-logo/variants/*.png` — exported transparent PNG variants named by language, lockup, color mode, and background context. Use these when SVG cannot be embedded.
- `[벤처스퀘어]Logo.ai` — vector original/archive source when exact production artwork is required.
- `.jpg` logo files, if present as legacy references, are not approved for final placement because they include backgrounds or raster artifacts. Do not use them in templates, screenshots, web UI, or production output.


Logo variant decision table — choose by context, never by convenience:
- **Color mode first**
  - Full-color/light-background logo: use only on white, off-white, light gray, or very pale neutral backgrounds.
  - Full-color/dark-background logo: use on Brand Black, Deep Navy, Main Blue, dark gradients, and dark photo overlays only when the approved dark-background variant exists.
  - Black/monochrome logo: use only for black-and-white printing, grayscale documents, fax/scans, newspaper/low-color output, or deliberate monochrome layouts. Do not use it in normal color templates just because it is available.
- **Language/lockup second**
  - Korean logo: use for Korean-first company materials, domestic reports, Korean PPTs, government/public-sector documents, and Korean web pages.
  - English two-line logo: use when vertical height is available and the design needs the formal English lockup. Good for cover pages, profile pages, and stacked brand blocks.
  - English one-line logo: use for narrow headers, website nav bars, footers, partner strips, and horizontal co-branding rows.
  - Symbol-under-logo / stacked lockup (Korean or English): use for centered cover marks, poster-like layouts, square-ish brand blocks, or when a vertical brand signature is intentionally needed. Do not use it in tight nav/header spaces.
- **Symbol-only third**
  - Color symbol: use for icons, favicons, compact UI marks, social thumbnails, slide page markers, and cases where brand context is already clear.
  - Black symbol: use only for monochrome/one-color contexts.
  - Dark-background symbol: use on dark/blue/navy/photo backgrounds only when the approved reversed/dark-background symbol exists.
- **Layout fit**
  - Match logo aspect ratio to the available space. Do not force a two-line or stacked logo into a horizontal nav; do not use a one-line logo where a formal stacked brand mark is required.
  - Preserve clear space and minimum size. If the chosen variant becomes unreadable, choose a different approved lockup or redesign the layout area.
  - If multiple approved variants are available, inspect the background and layout first, then select the variant. Never default to whichever file was easiest to load.
- **Missing/uncertain asset rule**
  - If the correct variant is not clearly available as SVG or transparent PNG, stop and ask for/export the correct approved asset. Do not substitute black, recolor, invert, crop, or place a white box behind another variant.

Application protocol — no logo boxes:
1. Prefer SVG (`벤처스퀘어_Logo.svg`) for web, slides exported from HTML/SVG-capable tools, vector artwork, and any reusable template.
2. Use transparent PNG only when SVG cannot be embedded. Before placing it, verify it has an alpha channel and transparent corners; if not, regenerate/export from SVG instead of using it.
3. Place the logo directly on a compatible plain background. For the main/full-color logo, that means white, off-white, or very light neutral background. Do not draw a separate white rectangle/card/pill/panel behind the logo to compensate for a dark or busy background.
4. If the surrounding design is dark, blue, navy, gradient, or photographic, use an approved white/reversed SVG or transparent PNG. If that asset is missing, change the layout to include a naturally light header/section for the main logo, or ask for the approved reversed asset.
5. A broad page/slide section may be white as part of the layout, but a tight logo-only backing box is forbidden unless the user explicitly requests a co-branding lockup container.
6. Image-generation workflow: instruct the model to leave a clean light background area, not a logo placeholder box. Add the approved SVG/transparent PNG after generation. Never let the image model draw, spell, or approximate the logo.

Variant selection rules:
- **White/light background**: use the approved `*-color-light` SVG/transparent PNG variant appropriate to the language and lockup.
- **Dark background** such as Brand Black `#212121`, Deep Navy `#001E96`, Main Blue `#0032CD`, or dark photo overlays: use the approved `*-white-dark` / reversed SVG/transparent PNG variant appropriate to the language and lockup. If missing, ask for it; do **not** create one by recoloring.
- **Black-and-white / grayscale / low-color output**: use an approved `*-black-mono` SVG/transparent PNG variant only for monochrome contexts. If only JPG reference exists, request/export the approved transparent PNG or SVG before final use.
- **Photo or busy image background**: do not place the logo directly and do not add a tight white logo box. Use a designed plain section of the layout with the correct SVG/transparent PNG variant, or request the approved reversed asset.
- **Small sizes**: prefer the symbol-only approved asset when the full wordmark would fall below the minimum readable size.

Hard rules:
- Do **not** use JPG logo files for final application. Use SVG or transparent-background PNG only.
- Do **not** add a white box, card, pill, panel, bounding rectangle, or halo behind the logo just to make it visible. Use the correct variant or a naturally compatible layout background.
- Do **not** recolor, gradient-map, trace, redraw, crop, mask, or approximate the logo with text/CSS/vector shapes.
- Do **not** distort aspect ratio. Scale proportionally only.
- Do **not** alter internal whitespace, symbol-wordmark spacing, or the blue slash.
- Do **not** add shadows, outlines, glow, tilt, patterns, or watermark effects.
- Do **not** use the logo as a decorative background or repeated motif.
- Keep clear space around the logo at least 1/2 of the symbol width.
- If the correct variant for the background, language, lockup, or layout is missing, ask for an approved asset instead of generating, recoloring, substituting, or forcing another variant.

## PPT / slide pattern

For VentureSquare presentations:

- Cover: Brand Black `#212121` and Main Blue `#0032CD` may be used for structure, but the main logo must sit directly on a naturally light area; use a white/reversed logo on dark areas only when an approved SVG/transparent PNG reversed asset is available.
- Chapter divider: left photo or visual area plus Main Blue chapter index block; right Brand Black content area.
- Content slide: White background with Main Blue header band, clear footer, two-digit page number.
- Diagram/chart: White background; Main Blue/Deep Navy primary nodes; Light Gray secondary boxes; Mint used sparingly for highlights.
- Closing/contact: Brand Black top + Main Blue bottom split.

Prefer tables, diagrams, process boxes, and clear sectioning over generic SaaS card spam.

## Web / HTML pattern

For public web pages:

- Prefer editorial left-aligned layout over generic centered hero.
- Use one primary accent: Main Blue. Mint is a sparse highlight, not a background theme.
- Keep Korean text readable: balanced line breaks, sane max-width, sufficient contrast.
- Include visible focus states, hover/active states, loading/empty/error states where applicable.
- Do not use decorative motion that harms readability or performance.

## Document/report pattern

For public reports and documents:

- White canvas, Brand Black body text, Main Blue headings or section bars.
- Tables: Light Gray header, Border Gray grid, Brand Black cell text.
- Footers: Brand Black, page number, document title. Do not use Mid Gray for 8–9pt text.
- Keep public-safe copy; exclude private operations, internal systems, credentials, personal data, or unreleased business details.

## Template screenshot examples

GPT-image2-generated virtual template screenshots are included under `assets/template-screenshots/` as public-safe visual references. They are mockups, not production templates. Use them to understand layout density, palette balance, and logo placement rules.

- Presentation cover: `assets/template-screenshots/slide-cover-template.png`
- Presentation content slide: `assets/template-screenshots/slide-content-template.png`
- Public website landing page: `assets/template-screenshots/website-landing-template.png`
- Report/document page: `assets/template-screenshots/report-document-template.png`

Important: screenshots use context-selected transparent PNG variants after layout generation: cover uses English two-line white-dark on a dark background; content/report use Korean one-line color-light; website uses English one-line color-light. Do not add a logo backing box, and do not ask image models to redraw or approximate the logo.

## Review checklist

Before finalizing a VentureSquare-branded artifact:

1. Logo variant matches background, color mode, language, lockup, and layout; uses approved SVG/transparent PNG only; no JPG and no logo backing box.
2. Official colors are used; Mint is sparse.
3. Pretendard/Noto Sans KR typography and Korean readability are preserved.
4. Layout follows the appropriate PPT/web/document pattern.
5. No fake placeholder data, generic SaaS clichés, or internal/private information appears.
6. Accessibility basics are covered: contrast, focus, states, readable type.
7. If publishing publicly, only public-safe information is included.
