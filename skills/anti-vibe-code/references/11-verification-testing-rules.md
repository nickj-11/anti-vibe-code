# 11 — Verification & Testing Rules

> [!NOTE]
> **🟡 A UI change is not verified by a passing test. A branch is not a deploy. Merged is not live.**
> The only valid claims are the ones you watched happen: "I opened the live URL and here is what I saw", "I ran this test and it failed before the fix and passes after".

---

## 👀 Look at it (every visible change)

1. Open it in a real browser. **Screenshot at 375, 768 and 1440** (plus 320 for public pages).
2. **Actually look at the images.** List the five weakest things, fix them, screenshot again. Report only after the second look.
3. **Console clean** (no errors, no 404s) at both widths.
4. **Test with enough data.** A view tested with one or two records can't show the overflow that 14 records cause, and an empty account hides the layout bug a full one has.
5. **Test as a real user role**, not only as the admin: a throwaway account at 375 px, deleted afterwards.
7. **Both themes, and assert the theme actually switched.** A dark-only contrast sweep once hid 19 light-mode failures.
8. **Public and guest pages in a fresh browser context.** The owner's cached theme or session can hide a page that is blank for everyone else.
9. **iOS and WebView bugs in the real app shell or Simulator.** A fix that passed in Safari shipped broken in the app.
10. **Signed-in screens need a way to be seen:** a dev-only harness route or mocked-API test that renders the hardest state of each screen.
11. **Reuse the real component in previews.** A lookalike of the real card in a mockup "doesn't match the actual one" and proves nothing.

---

## 🚀 Prove it's live

- **Verify a deploy with something only the new build contains**: a new hex value, a new string, a new chunk hash. Not a variable name that already existed.
- **Wait for the build that contains your commit.** Hosting queues can skip or batch intermediate builds; a green check on the previous commit is not yours.
- **When a change "isn't showing", check what the browser loaded first** (the chunk hash, the DOM, the service worker) before re-reading the code.
- **Cache rules:** never reuse an image or OG filename without a hash or version; bump cache-busters; service-worker deny lists must handle query strings.
- **Run the real build before pushing** (`npm run build` or the project's equivalent). A bare `tsc --noEmit` at the default config can pass while the build's `tsc -b` fails.
- **Verify serverless deploys by their live content**, not the command's exit code. One audit found 55 of 184 functions were never actually deployed.
- **Never trust a silent pipe.** Print the real exit code; a "clean" check that never ran looks exactly like a pass.
- **Absence is not success.** A gate asserts the job reported; a cancelled or skipped suite is not green.
- **After back-to-back merges, re-run against the new main.** Two green branches can make a red main (a test mock is a contract with a query's exact shape).

---

## 🧪 Tests that earn their keep

- **Test the risk, not the coverage number.** One test that would have caught the real bug beats 80% coverage of code nobody runs.
- **Prove every guard fails.** Plant the bug, watch the test go red, remove it, watch it go green. A guard nobody has watched fail is not a guard.
- **Run database guards through the real app write.** A constraint or trigger tested with a hand-written `INSERT` can still be bypassed by the app's actual `upsert` path; exercise the code path users hit.
- **Bug fixes start with a failing test** when the bug is subtle or has come back before.
- **Count false positives against real data** before shipping an alert or a check. A check that fires on things the user already declared or dismissed trains everyone to ignore it.
- **Help and docs tests pin UI labels.** Rename a tab and the help-accuracy tests should break; re-run them after the last copy edit, not the first.
- **Visual snapshots** (Playwright `toHaveScreenshot`) for key pages: mask clocks, maps and live data; make baselines on the same machine that checks them.
- **Fixtures render the hardest state** (longest name, most rows, Big Text, the error) and reproduce the real padding chain. A fixture that has never failed has never guarded anything; a code comment is not a guard.
- **Time-based UI** is proven with fake timers; time-zone logic runs under `TZ=UTC` and a US zone.
- **Reproduce a customer's block on production inside a transaction that rolls itself back**, fix it, then re-verify the same way.
- **Anything not run for real is labelled "built, not validated"** in the report and the notes.
- **Accessibility and performance checks run against the live or preview URL** after the push (axe, Lighthouse mobile median of three).

---

## 🔍 Review your own work adversarially

- After building, **switch roles and attack it**: what input breaks it, what role bypasses it, what happens offline, twice, or half-way through.
- An automated audit can over-flag (one dark-mode audit flagged ten times more problems than existed). **Verify each finding** against the real tokens and the rendered page before "fixing" it.
- For risky calls (money, auth, data loss), get a **second opinion** from a fresh reviewer that sees the code, not your conclusion.

---

## 🗣️ Reporting

- Say what you checked and **what you could not check**. "Not verified on a real iPhone" is useful; "should work" is not.
- Quote the failing output when something fails. Never round a red result to "mostly passing".

---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [01 — How to Work (Process)](01-how-to-work.md)
- [16 — Done Checklist](16-done-checklist.md)
- [13 — 3D & Heavy Web Rules](13-3d-heavy-web-rules.md)
