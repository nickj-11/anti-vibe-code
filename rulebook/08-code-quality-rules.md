# 08 — Code Quality Rules

> [!NOTE]
> **🟡 One way to do each thing, in one place, that fails loudly.**
> Vibe-coded apps rot because the same rule lives in five files, errors vanish into `console.log`, and nobody knows which copy is real. One helper, one engine, one component per concern, and every write checked.

---

## 🧱 One source of truth

- **One engine per business number.** Totals, balances, mileage, profit: computed in one module and read by every screen. Three screens that each recomputed "profit" drifted 6-10% apart.
- **One status rule, one "owed" rule**, shared by the card, the row and the sort. A card saying "Owes $X" under a total that excludes it is a trust bug.
- **One component for a stateful flow** (check-in, handover, checkout), mounted everywhere it appears, with a test that fails if a screen bypasses it. Two surfaces writing the same row overwrite each other.
- **Side effects live in one helper that every writer calls** ("task completed → schedule reminder"). Grep for every writer before adding a new one; reminder chains once broke on five of six completion paths.
- **When a rule must exist in two runtimes** (browser and server), keep exactly two copies and pin them with a parity test.
- **Generated content has one source** (changelog, help guides). Never hand-edit the generated output.

---

## 🧹 Clean code, briefly

- **Small, focused files** (200-400 lines typical, 800 max), organised by feature, not by type. Functions under about 50 lines; nesting no deeper than four.
- **Immutable updates**: return new objects; don't mutate inputs.
- **Types at the boundaries:** explicit types on exported functions and props; `unknown` (then narrow) for external data, never `any`.
- **Validate at system boundaries** with a schema (form input, API bodies, webhook payloads, CSV rows). Fail fast with a clear message.
- **No hardcoded magic values**: constants or config, named for what they mean.
- **No ghost code:** delete unused exports, commented-out blocks, debug logs and "temporary" flags once they're done.
- **Search before you build.** Reuse the existing primitive, hook or helper; if two exist, consolidate rather than add a third.

---

## 🚨 Errors

- **Handle errors at every level; never swallow one silently.**
- **Check the write before claiming success.** `const { error } = await …; if (error) { …; return }` comes before any success toast or modal close. Loops report "Updated 8 of 10, 2 failed". About 30 handlers in one app showed green over silent data loss before this rule.
- **One `friendlyError()` helper** turns caught errors into a reason plus a next step for the user; full detail goes to the server log.
- **Read the real error body from serverless functions** (for example `error.context.json()` with Supabase functions); otherwise every failure looks like a generic "non-2xx".
- **Retry transient blips quietly** (a few attempts with backoff); only real failures reach the user.
- **Fail loud on money and status reads.** Never render `$0` or "all caught up" when the read failed. Don't let a list's error state depend on a separate stats call.
- **A helper step never fails the main action** (a thumbnail that fails to generate must not lose the upload).
- **Offline queues and AI calls need a terminal state**: "failed, tap to retry", plus timeouts and a Stop button for long AI requests.

---

## 🤖 AI features inside the product

- **Put the must-not rules in code, not in the prompt.** A model told "wait for a yes" still fired five deletes in testing. Tools run with the signed-in user's permissions; money moves and outbound messages need a Confirm tap in the UI.
- Log what the model proposed and what actually ran.

---

## 🔀 Working in a shared repo

- **One concern per change.** Stage explicit paths; never `git add -A` in a checkout other sessions use.
- **Use your own worktree** off the latest main for parallel work; never `pull --autostash` in a shared checkout.
- **Re-check sequence numbers** (migrations, IDs) right before applying; someone else may have taken yours.
- **Deploy the backend before the frontend that calls it.**
- **Don't enforce a new requirement on clients** (a new header, a new auth field) until every shipped client sends it.

---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [09 — Data, Money & Backend Correctness](09-data-money-backend-correctness.md)
- [11 — Verification & Testing Rules](11-verification-testing-rules.md)
- [14 — Platform Gotchas](14-platform-gotchas.md)
