# 12 — Native Apps & App Store Rules

> [!NOTE]
> **🟡 A person reviews every App Store build by hand.**
> Give them a working demo login, real-looking data, native value beyond a wrapped website, and an iPad layout. Prepare everything; the human owner signs in, accepts agreements and presses Submit.

---

## 📦 The reviewer packet (have it ready before submitting)

- **A working, non-expiring demo login** on a comped account, written in the review notes.
- **Seeded, realistic demo data** so the first screen isn't empty. Delete review-only records after approval.
- **A live privacy policy URL**, no dead links anywhere in the app.
- **Release notes that match the build.**
- **Screenshots from the real app** with a fictional demo organisation; captions are benefits, 3-6 words, readable as a thumbnail; no prices, no "#1", no admin screens.

---

## 🧾 Guidelines that cause rejections

| Guideline | What it means in practice |
|---|---|
| **4.2 Minimum functionality** | Show native value (push notifications, camera, native payments, offline), not a website in a frame. Ship the bundled build; a remote-URL build makes taps feel dead |
| **4.0 Design (iPad)** | A universal build needs a real iPad layout and iPad screenshots. An iPhone layout stretched onto an iPad gets rejected as "too zoomed in" |
| **3.1.1 In-app purchase** | Hide every digital-purchase surface inside the native app (gate it behind an `isNativeApp()` check) and audit them all; one leak is enough. Physical services may use a normal card processor (3.1.3(e)) |
| **5.1.1(v) Account deletion** | Deleting the account happens in the app, and cancels any subscription first |
| **4.8 Sign in with Apple** | Required whenever another social sign-in (Google, etc.) is offered |
| **2.3.x Accurate metadata** | Screenshots show the real app; no competitor names in keywords |

Run the `capacitor-apple-review-preflight` skill before every submission and after any rejection.

---

## 🔧 Hybrid (Capacitor / WebView) specifics

- **Build every customer-facing link from the public web origin**, never `capacitor://localhost`. A shared link that opens a local scheme is broken for the recipient.
- Some web services (CAPTCHAs, certain OAuth flows) refuse to run inside the app's local origin; route them through a page on the real domain.
- **Self-host fonts and assets**; the app may open on weak gym or venue wifi.
- **Native video** plays through the platform player where the WebView can't.
- **Over-the-air updates** only for web-layer changes; anything touching native code or permissions goes through the store.
- **Every app shows a permanent "update available" banner** when the store has a newer version.

---

## 🤝 Who presses the buttons

- Claude prepares builds, metadata, screenshots, review notes and the checklist.
- **The owner signs in, enters passwords, accepts agreements, and says "submit".** Set release to manual so approval doesn't ship by surprise.

---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [03 — Layout, Mobile & App Feel](03-layout-mobile-app-feel.md)
- [11 — Verification & Testing Rules](11-verification-testing-rules.md)
