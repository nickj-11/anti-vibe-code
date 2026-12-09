---
name: premium-brand-design-references
description: Style references for premium SaaS marketing sites, describing how Linear, Vercel and Stripe build their pages (color ladders, type scales, tracking, radii, elevation, section rhythm). Use when designing or upgrading a landing page to feel like a top-tier SaaS brand, when you need concrete token values to calibrate typography, spacing, surfaces or shadows, or when the user says "make it look like Linear / Vercel / Stripe". Style references only, never for copying a brand's identity.
---

# Premium Brand Design References

Three design-system write-ups of well-known premium SaaS marketing sites. Read them to learn
*why* those pages feel expensive, then apply the principles to the user's own brand.

## These are style references, not identities to copy

- Do NOT reuse another company's logo, wordmark, name, proprietary fonts, signature gradient,
  exact brand color, or copy. The result must read as the user's brand, not as a Linear,
  Vercel or Stripe clone.
- DO borrow the transferable craft: surface ladders, restrained single-accent color, negative
  display tracking, weight ceilings, radius discipline, stacked subtle shadows, section rhythm,
  tabular figures for numbers, screenshot-led storytelling.
- Re-derive every token from the user's own palette and fonts. Treat hex values here as
  calibration ("how dark is the canvas, how far apart are the surface steps"), not as values
  to paste.
- The files are third-party analyses (VoltAgent/awesome-design-md, MIT). Values are inferred
  from public pages and may be imprecise.
- Ignore the "Iteration Guide" lines that suggest running `npx @google/design.md lint`;
  that tooling is for editing these reference docs, not for the user's project.

## Which file to consult

| Need | Read | What it teaches |
|---|---|---|
| Dark, product-led, "quietly luxurious" SaaS page | `references/linear.md` | Near-black canvas with a 4-step surface ladder, hairline borders instead of shadows, one scarce accent, aggressive negative tracking (about -4% at hero size), product screenshots as the hero of every section, no gradients or spotlight cards. |
| Stark light/dark developer-platform page | `references/vercel.md` | Ink-on-near-white with polarity-flipped dark bands as the depth cue, weight-600 display ceiling, sentence-case headlines, mono reserved for technical labels, stacked multi-offset shadows plus inset hairline, one large atmospheric gradient used only at hero scale. |
| Trust-first, data/money-heavy, editorial page | `references/stripe.md` | Thin (300) display weight with negative tracking, tabular figures (`tnum`) on every number, single filled CTA per band, composited product-UI mockups, cool tinted off-white surfaces, blue-tinted soft shadows. (The file spells the brand "Stripi".) |

Quick picks:
- Hero type scale and tracking: compare the three Typography tables and pick the one closest
  to the user's tone (Linear = dense and confident, Vercel = engineered, Stripe = airy and editorial).
- Elevation without "cheap" shadows: Vercel's stacked shadows (light UI) or Linear's surface
  ladder (dark UI).
- Pricing section: all three document pricing cards; Linear and Stripe show the featured-tier
  treatment via surface lift or polarity flip.
- Numbers, stats, prices: Stripe's tabular-figure rules.

## How to apply

1. Decide the user's mode (dark-first like Linear, or light with dark bands like Vercel/Stripe).
2. Read only the matching file's Overview, Colors, Typography, Elevation and Do's/Don'ts.
3. Build the user's own token set (canvas, 3-4 surface steps, hairline, ink ramp, one accent,
   type scale with size-specific tracking, one radius scale) inspired by those proportions.
4. Check contrast (WCAG AA) on every text and control color you derive; the references do not
   guarantee accessible contrast for other palettes.
