---
name: anti-vibe-code
description: The anti-vibe-code rulebook for building websites, web apps and mobile apps that are designed, verified and maintainable instead of plausible-looking. Load BEFORE writing or changing any UI, page, component, landing page, dashboard, app screen, form, dialog, animation, database write, payment or auth code, and BEFORE saying such work is done. Also load when the user says something looks "vibe coded", generic, AI-made, flat, cluttered, or asks to make it better.
license: MIT
---

# Anti-Vibe-Code

Vibe coding is shipping code nobody checked: plausible output, never run, never looked at.
This skill is the opposite, without being slow: small changes, look at the render, prove the
part that can hurt someone, ship, report plainly. Rigor goes where the risk is.

## How to use it

1. **Always read `references/00-anti-vibe-code-oath.md` first.** One page. It is the floor.
   If `references/90-house-rules.md` exists, read it next: it is the owner's personal layer
   (their shipping style, brands, settled decisions) and wins where it disagrees.
2. **Read only the references that match the task** (table below). Don't load all of them.
3. **Load the matching skills** from `references/15-skill-stack.md` before the first draft,
   not after it already looks generic.
4. **Before saying "done", walk `references/16-done-checklist.md`** for the kind of change you made.

| The task touches | Read |
|---|---|
| Any work at all: planning, scope, how to report | `01-how-to-work.md` |
| Look and feel, a landing page, "make it better" | `02-visual-design-without-the-ai-look.md` |
| Phones, layout, app shell, sheets, navigation | `03-layout-mobile-app-feel.md` |
| Forms, selects, dialogs, tables, flows, empty states | `04-ux-interaction-patterns.md` |
| Any visible text, errors, toasts, marketing copy | `05-words-in-the-ui.md` |
| Animation, transitions, interactive demos | `06-motion-animation-rules.md` |
| Anything public-facing or a shared component | `07-accessibility-floor.md` |
| Writing or reviewing code structure | `08-code-quality-rules.md` |
| Database writes, migrations, money, dates, imports | `09-data-money-backend-correctness.md` |
| Secrets, auth, permissions, launch, legal claims | `10-security-legal-before-launch.md` |
| Proving it works, tests, deploys | `11-verification-testing-rules.md` |
| iOS/Android apps, Capacitor, App Store review | `12-native-apps-app-store-rules.md` |
| three.js, WebGL, heavy scroll scenes | `13-3d-heavy-web-rules.md` |
| CSS, React, Supabase/Postgres, Stripe, email, hosting traps | `14-platform-gotchas.md` |

`references/README.md` is the index with one line per file.

## "Set up anti-vibe-code here" (per project)

When asked, or when starting real UI work in a project that has neither file:

1. Read the project first: its CSS variables / Tailwind theme, shared components, existing
   `CLAUDE.md`, build and test commands.
2. Copy `templates/DESIGN.md` and `templates/CONSTRAINTS.md` into the project root and fill
   every `[ ]` from what the code already says. Measure today's numbers rather than guessing.
3. Ask the owner only what the code can't answer (the three-word aesthetic, references,
   banned patterns), in one short message.
4. Add one line to the project's `CLAUDE.md`: "Read DESIGN.md and CONSTRAINTS.md before UI work."

## Precedence

- The user's own instructions and the project's `CLAUDE.md` / `DESIGN.md` / brand kit win over
  this rulebook. Where they are silent, this rulebook applies.
- Accessibility and security floors are never traded away for looks or speed.
- If a rule here conflicts with what you can see in the installed library version or official
  docs, the docs win; note the conflict to the user in one line.
