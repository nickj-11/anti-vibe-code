---
name: design-review
description: Live-browser design QA loop for web UI changes - screenshot, critique against a checklist, fix, re-screenshot. Use after building or changing any page or component, before telling the user a UI change is done, when asked to "review the design", "check how it looks", "polish this page", or to review a PR with visual changes. Covers interaction states, the 1440/768/375 viewport matrix, visual polish, WCAG 2.2 AA, robustness (empty/loading/error/overflow), console errors, and optional Playwright visual-regression baselines.
---

# Design Review (screenshot -> critique -> fix loop)

Adapted from Patrick Ellis' OneRedOak/claude-code-workflows design-review agent (MIT). The core idea: **judge the rendered UI, not the code.** Claude's first draft is rarely its best; looking at a real screenshot and critiquing it against a fixed checklist is the single highest-leverage step for UI quality.

> **Local rules (kit):** Review is read-only on production: never submit real forms, send messages, charge cards or delete data while testing; use local/preview URLs or test accounts from the project's seed files. Never invent proof (stats, reviews, logos) when fixing copy. Keep the loop fast: a copy/colour change gets one screenshot pass, not the full seven phases (see `development-workflow.md`).

## Tools (use whatever this session has)

- **Browser pane** (`mcp__Claude_Browser__*`): `navigate`, `resize_window` (presets mobile/tablet/desktop), `computer` screenshot/zoom, `read_page`, `read_console_messages`. Preferred for local dev servers.
- **claude-in-chrome** for logged-in or deployed pages.
- **Playwright** (MCP or a script) for scripted states and visual-regression baselines.
- Contrast/axe: run axe-core in the page via `javascript_tool` when available, or `npx @axe-core/cli` only if the project already has it.

## Quick check (every UI change, ~2 minutes)

1. Identify every changed view.
2. Open each at **1440px** and **375px**; screenshot.
3. Compare against the request and `references/design-principles.md` plus any project brand doc (`DESIGN.md`, `context/style-guide.md`, tokens file).
4. Read the console for errors.
5. Fix what is wrong, re-screenshot, and only then report done.

## Full review (features, redesigns, PRs)

Run the phases in order. Take screenshots as evidence.

0. **Prep** - read the PR/diff or the request; know the intended user flow. Start at 1440x900.
1. **Interaction & flow** - run the primary flow; check hover, active, focus, disabled states; destructive actions confirm; perceived speed (skeletons vs spinners, no layout jump).
2. **Responsive** - 1440, 768, 375. No horizontal scroll, no overlap, touch targets >= 24px (44px preferred on phones), sticky elements don't cover content, iOS safe areas.
3. **Visual polish** - alignment to one grid, consistent spacing scale, type hierarchy (one clear H1, restrained sizes, body 16px+, line length ~45-90 chars), one accent colour, image quality and cropping, nothing that reads as AI template (purple gradient hero, emoji icons, card soup, everything centred, generic 3D blobs, fake stats). Use `audit-ai-design-slop` for a deeper slop pass.
4. **Accessibility (WCAG 2.2 AA)** - full keyboard pass in tab order, visible focus everywhere, Enter/Space activate, semantic landmarks and headings, labels on every input, alt text, contrast 4.5:1 text / 3:1 UI, `prefers-reduced-motion` honoured, usable at 320px / 400% zoom.
5. **Robustness** - invalid form input and error copy, long names/numbers/overflow, empty states, loading states, error states, slow network.
6. **Code health** - tokens instead of magic numbers, existing components reused, no one-off colours.
7. **Content & console** - grammar, consistent terminology (one name per concept, e.g. always "staff", never sometimes "driver"), no lorem ipsum, no console errors or 404s.

## Reporting

Describe the problem and its impact, not just the CSS fix ("the spacing between the price and CTA is tighter than the rest of the card, so the CTA looks detached" beats "add 8px"). Open with what works. Triage every finding:

```markdown
### Design Review Summary
[What works + overall verdict]

#### Blockers        (broken, inaccessible, or misleading - fix now)
#### High-Priority   (fix before shipping)
#### Medium          (follow-up)
#### Nits            (prefix "Nit:")
```

Attach or reference the screenshot for each visual finding. When asked to fix rather than report, fix Blockers and High first, re-run the quick check, and show before/after screenshots.

## Visual regression (optional, for pages that must not drift)

Playwright's built-in snapshot compare is enough; no paid service needed.

```ts
// tests/visual.spec.ts
import { test, expect } from '@playwright/test';
for (const w of [375, 768, 1440]) {
  test(`home @${w}`, async ({ page }) => {
    await page.setViewportSize({ width: w, height: 900 });
    await page.goto('/');
    await page.emulateMedia({ reducedMotion: 'reduce' });   // freeze animations
    await expect(page).toHaveScreenshot(`home-${w}.png`, { fullPage: true, maxDiffPixelRatio: 0.01, mask: [page.locator('[data-dynamic]')] });
  });
}
```

Baseline with `npx playwright test --update-snapshots` only after the user has approved the look; mask clocks, maps and live data. Snapshots are OS/font specific, so generate them on the same machine/CI image that checks them.

## References

- `references/design-principles.md` - S-tier SaaS checklist (tokens, components, layout, tables, settings panels, CSS architecture).
- Related skills: `audit-ai-design-slop`, `web-design-guidelines`, `typography`, `motion-design`, `review-animations`, `redesign-existing-projects`.
