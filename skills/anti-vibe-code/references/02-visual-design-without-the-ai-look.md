# 02 — Visual Design Without the AI Look

> [!NOTE]
> **🟡 Left alone, Claude drifts to the statistical middle of the internet.**
> Decide the direction before the code (references, a named aesthetic, tokens), refuse the default looks by name, and remove chrome before adding effects. Restraint reads as premium; decoration reads as generated.

---

## 🧭 Decide the direction first

1. **References before prompts.** Two or three real screenshots, and say exactly what to borrow from each (type, density, grid, light). "Make it modern" produces the average of the internet.
2. **Name the aesthetic in two or three words** ("calm operations console", "sun-bleached outdoor service") so it survives across sessions.
3. **Write a short plan before building:** 4-6 named hex colours, type roles, an ASCII sketch of the layout, three principles. Then challenge it: any part you would also produce for any similar brief gets revised. Say what you changed.
4. **Ground it in the subject.** Open the hero with the most characteristic thing in that business's world, not a generic gradient.
5. **Match an approved mockup exactly.** Once someone approved a design, the build is that design.

---

## 🚫 The AI-look tells: hunt and remove them

An analysis of 1,590 launched sites found about a fifth hit four or more of these. They signal "no designer looked at this".

- Inter (or Roboto) centred hero with a **pill badge above the H1**
- **One italic or coloured word** in the headline
- "Vibe-code purple", purple-to-blue gradients, big coloured glows, gradient orbs
- **Permanent dark mode with grey body text**
- **All-caps tracked eyebrow on every section**, "A · B · C" meta strings, "→" on every link
- **Cards with a coloured top or left border stripe**
- **Identical icon feature cards** in a 3-up grid; numbered 1-2-3 steps; a stat-banner row of round numbers nobody can source
- **Emoji as icons or logos**; a stock icon (a leaf, a bolt) as the logo
- Glassmorphism; stock, unthemed component-library look; one `rgba(0,0,0,.1)` shadow on everything
- Hand-built `<div>` "mockups" of the product instead of real screenshots, and "Live" chips over made-up numbers
- Ambient decoration: dot grids, drifting shapes, floating motifs
- A loading screen that only adds time

**Steer away from the default "designed" looks too** unless the brief asks for one: cream background + serif display + terracotta accent; near-black + one acid-green accent; broadsheet hairlines with zero radius; the SaaS card kit.

> [!IMPORTANT]
> **🟣 Settled calls on the grey areas**
> - **Inter / Lucide** are fine as body text and UI icons. They are a tell only when they are the logo or the page's only personality.
> - **Uppercase eyebrows** only where the brand deliberately chose them, never on every section.
> - **A pulsing "live" dot**: at most one, with a reason, and it stops under reduced motion.
> - **Two equal CTAs** are allowed in a marketing hero (filled + outline, same size). Everywhere else, one filled button per view.

---

## 🎚️ Hierarchy: one big, a few medium, the rest small

- **Pick the one thing** the viewer must see first. Only it gets to be the biggest.
- **One or two medium things** (the photo, the action, one key stat).
- **Everything else small and muted**: labels, descriptions, metadata, dates.
- **A label is smaller than its value.** "Member since" is never as loud as "Feb 2022".
- **Group with space, not boxes.** Delete borders that exist only to separate.
- **Squint test:** blur your eyes at the screenshot. If the most important thing isn't obvious in one second, it is flat.
- Asked to "make it better"? The answer is hierarchy and removal, **never a glow card plus a row of icon tiles**.

---

## 🎨 Colour

