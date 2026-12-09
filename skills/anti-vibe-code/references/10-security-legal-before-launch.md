# 10 — Security & Legal Before Launch

> [!NOTE]
> **🟡 The vibe-coded app's real risks are a leaked key, a missing permission check, and a fake review.**
> Secrets stay on the server, every row is scoped to its owner in the database itself, every public endpoint is rate-limited, and nothing on the page claims what isn't true. Not legal advice; it is the list that keeps you out of the obvious trouble.

---

## 🔑 Secrets

- **Only the public/anon key reaches the browser.** Service-role keys, API secrets and webhook secrets live on the server. `.env` is gitignored from the first commit.
- **Every paid API key has a hard spend cap** at the provider. An exposed LLM key without one can become a five-figure bill overnight.
- **Never write a secret into a repo, a note, a log or a chat.** Write where it lives, not its value. Rotate anything that may have been exposed.
- **Never echo exception text to customers**; it leaks internals (one public pay link leaked payment-account IDs through an error).

---

## 🧱 Access control lives in the database

- **Every feature is scoped by tenant/owner.** Every table has row-level security; the server re-derives the tenant, never trusting the client's claim.
- **Test it adversarially:** as tenant A, try to SELECT, INSERT, UPDATE and DELETE tenant B's rows. All four must fail.
- **Hiding a button is not access control.** Gate in the database or the server; the UI gate is a convenience.
- **Privileged functions** (`SECURITY DEFINER` or equivalent) that write money or personal-data tables must check the caller's role inside the function. `WITH CHECK` policies do not apply to `DELETE`; write a `USING` clause for it.
- **Column-level protection** needs a function or a separate table, not just a view. Revoke at table level, then grant columns; users must never be able to edit their own tenant or role column.
- **Put the role check on the write policy**, not just the read policy. A read policy is not a write guard (one "viewer" role could delete documents).
- **Prove access rules by reading the rows back** with an admin connection. HTTP status codes lie: a 403 can still have written, a 204 can have matched nothing.
- **A client-side "view as another role" preview is not row-level security.** Never diagnose (or dismiss) a leak from it.
- **Serverless functions never trust a tenant ID from the request body**; functions with JWT verification switched off do their own auth.
- **AI agents inside the product:** must-not rules in code, tools run as the signed-in user, money and messages need a human Confirm tap.
- **No account enumeration:** sign-up and reset flows give the same answer whether or not the email exists, and never name the account it belongs to. Never email passwords.
- **Analytics never receive email, phone or address**; minors stay anonymous. Tell customers before adding a new data vendor.
- **Storage buckets private by default**, served through short-lived signed URLs; no anonymous "list" policies.

---

## 🛡️ The edge

- **Validate on the server**, not just in the form (client validation is a UX nicety).
- **Rate-limit every public endpoint** (for example 20 requests per IP per hour for sign-up, contact and booking forms).
- **Bot protection** on login and sign-up (a CAPTCHA-style challenge), a WAF rule set, leaked-password checks on, minimum password length 10+.
- **Security headers:** HSTS, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`, frame protection, and a CSP: enforce the structural parts now, run the full policy in Report-Only for about a week, then enforce it.
- **Parameterized queries only.** No string-built SQL, no API keys in URLs.
- **Write the failure-path tests:** payment fails, double booking, token expires mid-request, database down.

---

## ⚖️ Legal lines

- **No fake reviews or testimonials**, AI-written ones included (FTC rule in force since October 2024, civil penalties per violation). No invented customer counts, stats, logos or press badges.
- **Likeness:** a real person's face or voice in marketing needs written consent. Never publish someone's photo without their OK.
- **Subscriptions:** clear auto-renewal terms next to every purchase button, cancellation as easy as sign-up, a reminder before a trial converts.
- **Privacy:** a real privacy policy (with a "Your Privacy Choices" link where state law requires it), terms with click-to-accept, and a cookie banner whose "Reject" actually stops analytics. One source of truth per policy.
- **Accessibility statement** and WCAG 2.2 AA (see [07 — Accessibility Floor](07-accessibility-floor.md)). Never claim "fully compliant".
- **Music and media:** use commercially licensed audio for business social accounts; never remove a third-party watermark; never fake a third-party logo.
- **Trademarks:** search before naming a product; a common dictionary word is hard to protect.

---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [09 — Data, Money & Backend Correctness](09-data-money-backend-correctness.md)
- [11 — Verification & Testing Rules](11-verification-testing-rules.md)
- [16 — Done Checklist](16-done-checklist.md)
