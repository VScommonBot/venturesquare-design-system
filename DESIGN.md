---
version: alpha
name: VentureSquare
description: Evidence-led editorial and business design for Korea's startup ecosystem.
colors:
  primary: "#0032CD"
  primary-dark: "#001E96"
  neutral-dark: "#212121"
  accent: "#55FFF0"
  white: "#FFFFFF"
  gray-100: "#F2F2F2"
  gray-300: "#D9D9D9"
  gray-500: "#7F7F7F"
typography:
  display:
    fontFamily: Pretendard
    fontSize: 3.375rem
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.04em"
  heading-lg:
    fontFamily: Pretendard
    fontSize: 2rem
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.03em"
  heading-md:
    fontFamily: Pretendard
    fontSize: 1.5rem
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "-0.02em"
  body:
    fontFamily: Pretendard
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: "-0.02em"
  label:
    fontFamily: Pretendard
    fontSize: 0.875rem
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "-0.01em"
rounded:
  sm: 4px
  md: 8px
  lg: 16px
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  2xl: 48px
  3xl: 64px
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.white}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: 12px
  button-primary-hover:
    backgroundColor: "{colors.primary-dark}"
    textColor: "{colors.white}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: 12px
  button-secondary:
    backgroundColor: "{colors.white}"
    textColor: "{colors.primary-dark}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: 12px
  panel-dark:
    backgroundColor: "{colors.neutral-dark}"
    textColor: "{colors.white}"
    rounded: "{rounded.md}"
    padding: 24px
  panel-light:
    backgroundColor: "{colors.gray-100}"
    textColor: "{colors.neutral-dark}"
    rounded: "{rounded.md}"
    padding: 24px
  status-highlight:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.neutral-dark}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: 8px
  divider:
    backgroundColor: "{colors.gray-300}"
    height: 1px
    width: "100%"
  muted-rule:
    backgroundColor: "{colors.gray-500}"
    height: 2px
    width: 48px
---

## Overview

VentureSquare combines editorial clarity, startup-business credibility, and restrained technical precision. Designs should feel calm and authoritative rather than decorative. Use real terminology and verified data; never invent companies, metrics, quotations, or official information.

The canonical detailed guide is `VS_DESIGN_SYSTEM.md`. This file is the normative machine-readable token layer. If prose and token values conflict, stop publication and resolve the discrepancy in the private management source before release.

## Colors

- **Primary (`#0032CD`)** is the principal interaction and structural accent.
- **Primary Dark (`#001E96`)** supports dark sections and formal emphasis.
- **Neutral Dark (`#212121`)** replaces pure black for body text and dark canvases.
- **Accent (`#55FFF0`)** is limited to one or two high-value highlights per page or slide. It is not a general background theme or body-text color.
- **Gray 300 (`#D9D9D9`)** is a structural border/divider token. **Gray 500 (`#7F7F7F`)** is limited to decorative rules, disabled visuals, and chart support; do not use it for small text because it fails WCAG AA against white.
- Partner colors do not become VentureSquare brand tokens.
- Avoid generic AI purple gradients, neon glows, and decorative color proliferation.

## Typography

Pretendard is the primary Korean and Latin family. Use Noto Sans KR and then system sans-serif only as fallbacks. Korean body text uses approximately 150–160% line height. Headlines use 120–130% line height with restrained negative tracking. Use tabular figures for KPIs, financial values, dates, IDs, and logs where supported.

## Layout

Use an 8px baseline. Prefer editorial left alignment, explicit grouping, dividers, tables, diagrams, and split panes over repeated generic cards. Public web content uses a 12-column grid with a 1280px maximum content width and at least 24px side padding. Mobile layouts preserve reading order, touch target size, and visible focus states.

## Elevation & Depth

Create hierarchy with spacing, borders, color fields, and typography before using shadows. Shadows remain subtle and functional. Do not use glow effects. Motion is limited to opacity and transform unless a documented exception is approved.

## Shapes

Use 4–8px radii for ordinary UI. A 16px radius is reserved for large grouped surfaces. Do not place the VentureSquare logo inside an ad hoc card, pill, halo, or backing box merely to improve contrast.

## Components

- Primary buttons use Main Blue and white text.
- Secondary actions use white with Deep Navy text and a visible border in implementation.
- Dark panels use Brand Black with white text; Mint may highlight one important metric.
- Tables use Light Gray headers, Border Gray dividers, Brand Black text, and visible selected/focus states.
- Every interactive component must define hover, active, focus, disabled, loading, empty, and error behavior where applicable.

## Do's and Don'ts

### Do

- Use approved SVG or transparent PNG logo variants selected for the background, language, lockup, and size.
- Preserve logo aspect ratio, clear space, and internal geometry.
- Add official logos after generative-image production rather than asking a model to redraw them.
- Verify contrast, Korean line breaks, source evidence, rights, and mobile readability before release.

### Don't

- Do not recolor, invert, trace, crop, distort, outline, shadow, or regenerate the logo.
- Do not use JPG logo files in final assets.
- Do not place a tight white box or pill behind the logo.
- Do not invent corporate facts, performance figures, endorsements, partners, or user data.
- Do not publish internal, personal, operational, credential, or unreleased information.