- **One accent colour.** It marks the key fact and the main action, and doubles as the focus ring. If everything is coloured, nothing is.
- **Colour marks what varies:** status, the exception, the overdue row. Not every row. The test: "does this colour change from card to card?" If not, it's decoration. A control on every row ("Mark done") stays neutral and stands out by light/dark contrast, not hue.
- **KPI tiles get fixed meanings, not a rainbow:** for example green = money in, blue = info, amber = attention, red = cost/problem, grey = counts. A new tile picks its meaning; it never invents a hue.
- **Dark full-screen moments start from charcoal (around `#17181b`), not pure `#000`**, and dark objects need a lit backdrop or rim light or they vanish.
- **Neutral greys** for surfaces unless the brand chose a tint on purpose. Semantic colours (red, green, amber) appear in status, charts and KPIs, never as decoration.
- **One status-colour map** used in every view (for example completed green, booked blue, in progress amber, cancelled grey), each also carrying a word or icon.
- **Money reads the same everywhere:** negative amounts red, totals bold.
- **Contrast-test the brand kit itself.** A palette can fail its own contrast: a mid-grey `#666` on near-black is 3.4:1 (fails), a light sky accent on white was 1.8:1, a navy button on a dark ground was 1.6:1 against its background. Assign colour roles separately for light and dark.
- **Avoid stacking three near-blacks** (`#000` / `#0c0c0c` / `#262626`) with nothing to separate them; add an elevated-surface step and strengthen borders by one notch.
- **The exact brand value on every surface**, emails, PDFs, map pins included, from one source. A framework default green in the emails instead of the brand green is the kind of thing owners notice immediately. Read brand values off the live CSS; never invent them.
- **Rebrand by overriding the theme's colour-scale variables**, not by mass-renaming classes (one rename would have touched 1,151 lines in 134 files), and lint-ban raw brand hex outside the theme file.
- **Never dim muted text with an opacity modifier**, and never reuse a status *fill* as a text colour: give words their own per-theme "ink" token. See [14 — Platform Gotchas](14-platform-gotchas.md) for the contrast traps.
- **Don't tint a hero with a colour sampled from its photo**; it hides the product and fails on the next photo.
- **Measure pixel geometry, never guess it.** Equal bottoms are not equal heights; check the tops too.

---

## 🔤 Typography

- **Two families maximum** (plus mono for data). Either the system stack or **self-hosted** woff2 with `font-display: swap` and a real fallback. **Confirm the font actually rendered**: a declared font is not a rendered font (one site's headline face only existed on Apple devices).
- **Few, clearly different sizes.** Big jumps between display and body read as designed; 400 vs 600 weight read as accidental.
- Body **16-20 px**, line height **1.4-1.6**, line length **60-70ch**.
- **Tighten large display type** (about `-0.02em`, heavier display weights down to `-0.03em`); add tracking to all-caps labels; never letterspace lowercase body.
- `text-wrap: balance` on headings, `pretty` on body.
- **`font-variant-numeric: tabular-nums`** on every money, KPI and table number. Mono for IDs, plates, VINs, timestamps. **Right-align money, left-align identifiers, never centre numbers.** This alone makes a dashboard look engineered.
- Never put a condensed display face into body copy.

---

## 🧱 Tokens before pages

- Type scale, colour roles, a **4/8 px spacing scale**, **one radius scale** (two or three steps), three durations and one easing, all in CSS variables / the Tailwind theme **before any page exists**.
- **Change values, not names.** Re-skinning by editing the token lets hundreds of screens follow without touching call sites; one radius edit can soften thousands of usages at once.
- **Dark mode by remapping tokens**, never by sprinkling `dark:` overrides on top of an already-inverted palette (that is how text goes invisible).
- One grid, one spacing scale. Most "something feels off" problems are inconsistent gaps.
- End every scrolling page with real bottom space (about 64 px) so the last button isn't glued to the edge.

---

## 🖼️ Images and proof

- **Real product screens and real photos**, in this order: the business's own photos, then free stock, then nothing. AI-generated people and fake product UIs are out.
- **Text goes on in the layout**, never inside a generated image.
- Never repeat the hero photo further down the page; never two near-identical shots side by side; fewer photos on phones.
- **Never publish a real person's photo without their explicit OK.**
- **Real proof only.** No invented testimonials, ratings, logos, customer counts or stats; an empty proof slot or a visible `[real stat needed]` beats a fake one. Fake reviews are an FTC violation, not a taste issue.
- **Interactive product demos beat screenshots** on marketing pages, if they are labelled as interactive (see [06 — Motion & Animation Rules](06-motion-animation-rules.md)).
- **Cut repetition.** Any section that says what another section already said goes. One strong proof beats a five-screen tour.
- **Generated art matches the product's existing style and is approved before it's wired in.** Never mix code-drawn SVG illustrations with generated art on one screen, and vary subjects and compositions so a series doesn't blur together.
- **Small art (stickers, reactions, badges) fills 85-90% of its square** with a compact shape and thick outline; preview it at 32 px, where it will actually live.
- **One icon style everywhere** (same tile size, radius and stroke) and one meaning per icon.

---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [03 — Layout, Mobile & App Feel](03-layout-mobile-app-feel.md)
- [05 — Words in the UI](05-words-in-the-ui.md)
- [07 — Accessibility Floor](07-accessibility-floor.md)
- [15 — Skill Stack (Load Before You Build)](15-skill-stack.md)
