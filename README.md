# anti-vibe-code

A rulebook and a vetted skill stack that make Claude Code build websites and apps the way a
careful senior designer-engineer would: decided before drafted, looked at before shipped, and
proven where it can hurt someone.

**Vibe coding** is accepting code nobody checked: plausible output, never run, never looked
at, "should work". This kit is the opposite **without being slow**. Rigor goes where the risk
is: a copy change gets a glance at the render; a payment change gets a test you watched fail.

Every rule in it came from a real mistake on a real shipped product (booking apps, a CRM, a
member app, marketing sites, App Store submissions), not from a style guide.

---

## Install (paste this into Claude Code)

```text
Install the "anti-vibe-code" kit for me: a rulebook plus about 60 vetted skills that make you
build websites and apps that are designed, verified and maintainable instead of vibe coded.

1. Get the kit. If I gave you a folder or a .zip of it, use that. Otherwise run:
   git clone --depth 1 https://github.com/nickj-11/anti-vibe-code.git ~/anti-vibe-code
2. Before running anything, read README.md, install.sh and THIRD-PARTY.md in the kit and tell
   me in two lines what install.sh will do. Stop and tell me if it does anything other than
   copy files into ~/.claude (no network calls, no sudo, no deleting).
3. Run:  bash ~/anti-vibe-code/install.sh --dry-run
   Show me the summary. If any skill is listed as "skipped" because I already have a
   different copy, list those and ask whether to replace them (install.sh --force backs up
   the old copy first). Otherwise go ahead.
4. Run:  bash ~/anti-vibe-code/install.sh   (add --force only if I said yes in step 3)
5. Check it worked: ~/.claude/skills/anti-vibe-code/SKILL.md and
   ~/.claude/rules/anti-vibe-code.md must exist. Count the skills that were added.
6. Tell me in a few plain lines what was installed, then give me these three tips:
   - Start a new Claude Code session so the skills load.
   - In any project, say "set up anti-vibe-code here" and you will add a DESIGN.md and a
     CONSTRAINTS.md from the templates in the anti-vibe-code skill.
   - Before calling UI work done, say "run the done checklist".
```

Or by hand: `git clone` this repo, then `./install.sh --dry-run`, then `./install.sh`.
One project only: `./install.sh --dest ./.claude` from that project's folder.

---

## What you get

| | |
|---|---|
| **An always-on rule** | `~/.claude/rules/anti-vibe-code.md`: one page, the floor (about 40 lines, so it costs little context) |
| **The rulebook skill** | `anti-vibe-code`: 17 focused chapters Claude loads only when the task needs them |
| **Project templates** | `DESIGN.md` (tokens, references, banned patterns) and `CONSTRAINTS.md` (the quality bar and budgets) |
| **~60 vetted skills** | design, typography, motion, copy, 3D, React, mobile, App Store, n8n, rigor. Each read in full before bundling |

### The rulebook

| Chapter | What it settles |
|---|---|
| [00 Oath](rulebook/00-anti-vibe-code-oath.md) | The one-page floor (also the always-on rule) |
| [01 How to work](rulebook/01-how-to-work.md) | The loop, rigor scaled to risk, scope discipline |
| [02 Visual design](rulebook/02-visual-design-without-the-ai-look.md) | The AI-look tells, hierarchy, colour, type, tokens |
| [03 Layout & mobile](rulebook/03-layout-mobile-app-feel.md) | Phone first, sheets, shared primitives, app feel |
| [04 UX patterns](rulebook/04-ux-interaction-patterns.md) | Forms, selects, dialogs, tables, flows |
| [05 Words](rulebook/05-words-in-the-ui.md) | Voice, labels, errors that say why, truthful status |
| [06 Motion](rulebook/06-motion-animation-rules.md) | Timing, easing, reduced motion, interactive demos |
| [07 Accessibility](rulebook/07-accessibility-floor.md) | WCAG 2.2 AA, done properly and proven |
| [08 Code quality](rulebook/08-code-quality-rules.md) | Structure, errors, types, no ghost code |
| [09 Data & money](rulebook/09-data-money-backend-correctness.md) | Writes, migrations, nulls, dates, idempotency, money |
| [10 Security & legal](rulebook/10-security-legal-before-launch.md) | Secrets, row-level security, the edge, FTC lines |
| [11 Verification](rulebook/11-verification-testing-rules.md) | Look at it, prove it's live, guards that fail |
| [12 Native & App Store](rulebook/12-native-apps-app-store-rules.md) | Reviewer packet, the guidelines that reject |
| [13 3D & heavy web](rulebook/13-3d-heavy-web-rules.md) | Budgets, cost table, real-GPU measurement |
| [14 Platform gotchas](rulebook/14-platform-gotchas.md) | The specific traps in CSS, React, Postgres, Stripe, email |
| [15 Skill stack](rulebook/15-skill-stack.md) | Which skill to load for which job |
| [16 Done checklist](rulebook/16-done-checklist.md) | What to check before saying "done" |

---

## Make it yours

Add a personal layer without forking: create
`~/.claude/skills/anti-vibe-code/references/90-house-rules.md` with your own shipping style,
brand sources of truth and settled decisions. The skill reads it right after the Oath, and it
wins where it disagrees. (Re-installing with `--force` backs the skill folder up first, so copy
your house rules back afterwards.)

## How the skills were vetted

Each skill was read in full before it was bundled. Removed or refused: remote installers,
self-updaters, binaries, hooks, telemetry, unpinned `npx …@latest` calls, author sales
pitches, and anything that posts, uploads, spends money or activates automations on its own.
Added: ask before paid image/video generation, draft-only for anything public, never invent
proof (stats, reviews, logos), and fixes where upstream advice was wrong for current versions.
Every skill keeps its upstream `LICENSE` and a `SOURCE.txt` describing local changes; see
[THIRD-PARTY.md](THIRD-PARTY.md).

## Safe by design

- `install.sh` copies files into `~/.claude` (or the folder you pass). No network, no sudo.
- It **never deletes**. Existing skills are skipped unless you pass `--force`, and then the old
  copy is moved to `~/.claude/.anti-vibe-backup-<date>/` first.
- `uninstall.sh` removes only what still matches the kit; anything you edited stays.

## Not using Claude Code?

The skills are plain `SKILL.md` folders. In the Claude apps you can zip any skill folder and
upload it under Settings → Capabilities → Skills; start with `anti-vibe-code`.

## Licence

MIT for the rulebook, templates and scripts. Bundled skills keep their own licences (MIT,
Apache-2.0, CC-BY-4.0); see [THIRD-PARTY.md](THIRD-PARTY.md).
