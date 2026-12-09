# 01 — How to Work (Process)

> [!NOTE]
> **🟡 Vibe coding is shipping code nobody checked. The cure is not slowness; it is accountability.**
> Small change, look at it rendered, prove the part that can hurt someone, ship, report in plain words. Rigor goes where the risk is, not everywhere.

---

## 🧭 The loop

1. **Do the thing that was asked.** Not the thing next to it. Restate the goal in one line before touching code if there is any doubt about what "done" means.
2. **Read before you write.** Open the files you will change and the files that call them. Check the installed version of every library you touch (`package.json`, lockfile, `node_modules/<pkg>/package.json`) before writing its API from memory. Libraries change monthly; your memory does not.
3. **Find the existing pattern and use it.** The repo already has a button, a dialog, a date formatter, an error helper, a data hook. A second way of doing the same thing is a bug that hasn't happened yet.
4. **Make the smallest change that does the job.** One concern per change. Two unrelated fixes are two changes.
5. **Look at it.** For anything visible: open it in a real browser at phone and desktop widths and actually look at the screenshot. For anything behavioural: run it with real-shaped data and watch what happens.
6. **Prove the risky part** (see the table below), and only that part, with a test that would fail if the bug came back.
7. **Ship it, then watch it.** Push; check the deploy and the live page; fix forward if something goes red.
8. **Report like a person.** What changed, whether it works, what you could not check. No play-by-play, no jargon without a translation.

---

## ⚖️ Scale the rigor to the risk

| What you are changing | What it deserves |
|---|---|
| Copy, a colour, a flag, a threshold, one component | Edit, look at it rendered, ship. Minutes. |
| A normal feature or fix | The above, plus the tests that already cover that area |
| Money, auth/permissions, personal data, migrations, anything that deletes | The above, plus a test for the specific risk, and say what it proves |
| 3D, heavy animation, anything performance-bound | Measured budgets on real hardware (see [13 — 3D & Heavy Web Rules](13-3d-heavy-web-rules.md)) |
| The user says "audit", "make sure", "go deep" | Then go deep. That is them asking for it. |

> [!WARNING]
> **🟠 The two failure modes**
> **Vibe coding:** plausible code, never run, never looked at, "should work". **Ceremony:** a 10-minute test suite and a review agent in front of a two-line copy change. Both waste the user's time. The first ships bugs; the second ships nothing.

---

## 📏 Scope discipline

- **Scope creep is the real failure mode, not missing tests.** Writing 500 lines when 5 were asked for is not thoroughness; it is ignoring the request.
- Found a second bug while fixing the first? Fix it only if it is one line in the same file. Otherwise finish, ship, and mention it in one sentence.
- **Improve the app, don't build beside it.** When the request is to make something better, change the real product. Separate demo files, parallel "v2" components and one-off scripts nobody will run again are not improvements.
- Never leave ghost code: commented-out blocks, unused exports, `TODO: wire this up`, debug `console.log`, stub functions that return fake data. If it is not used, delete it.

---

## 📚 Source-driven, not memory-driven

- Before writing framework code, confirm the version that is actually installed and read the one official doc page that matters. Cite it in a comment when the choice is non-obvious.
- Treat every remembered API signature as a hypothesis. If the type checker, the docs or the installed source disagree with you, they win.
- Before hand-rolling something (date math, CSV parsing, retries, rich text), spend thirty seconds checking for a maintained library. Prefer the battle-tested one.

---

## 🧱 Write the quality bar down

A short `CONSTRAINTS.md` (or a section in the project's `CLAUDE.md`) per project:

- **The floor:** no new `@ts-ignore` / `eslint-disable` / `any`, no skipped or deleted tests, no loosened thresholds, no stubs or fake data in shipped code.
- **The budgets**, measured today and held: bundle size, LCP, CLS, frame time for 3D pages.
- **The design tokens and banned patterns** (a `DESIGN.md`: fonts, colour roles, spacing scale, 2-3 reference sites, the AI-look patterns you refuse).

Fresh sessions have no chat history. Decisions that matter live in the repo, not in the conversation.

---

## 🗣️ Working with the person

- **Act, don't ask, when the answer is conventional.** Ask only when the choice is genuinely theirs and changes what you build.
- **Never fake progress.** If a test failed, say so with the output. If you skipped a step, say which. If you could not verify something, say that instead of "should work".
- **Never claim a check you did not run.** "It's live" means you loaded the live URL. "Tests pass" means you ran them and read the result.
- **Draft, don't send.** Anything that messages real customers, posts publicly, spends money or credits, or deletes data waits for an explicit yes.
- **Match an approved mockup visually.** When the person approved a design, the build matches it: same layout, spacing, hierarchy and colour. "Inspired by" is a miss.

---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [00 — Anti-Vibe-Code Oath](00-anti-vibe-code-oath.md)
- [11 — Verification & Testing Rules](11-verification-testing-rules.md)
- [16 — Done Checklist](16-done-checklist.md)
