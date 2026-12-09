# 14 — Platform Gotchas

> [!NOTE]
> **🟡 Each line below cost hours the first time. Check this list before debugging the "impossible".**
> When a change "isn't showing", measure what the browser actually loaded before re-reading your code.

---

## 🎨 CSS & Tailwind

- **`overflow: hidden` in a flex column needs `flex-shrink: 0`** or the element collapses to 0-2 px with a green build.
- **Flex and grid children need `min-width: 0`** (`min-w-0`) or every `truncate` inside is inert. When something overflows, look one level up. `overflow-x: hidden` deletes the spill instead of fixing it.
- **iOS sideways panning:** `body { position: relative }` fixes it where `overflow-x: clip` alone doesn't. Reproduce in the iOS Simulator; desktop Chrome never shows it.
- **`var()` can't take an alpha suffix**; use `color-mix(in srgb, var(--x) 80%, transparent)`. Tailwind silently drops a `calc()` it can't emit.
- **`dark:` only works if the theme mechanism binds it.** Know whether the project themes by class, data attribute or CSS variables before adding `dark:` utilities; in a variable-themed app they may be dead code, in an inverted-ramp theme they can make text invisible. Judge by the rendered result.
- **Never put an opacity modifier on muted text** (`text-muted/70`); the muted token has no contrast headroom. Only icons and disabled controls get dimmed.
- **A fill colour is not a text colour.** Status or brand words need their own per-theme "ink" token. A fill that passes on dark usually fails on light.
- **Literal colours that must work in both themes:** the 500 shade (600 goes muddy on dark, 400 washes out on light). Slate-400 text on white is 2.6:1; slate-500 is the floor.
- **Text over photos:** a flat scrim band sized to the text, not a gradient that fades out behind the glyphs.
- **One documented z-index scale** with a test; page-local layers stay low and use `isolation: isolate`.
- **Anything that must clear a growing element** (a button above a composer) is sized with a `ResizeObserver`, never a fixed offset.
- **Big accessibility text sizes behave like a narrower phone.** Use rem-based "cramped" variants; never multiply a font-scale variable into CSS (rem already carries it).
- **`getComputedStyle` freezes mid-transition in a hidden tab.** Disable transitions before measuring.

---

## 🪟 Dialogs & portals

- **A display class on a native `<dialog>` shows it even when closed.** Use `hidden open:flex` (or equivalent).
- **Content portaled to `<body>` while a `showModal()` dialog is open is unclickable**: everything outside the top layer is inert. Portal popups into the nearest open `dialog` instead. (Both traps look like flaky "element intercepts pointer events" test timeouts, not app bugs.)
- **iPhone WebKit can snap a scroll-snap list inside a just-opened modal dialog back to item 0** several frames later; verify in the installed app, not Safari.
- **`transform` or `overflow: hidden` on an ancestor traps `position: fixed`** children.
- **Mobile modals often portal to `<body>`**, so tests should find them by `[role=dialog]`, not by DOM position.
- **Every open modal sets a body flag that hides floating widgets** (chat bubbles, hints), or they peek out behind it.

---

## ⚛️ React & data fetching

- **The classic freeze:** a callback recreated every render inside effect deps, plus `setState(newObject)`, makes an infinite fetch loop.
- **StrictMode double-mounts**; `mounted.current` guards that aren't re-armed in the effect kill real updates.
- **Routers reuse the detail component across `:id` changes.** Guard async results with a request/generation ref, or one record's data lands on another's page (one customer's balance showed on another's screen).
- **Two URL-param setters in one handler clobber each other**; batch them.
- **React Query:** `invalidateQueries` matches key arrays element by element, not by string prefix; a `queryFn` should return plain serialisable data (not a `Map`).
- **Adding a parameter to a function used as `arr.map(fn)`** receives the index in it.
- **Exporting a constant from a component file breaks fast refresh** for that file.
- **Maps (Leaflet):** the map measures its container once; a `dvh`-sized map needs a resize watcher. A non-permanent tooltip opens on tap on phones.

---

## 🗄️ Supabase / Postgres

- `CREATE OR REPLACE VIEW` resets `security_invoker`; repeat it every time.
- `REVOKE … FROM anon` is a no-op while `PUBLIC` holds the grant.
- `WITH CHECK` isn't evaluated on `DELETE`; split `FOR ALL` policies.
- PostgREST `onConflict` can't use a partial unique index.
- Edge-function errors: read `error.context.json()` for the real message.
- Edge functions never trust a tenant ID from the request body; functions with JWT verification off must do their own auth.
- A private storage bucket doesn't purge already-cached CDN copies; rename the object.
- Function secrets are write-only: `supabase secrets list` prints a sha256 digest, not the value. You can test a candidate by hashing it, never read the secret back, so keep the source of truth in a password manager.

---

## 💳 Stripe, email, SMS

- **ACH `completed` is not paid.** Wait for the payment to succeed.
- **`products.search` lags** behind writes; archived prices keep their `lookup_key`. Make price provisioning idempotent by lookup key, not by search.
- **Resend:** one email tag containing a character outside `[A-Za-z0-9_-]` (a `+`, an `@`) rejects the entire send with a 422.
- **SMS:** one em dash or curly quote switches the message to UCS-2 (70 characters per segment instead of 160). Keep SMS text GSM-7 only.
- **Escape every user-controlled field in email HTML.** Unsubscribe links use a token, GET is idempotent, and every token gets the same reply.

---

## 🚀 Hosting, caching, builds

- **Immutable assets cached for a year need versioned URLs** (`?v=N` or hashed names). Never re-use an image filename.
- **Don't fetch a real versioned asset URL "to check it"** before it's deployed; you can poison the CDN cache for a year. Probe with a junk query string.
- **Rapid merges starve the build queue**: hosting may cancel or skip superseded builds, and a red main blocks everyone.
- **Merging is not deploying** for serverless functions that deploy separately; grep the live code after.
- **`tsc --noEmit` can pass where the build's `tsc -b` (which includes test files) fails.** Run the real build.
- **Never trust a silent pipe:** `cmd | grep` hides the command's exit code. Print it. (macOS has no `timeout`; `timeout … | grep` fails silently there.)

---

## 📱 Capacitor & iOS

- Outbound links use the public origin, never `window.location.origin` (which is `capacitor://localhost` inside the app).
- `.env` values are baked into the build, and a build without them still succeeds. Check them.
- Native features must feature-detect: older over-the-air bundles may run on newer shells and vice versa.
- **iOS file pickers:** `capture` hides library videos; only a `video/*` wildcard shows them.
- Verify WebView bugs in the real app shell or Simulator; Safari passing proves little.

---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [08 — Code Quality Rules](08-code-quality-rules.md)
- [09 — Data, Money & Backend Correctness](09-data-money-backend-correctness.md)
- [11 — Verification & Testing Rules](11-verification-testing-rules.md)
