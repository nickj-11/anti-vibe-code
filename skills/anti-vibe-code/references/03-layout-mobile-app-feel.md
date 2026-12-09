# 03 — Layout, Mobile & App Feel

> [!NOTE]
> **🟡 Design at 375 px first. Desktop is the enhancement.**
> Every change works on a phone and a desktop, no exceptions. "Feels like an app" comes from shared primitives, bottom sheets, instant feedback and never losing what someone typed.

---

## 📱 Phone first

- Check every change at **375, 768 and 1280+** (and **320** for public pages). No sideways scroll at 320 px or at 200-400% zoom.
- **Touch targets: aim for 44 px, 36 px minimum in dense UI.** WCAG's 24 px is the legal floor, not the goal, and an invisible `::after` hit-area extension doesn't count in audits.
- **Don't add a fourth button to a 375 px toolbar or composer**; merge the extras into a menu.
- **Full-height panes** (inbox, chat, map) opt out of page padding and spacers and scroll internally (`overflow-y: auto`, never hidden). Every page keeps its own `h1`, visually hidden if needed.
- **Inputs at 16 px or larger**, or iOS zooms the page on focus.
- No hover-only interactions, no fixed pixel widths (use `min(96vw, …)`), no right-rail layouts as primary content.
- **Respect safe areas** (`env(safe-area-inset-*)`) for anything pinned to the top or bottom.
- Test with **large accessibility text sizes**: a big text size behaves like a narrower phone. Use rem-based "cramped" variants rather than px breakpoints, and never multiply a font-scale variable into CSS (rem already carries it).
- **When a sheet or page "feels long", measure it**: content height vs viewport. 1,128 px of content in a 624 px window means 45% is below the fold; fix it with a one-open-at-a-time disclosure list, not smaller text.

---

## 🧩 Shared primitives, one of each

- **One component per pattern**: `Button` with variants, `Card`, `EmptyState`, `Sheet`, `Dialog`, one detail view per record type used everywhere. A codebase with 1,800 hand-rolled buttons cannot be re-themed.
- **Search the codebase before building a pattern.** A second bulk-select bar, a second date picker or a second toast system is a bug that hasn't happened yet.
- **Primitives default to a visible surface.** A sheet that ships transparent passes every behaviour test and still looks broken; give it a background by default (and a test that says so).
- **Searchable selects, not native `<select>`,** for filters and any list longer than a handful. Native selects and `type=date|number` inputs ignore your theme classes and look foreign in dark mode. On phones the picker opens as a bottom sheet.

---

## 🪟 Dialogs and sheets

- On phones, **modals become bottom sheets**: anchored to the bottom, rounded top corners, `max-height: 92dvh`, real swipe-to-dismiss, Escape closes, focus trapped and restored, safe-area padding.
- Data-heavy dialogs go **wide on desktop** (`min(96vw, 1500px)`), not a cramped 500 px box.
- **Never put a third-party iframe form (a payment card element, for example) inside a modal dialog** that traps focus or uses `inert`; it can silently fail to save. Give it its own page or a non-modal panel, and test the real save.
- A display class (`flex`, `grid`) on a native `<dialog>` overrides the browser's hide rule, so the closed dialog sits on the page swallowing clicks. Use `hidden open:flex`. See [14 — Platform Gotchas](14-platform-gotchas.md).

---

## 📐 Layout mechanics that bite

- **Use container queries inside an app shell.** Window breakpoints lie about how much room a page has once a sidebar or browser zoom takes space.
- **In a flex-column shell, any `overflow: hidden` child needs `flex-shrink: 0`** (`shrink-0`). Otherwise a map collapses to 2 px and a tab bar to 1 px, and the build stays green.
- **Dense tables become stacked cards on phones**; the desktop table can be sortable.
- Keep **top-level navigation to 7-8 items**; group the rest into hubs with deep-linkable tabs, and redirect old URLs.
- Keep the area above the main list nearly empty: tabs and a date row, not a stack of banners and widgets.

---

## ⚡ App feel

- **Never reload the app while someone might be typing.** Check for a new build on resume or after several idle minutes, and defer while any field has focus. Reloads that wipe a half-typed entry destroy trust instantly.
- **Page-shaped loading skeletons**, not a full-screen spinner or splash.
- **Instant acknowledgement**: pressed state on tap, optimistic UI where it is safe, a "Done" bar on numeric keypads.
- **Keep heavy libraries off the first load** (charts, maps, editors). 2.9 MB of eager JavaScript meant up to 2 seconds of parse time on a mid-range phone.
- **Every installed app knows when it is out of date**: a permanent "update to vX" banner, no close button, when the store has a newer version.

---

## 🧘 Simple by default

- **The first screen carries one idea.** Showing everything at once is confusing; cut to one headline, one control row and one result.
- **Hide what is structurally empty** for small accounts (a leaderboard of one is noise). Let simple mode graduate itself as the data grows.
- **A summary shows four facts at most**, with one primary action per state.
- **Every empty state is a next action**, never a bare "No data".
- **After an action, offer the one logical next step** (job done → "bill it?"), prefilled and skippable.
- **Long guides become short guides:** few words, big steps, timelines. People skim.
- Every new page ships with its **help entry and a small info button**; a first-visit intro may retire itself after a few visits.

---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [02 — Visual Design Without the AI Look](02-visual-design-without-the-ai-look.md)
- [04 — UX & Interaction Patterns](04-ux-interaction-patterns.md)
- [07 — Accessibility Floor](07-accessibility-floor.md)
- [12 — Native Apps & App Store Rules](12-native-apps-app-store-rules.md)
