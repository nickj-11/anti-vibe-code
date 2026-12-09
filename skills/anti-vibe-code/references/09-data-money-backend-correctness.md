# 09 — Data, Money & Backend Correctness

> [!NOTE]
> **🟡 This is where vibe coding costs real money: double charges, lost notes, customers locked out.**
> Every guard is exercised through the app's real write, every money term is explicit, every webhook and cron is idempotent, and every migration is checked against what is live, not what the repo remembers.

---

## 🛡️ Guards that actually guard

- **Run every new trigger, constraint and row-level policy through the app's exact write path**, both the allowed case and the refused case. An `upsert` is not an `insert`: a `BEFORE INSERT` trigger also fires for an upsert's existing row, and once blocked a paying customer from a routine save.
- **Upserts need a full unique index.** PostgREST's `onConflict` cannot target a partial unique index (error 42P10 at runtime); a "link account" feature failed for months on this.
- **Prove permissions by reading the rows back** with an admin connection, never from the HTTP status. A 403 can still have written the row; a 204 can have matched zero rows.
- **If the UI states a rule, the server enforces it.** Gate on per-record truth, not a stale global flag.

---

## 💵 Money

- **Absent is not zero.** Never `?? 0` a missing price, fee or rate; a missing term is an error or a visible "not set".
- **Snapshot the terms at signing.** A sent quote or invoice renders from its stored totals, not from today's price list.
- **"Payment started" is not "paid".** Bank debits (ACH) complete days later; show "Payment started, receipt when it clears" and treat `completed` checkout sessions accordingly.
- **Unknown is not failed.** A red "failed" needs a recorded failure; a pending payment shows as pending.
- **One owner for every refund rule and fee rule**, written down, applied in one function.
- **Card forms from payment providers never go inside a modal `<dialog>`** opened with `showModal()`; they can silently fail to save. Disable saved-wallet autofill (Stripe Link) on shared staff devices, or a staff member's personal card gets offered to a customer.

---

## 🔁 Webhooks, crons and imports

- **Webhooks return 500 on any failed write** so the provider retries. Returning 200 after a failed insert means the event is gone forever.
- **Idempotency:** events arrive at least once. Record the event ID and skip repeats before any charge, email or post.
- **Crons claim the row before acting** (an atomic `update … where sent_at is null … returning`), so a crash or overlap never re-sends a message to everyone.
- **Before switching on a lifecycle cron, backfill the "already sent" rows** for existing users, or it fires the whole history at once.
- **Verify a scheduled job actually reached its target** (check the response log); one job POSTed to nowhere for months.
- **An external sync that owns a column** needs a per-field lock for manual edits and a received-at watermark so an older payload can't overwrite a newer one (a backfill was reverted within a second).
- **Log every import with per-row records** so it can be undone; that log once reversed a rogue 722-row sync.
- **Copy third-party media into your own storage.** Some platforms re-sign their URLs on every read, so stored links break.

---

## 🗃️ Schema and migrations

- **Before replacing a database function, diff the live definition** (`pg_get_functiondef`) against your new body, and confirm the hash after applying. Rebuilding from the last migration file can silently revert fixes made since.
- **Recreating a view drops its options.** In Postgres, every `CREATE OR REPLACE VIEW` must repeat `WITH (security_invoker = true)`, or anonymous users can read every tenant's rows.
- **`REVOKE … FROM anon` alone does nothing** while `PUBLIC` still has the grant: revoke from `PUBLIC, anon, authenticated`, then grant back what's needed.
- **Column-level permissions:** revoke at table level, then grant specific columns. Every new user-editable column needs its own grant, or saves report success and write nothing.
- **Hosted migrations start with `SET LOCAL lock_timeout = '2s'`** so a busy table makes the migration fail rather than freezing the live app. Run heavy checks against a local copy.
- **Back up before any repair or bulk delete.**
- **A multi-field state change is one transaction** (marking an asset "sold" also closes its recurring costs), never a bare status update.
- **Always check `error` on untyped queries** and diff selected columns against the live schema. Thirteen wrong column names once returned empty arrays without a single error.

---

## 🧮 Data semantics

- **Data the user curated beats data you derived** (a saved location beats a geocode), but check it's actually populated.
- **Map unknown enum values from vendors to `unknown`**; never store a confident value you can't vouch for, and refuse NULL overwriting a known value.
- **Recurring items keep their slot separate from their current position** (the planned date vs the date it was moved to), or the scheduler recreates a duplicate.
- **Seed edit fields from the saved value.** A notes box that starts as `''` erases the notes on the second save.
- **Dates and time zones:** `new Date("2026-03-01")` is UTC midnight, which is the previous day in the Americas. Parse with a time (`T12:00:00`) or use a date library, do date maths in the account's local zone, and show times (not just dates) for bookings.
- **"Unknown" and "zero" render differently** ("Not in yet" vs "0").

---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [08 — Code Quality Rules](08-code-quality-rules.md)
- [10 — Security & Legal Before Launch](10-security-legal-before-launch.md)
- [14 — Platform Gotchas](14-platform-gotchas.md)
