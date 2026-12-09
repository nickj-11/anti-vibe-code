---
name: brand-style-references
description: Style references describing how Apple, Airbnb, Notion and Raycast build their marketing and product surfaces (color ladders, type scales, tracking, radii, elevation, section rhythm, component grammar). Use when calibrating a page or app to feel like a top-tier consumer or tool brand, when you need concrete token proportions for typography, spacing, surfaces or shadows, or when the user says "make it feel like Apple / Airbnb / Notion / Raycast". Companion to premium-brand-design-references (Linear, Vercel, Stripe). Style references only, never for copying a brand's identity.
---

# Brand Style References (Apple, Airbnb, Notion, Raycast)

Four design-system write-ups of well-known brands. Read them to learn *why* those surfaces feel
expensive, then apply the principles to the user's own brand. For dark SaaS (Linear), stark
developer (Vercel) or editorial fintech (Stripe), use `premium-brand-design-references` instead.

## These are style references, not identities to copy

- Do NOT reuse another company's logo, wordmark, name, proprietary fonts (SF Pro, Airbnb Cereal,
  Notion Sans), signature colors (Action Blue, Rausch, Notion purple, Raycast hero stripes),
  illustrations, or copy. The result must read as the user's brand, not a clone.
- DO borrow the transferable craft: single-accent discipline, surface ladders, size-specific
  tracking, weight ceilings, radius grammar, one-shadow systems, section rhythm.
- Re-derive every token from the user's own palette and fonts. Treat hex values as calibration
  ("how far apart are the surface steps", "how light is the off-white"), not values to paste.
- The files are third-party analyses (VoltAgent/awesome-design-md, MIT). Values are inferred from
  public pages and may be imprecise.
- Ignore the "Iteration Guide" lines that suggest running `npx @google/design.md lint`; that
  tooling is for editing these reference docs, not for the user's project.

## Which file to consult

| Need | Read | What it teaches |
|---|---|---|
| Product-photography-first, "museum gallery" page | `references/apple.md` | Full-bleed tiles alternating white / parchment / near-black where the color change IS the divider; one blue accent for every action; 17px body; weight 600 headlines with tight tracking; exactly one shadow, reserved for product imagery; pill CTAs; frosted sticky sub-nav. |
| Warm consumer marketplace, photo-led cards | `references/airbnb.md` | White canvas with one hot accent used scarcely; modest display weights (photos carry hierarchy); soft radius everywhere; a single three-layer shadow tier; dense card grids under an open hero; ink-colored (not gold) rating stars; 48px touch targets. |
| Friendly productivity / workspace SaaS | `references/notion.md` | Dark hero band with a real product mockup and deep diffuse shadow; pastel tinted feature cards; 8px rectangular buttons vs 12px cards; a 4-step shadow scale; dense pricing comparison table; link color distinct from CTA color. |
| Dark, keyboard-first developer tool | `references/raycast.md` | Dark-only system built on a 4-step surface ladder with no drop shadows; hairline borders on every card; white CTA as the only primary; Inter with `ss03`; keycap components; saturated accents confined to illustrations; one decorative gradient per page. |

Quick picks:
- Section rhythm without dividers: Apple (surface alternation) or Raycast (continuous dark canvas, 96px gaps).
- Elevation: Apple / Airbnb show one-shadow discipline; Raycast shows zero-shadow surface ladders; Notion shows a graded 4-level scale.
- Cards and grids: Airbnb property cards for photo-first listings; Notion pastel tiles for feature sections.
- Mobile apps and native feel: Apple's 44px targets and pill grammar; Airbnb's 48px CTAs and sticky bottom reservation bar.

## How to apply

1. Pick the closest reference by product type and mode (light photo-led, warm marketplace, friendly SaaS, dark tool).
2. Read only that file's Overview, Colors, Typography, Elevation and Do's/Don'ts.
3. Build the user's own token set (canvas, surface steps, hairline, ink ramp, one accent, type scale
   with size-specific tracking, one radius scale, an explicit shadow policy) inspired by those proportions.
4. Check contrast (WCAG 2.2 AA: 4.5:1 text, 3:1 UI and focus) on every color you derive; the references
   do not guarantee accessible contrast for other palettes, and several document no-hover / no-focus details.
