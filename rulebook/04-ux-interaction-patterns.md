# 04 — UX & Interaction Patterns

> [!NOTE]
> **🟡 Less on screen each round, each thing once, in the loudest place it fits.**
> Build for scanning, not reading. Lead people to the next step. Never strand a user (or the staff helping them) at a dead end, and never let the screen claim something the data doesn't say.

---

## 🖼️ Redesigns: mockup first, then build it exactly

- **For any layout change, show 2-3 clickable mockups with real data** and let the owner pick. Then build the pick exactly and compare the built screen against the mockup before shipping.
- **Incremental decluttering of a bad layout fails**; an approved mockup built faithfully lands. (Several screens went from "this is so bad" to "way better" only after this switch.)
- **Copy, colour and small fixes don't need a mockup.** Ship them and let the owner look.
- **Never two versions of one screen** (a "simple" variant beside the full one). They drift and disagree ("Needs you: 6" on one, 4 on the other). Make the one screen simpler.
- **Roll out big member/customer-facing redesigns in stages:** screenshots, then the owner's account only (per-user flag), then everyone.

---

## 🔎 Built for scanning

- **Key facts as labelled boxes, not sentences** ("Goes out · Fri 9:00", "Comes back · Sun 18:00"). If the user can't tell at a glance when something starts, the design failed.
- **No numbers on rows where nothing is wrong.** A dollar amount on every row hides the one that matters.
- **A collapsed row says what's wrong inside it** (balance owed, paperwork missing). Tabs carry a warning dot; live alerts sit above the tabs, never hidden inside one.
- **Each item appears once.** Duplicate sections ("Today" and "Upcoming" both listing the same booking) are confusing, not thorough.
- **Progressive disclosure:** essentials first, a "More details" fold for the rest (an add-vehicle form went from a wall of fields to 6 fields plus "More options").
- **Guest and customer flows are one thing per screen.**

---

## ➡️ Lead to the next step

- **After an action, offer the next one**, prefilled and skippable (job done → "Bill it?"). Five of six core flows that ended in toast-and-close were the product's biggest "what now?" gap.
- **A setup checklist derived from real data** that highlights one next step and retires itself when done. Its state lives in the database, not `localStorage` (or it resets on a second device).
- **Every KPI or attention card links to the filtered list** behind it.
- **Onboarding is one surface** (a hero and checklist), never a global welcome modal stacked on top of other greetings.
- **Put guidance where the user is looking.** If a form is blocked, the banner inside the form lists each missing field, how to find it, and jumps to it.
- **Don't hide a new control behind a precondition.** Show it disabled with the reason and the next step.

---

## 🧰 Controls

- **Every picker is type-to-search.** Native `<select>` only for tiny fixed lists (3-5 options).
- **Composers are full pages, not modals.** "Save draft" is separate from "Post"; link targets are picked from a list, not pasted URLs.
- **Confirm only real damage.** Destructive dialogs quote what will be lost, default focus to Cancel, and replace the browser's `confirm()`/`alert()`. Eight confirmation sheets in a row train people to click through all of them.
- **Ambiguous bulk actions let the user choose the mode**, default to the safe one, and never overwrite existing values silently.
- **Optimistic updates capture the previous state**, roll back and explain on error. An optimistic "On my way" that never reached the server is a lie that persists.
- **Money and odometer fields** use `inputMode="decimal"` / `"numeric"`; Return closes the keyboard on one-line fields.
- **Addresses:** structured fields with `autocomplete` tokens by default.
- **Drag and drop always has a keyboard/tap alternative** (a select or move-to menu).
- **Every typed field has a visible label.** A placeholder plus `aria-label` is not enough.

---

## 🔁 Navigation and state

- **In-app links stay in the same tab**, and Back always works (browser Back, phone Back, and an in-app back that returns to where the user came from).
- **Never strand staff at a customer's dead end.** If a customer can get stuck (pending confirmation, missing step), give the operator an override with a confirm step. Money moves stay owner-only.
- **Anything that says "live" must actually refresh**: refetch on focus, and drive every "Online", "overdue" or "3 minutes ago" from one shared ticking clock. A board that kept showing a trip cancelled four minutes earlier sent staff on a wasted job.
- **Gate a new screen on the client saying it can show it**, not on a global switch alone; older app versions otherwise get trapped on a step they can't render.

---

## 🔔 Alerts and notifications

- **Before shipping any always-on alert, run its rule on real production data and count the false positives.** One alert was wrong 9 times out of 10.
- **Suppress what the user already declared** (a known exception, a dismissed item, a saved location).
- **One notification per situation**, never one per row; put the fix on the object causing the noise rather than offering to silence a single finding.

---

## 💳 Billing screens

- Show the **current plan and upgrades only**; downgrades go through the billing portal. No downsell buttons.
- Never show the customer a fee they didn't pay as a deduction, and never show numbers that advertise weakness ("spot 6 of 50 taken").

---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [03 — Layout, Mobile & App Feel](03-layout-mobile-app-feel.md)
- [05 — Words in the UI](05-words-in-the-ui.md)
- [09 — Data, Money & Backend Correctness](09-data-money-backend-correctness.md)
