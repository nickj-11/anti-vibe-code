# 07 — Accessibility Floor

> [!NOTE]
> **🟡 WCAG 2.2 AA is the floor for every public page and shared component.**
> It is also a legal exposure (demand letters cite contrast, keyboard and missing labels most). Fix the source code; never install an overlay widget; never claim "fully compliant".

---

## 🧱 Non-negotiables

- **Semantic HTML first.** Every action is a real `<button>` or `<a href>`, never a clickable `<div>`. One `<h1>` per page, no skipped heading levels, one `<main>`.
- **Skip link** to `#main-content` as the first focusable element.
- **Visible focus:** a 2 px `:focus-visible` ring in the accent colour on every interactive element. Never remove outlines without an equal replacement.
- **Contrast:** text **4.5:1** (large text 3:1); controls, icons, borders and focus rings **3:1**. Muted text must still pass. "Small" means at least 12 px on phones.
- **Never status by colour alone.** Every chip carries a word or an icon; charts repeat their key numbers as text.
- **Every input has a programmatic label.** Custom input wrappers must pass the label through (one product fixed about 580 unlabelled controls). Errors are text, tied to the field, and **focus moves to the first problem** on submit.
- **Dialogs:** `role="dialog"`, `aria-modal="true"`, an accessible name, focus moved in and restored on close, background made `inert`.
- **Custom widgets follow the ARIA Authoring Practices.** Carousels and tab rows use roving tabindex (one tab stop, arrows inside: one carousel went from 11 tab stops to 3). Switches announce on/off. Wide tables scroll by keyboard.
- **Async changes are announced** with `aria-live` (toasts, saved states, results).
- **Reduced motion honoured**; nothing flashes more than three times a second.
- **Reflow:** usable at 320 px and 400% zoom without horizontal scrolling.
- Don't block paste on login fields; let password managers and passkeys work.

---

## 🎨 Contrast, done properly

- **Split the tokens:** link colour, button background and the brand accent are separate tokens, so each can clear 4.5:1 on its own background. Example: white on the brand primary was 4.42:1 (fail), so the dark-theme button background was mixed 85% primary / 15% black and re-measured live at 5.76:1.
- **Measure the rendered page**, not the design file. Re-run once animations settle (one audit flagged contrast mid-fade).
- **Text over images, video or a 3D canvas:** measure against the brightest realistic background behind the glyphs.

---

## ✅ How to verify

- **axe: 0 violations** at 1440 and 375; Lighthouse accessibility 100 on key pages.
- **Prove the checker can fail:** plant a known failure (for example `#666` on near-black, 3.45:1) and watch it get caught. Add a content census so a blank page can't "pass".
- **Manual pass** (automation catches maybe a third): keyboard only through the main flow; VoiceOver on the critical path; 400% zoom.

---

## 📄 Required pages

- A published **Accessibility Statement** (standard targeted, honest "partially conformant" status, known gaps, a real contact, last-reviewed date), linked from every footer.
- **No overlay widgets** (the "one line of JavaScript fixes accessibility" kind). They don't achieve conformance and attract lawsuits.

---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [02 — Visual Design Without the AI Look](02-visual-design-without-the-ai-look.md)
- [03 — Layout, Mobile & App Feel](03-layout-mobile-app-feel.md)
- [10 — Security & Legal Before Launch](10-security-legal-before-launch.md)
