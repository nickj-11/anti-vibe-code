# 05 — Words in the UI

> [!NOTE]
> **🟡 Every word on screen is either true and useful, or it goes.**
> Plain sentence-case English, the user's words not the code's, errors that say what happened and how to fix it, and no claim the product can't back up.

---

## ✍️ Voice

- **Sentence case** everywhere; Title Case only for proper nouns. Second person ("your bookings").
- **No hype, no exclamation energy, no emoji** in product UI.
- **No em dashes or en dashes** in UI, meta or share copy. Use a full stop, comma or colon. (One em dash also forces an SMS into the 70-character encoding.)
- **Banned copy tells:** "unlock", "elevate", "seamless", "game-changer", "supercharge", tidy groups of three, em-dash rhythm, round-number stat rows nobody can source, "Unlock the power of X today!".
- **Anchor features to a moment in the user's day**, with one real number per claim, instead of "optimize your utilization through data-driven insights".

---

## 🏷️ Labels and naming

- **Name things in the user's words**, never internal ones: no internal plan names, scoring names, raw codes, compact dates like `260928`, admin notes or vendor jargon on customer screens.
- **One word per concept, app-wide.** If it is a "locker" on one screen it is never a "closet" on another; if they are "staff" they are never sometimes "drivers".
- **Labels must work without hover tooltips**, because phones never see them. Rename until the label alone is enough.
- **A button says exactly what happens**, and the same verb carries through ("Publish" → "Published", not "Submit" → "Success").
- **Don't say the same thing twice** on one screen.
- **Remove "Coming soon" tiles**, promises of removed features, and links to empty pages.
- **State intervals in one unit.** A correct behaviour the operator can't verify at a glance reads as a missing feature.
- **Public pages pitch outcomes**, never internals: no webhooks, migrations, row-level security, function names or vendor names.
- **Use the exact product name** on every surface. Retired names get swept, not left in a footer.
- **Plain words over insider jargon:** "Pending confirmation", not "Awaiting partner"; "Needs you", not "Needs attention". Read the screen as a first-time user.
- **Check direction and status words against real data.** "Check-in" on a car that is coming back reads backwards to the person doing it. Where the user's own industry has a word, use theirs.
- **Banned words get a guard test** and a grep before writing copy. A one-word-per-concept rule drifted back across five commits by sessions that didn't know it; write the exceptions list down too ("staff", but "driver's license" stays).
- **After renaming a label, grep it everywhere** (code, help content, guides, tests), regenerate generated docs, and re-run the help tests after the final edit.
- **No "x/y" when there is no cap.** "10/10" reads as "full"; show a headcount instead.
- **Locked rewards say how to unlock them** ("Unlocks at Level 5"), or people read them as already theirs.
- **Never show numbers that advertise weakness** ("spot 6 of 50 taken"), and never show a customer a fee they didn't pay as a deduction.
- **A null ID renders nothing**, never "#null"; an included item says "Included", never "$0.00".
- **Keep internal policies internal.** Less text: no caption under every tile, short pop-ups.
- **Never ship default legal text** (terms, waivers, agreements). Ask the owner to paste their own.

---

## ⚠️ Errors and status

- **Errors say what happened and how to fix it**, in plain English, without apologising. Never show a raw `err.message`, a stack trace, an HTTP code or a database error to a customer. Route every caught error through one helper that maps known failures to sentences ("You don't have permission to do that. Ask the account owner.").
- **Never report false success.** If part of the work failed, say exactly what didn't save and where to fix it. Ten flows that said "done" while half the work failed is how users stop trusting a product.
- **Important results stay on screen.** A failed login shown only as a toast that fades in two seconds is a failed login the user never saw.
- **Status labels must be literally true.** Don't show "Sent" when nothing was emailed; "Deposit saved to this quote" is not "Deposit requested".
- **Every claim on a public page matches the code.** Grep the code, not the docs or the old site. If the code doesn't do it, fix the code or remove the claim (one site claimed instant payouts and a native app that didn't exist). Prices and limits come from the one source of truth, with a test that fails on drift. Date any claim about a competitor.
- **Copy matches behaviour exactly:** say when a delayed setting takes effect; "Part done" (not "Recorded") when photos are missing; toasts name what was done and read the server's reply, never "Sent" over nothing.
- **Unknown is not zero and not failure:** "Not in yet" rather than a dash or a red "failed" while a payment is still clearing.

---

## 🧪 Proof and examples

- **Never invent numbers, members, testimonials, reviews, logos or press.** Use a visible placeholder (`[COUNT]`, `[real stat needed]`) or leave the slot out.
- **Screenshots and demos use a fictional demo account.** Real names become "My Name", emails become `me@example.com`.
- Placeholder copy never ships: no lorem ipsum, no "John Doe", no `test123` in a production screenshot.

---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [02 — Visual Design Without the AI Look](02-visual-design-without-the-ai-look.md)
- [04 — UX & Interaction Patterns](04-ux-interaction-patterns.md)
- [10 — Security & Legal Before Launch](10-security-legal-before-launch.md)
