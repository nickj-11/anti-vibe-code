# 16 — Done Checklist

> [!NOTE]
> **🟡 Walk the block that matches the change. Skip the ones that don't apply.**
> A copy change needs four checks, not forty. Anything you could not check goes in the report as "not checked", never as "should work".

---

## 🟢 Every change

- [ ] It does what was asked, and nothing unrelated changed in the diff.
- [ ] It reuses the existing component/helper; no second way of doing the same thing.
- [ ] No ghost code: stubs, fake data, commented-out blocks, debug logs, `TODO: wire up`, unused exports.
- [ ] The real build passes (the project's build command, not just a type check).
- [ ] The report says what changed, whether it works, and what was not checked.

## 🎨 Anything visible

- [ ] Screenshot at **375 and 1440** (plus 768 for app layouts, 320 for public pages), and I looked at them.
- [ ] **Squint test:** one obvious most-important thing; labels quieter than values.
- [ ] **No AI-look tells** (pill badge over a centred hero, gradient glow, emoji icons, stripe cards, identical icon-card grid, eyebrow on every section, invented stats).
- [ ] Tokens only: no new hex values, ad-hoc spacing or one-off radius.
- [ ] One accent, one filled button per view, status carries a word or icon.
- [ ] Numbers use tabular figures; money right-aligned and consistent.
- [ ] Works at Big Text sizes and in dark mode, if the product has them.
- [ ] Empty, loading and error states exist and look intentional.
- [ ] It matches the approved mockup, if there was one.
- [ ] Console clean; no 404s.

## ✍️ Any words

- [ ] Sentence case, user's vocabulary, no hype, no em dashes.
- [ ] Errors say what happened and how to fix it; no raw error text.
- [ ] Status and success messages are literally true.
- [ ] No invented proof; claims match what the code does.
- [ ] If a label changed: help text and tests that pin labels were updated.

## ♿ Public page or shared component

- [ ] Real buttons and links, visible focus, labels on every input, skip link.
- [ ] Contrast measured on the rendered page (4.5:1 text, 3:1 UI).
- [ ] Keyboard-only pass through the main flow; reduced motion honoured.
- [ ] axe clean at both widths.

## 🗄️ Data, money, auth, migrations, deletes

- [ ] A test for the specific risk, and I watched it fail before the fix.
- [ ] The guard was exercised through the real app write path, not a hand-written query.
- [ ] Nulls, empty strings, time zones and duplicate submissions considered.
- [ ] Access enforced in the database/server, tested from another tenant's account.
- [ ] Migration checked against the live definition it replaces; reversible or backed up.
- [ ] Anything that messages people, charges, posts or deletes waited for a yes.

## 🚀 Shipping

- [ ] Pushed, and the deploy that contains **this** commit finished.
- [ ] Opened the live URL and confirmed something only the new build has.
- [ ] Slow checks (Lighthouse, axe, snapshots) run against live/preview; red means fix forward.
- [ ] Native apps: version/build bumped, update banner will fire, reviewer notes current.

---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [00 — Anti-Vibe-Code Oath](00-anti-vibe-code-oath.md)
- [11 — Verification & Testing Rules](11-verification-testing-rules.md)
