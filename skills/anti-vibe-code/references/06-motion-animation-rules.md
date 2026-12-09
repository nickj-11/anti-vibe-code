# 06 — Motion & Animation Rules

> [!NOTE]
> **🟡 One well-staged moment beats twenty sprinkled effects.**
> Fast, purposeful, one signature easing per product, and every movement has a reduced-motion version. Motion that does not explain a change is decoration, and decoration is the AI look.

---

## ⏱️ Timing

| What | Duration |
|---|---|
| Feedback (toggle, checkbox, press) | about **100 ms** |
| Larger changes (modal, panel, popover) | **200-300 ms** |
| Page / route transitions | up to about **500 ms** |
| Press feedback | `scale(0.97)` at **150-160 ms** |
| Stagger between items | **40-80 ms**, whole sequence under about **500 ms**; the hero moves first |

Entrances run a little longer than exits.

---

## 〰️ Easing

- **Ease-out** for things entering, **ease-in** for things leaving, **ease-in-out** for things moving on screen, **linear** only for spinners and progress.
- **One signature curve per product**, for example `cubic-bezier(0.23, 1, 0.32, 1)`. A different easing on every element reads as unfinished.
- Store durations and the easing as tokens next to colours and spacing. Nobody types `0.3s ease` by hand.

---

## 🚦 When not to animate

- Actions people repeat a hundred times a day, or trigger from the keyboard. Instant beats delightful on the tenth use.
- Anything that delays reading the content or using the control.
- **Don't stack.** Beam + grain + tilt + shimmer + glow on one page reads as a template. Remove effects before adding them.

---

## ♿ Reduced motion is mandatory

- Honour `prefers-reduced-motion` everywhere. Swap movement for an opacity fade or an instant change; never delete the state change itself.
- React (Motion): `useReducedMotion()` or `<MotionConfig reducedMotion="user">`. GSAP: `gsap.matchMedia()`. CSS: a `@media (prefers-reduced-motion: reduce)` block.
- Nothing flashes more than three times a second.

---

## 🧰 Which tool

| Need | Tool |
|---|---|
| Hover, enter/exit, small UI states | CSS transitions or Motion (`motion/react` / framer-motion) |
| Scroll stories and timelines | GSAP + ScrollTrigger (free for commercial use since 2025, self-host it) |
| Looping illustration: loaders, success checks, empty states | Lottie, ship `.lottie`, no masks/mattes/drop shadows |
| Interactive, state-driven illustration | Rive (worth it at roughly 3+ assets per page) |
| Data-driven marketing video | Remotion |

React specifics: match the import the repo already uses (`framer-motion` and `motion/react` are the same library). Never animate a bare `motion.dialog` without `open`; use a real `<dialog>` with `showModal()` or `role="dialog" aria-modal="true"`. Never set a positive `tabIndex`.

---

## 👆 Interactive demos on marketing pages

Visitors read a live demo as a screenshot unless told otherwise.

- **Say it in words next to the demo:** one small label, same everywhere: "Try it" plus the verb ("Drag the slider", "Tap a plan"). Touch vs mouse wording via the `(pointer: coarse)` media query, not user-agent sniffing.
- **Retire the label on the first real use** (trusted click, input, keydown, keyboard focus), not on `touchstart`: a phone visitor scrolling past must keep it.
- **Show it once:** when the control reaches mid-screen, a slider glides about 30% and back, or a tap target gets a ghost pointer and two ring pulses. Never loops, never with reduced motion, stops on any touch, and restores the exact value afterwards. Mute `aria-live` while it plays.
- **Point, don't click.** A ghost that changes state behind the visitor's back is dishonest; a hover plus ring pulse is not.
- **Make controls look grabbable at rest:** visible thumb with halo, filled track, `cursor: grab`, 44 px touch height, `touch-action: pan-y` so the page still scrolls.

---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [02 — Visual Design Without the AI Look](02-visual-design-without-the-ai-look.md)
- [07 — Accessibility Floor](07-accessibility-floor.md)
- [13 — 3D & Heavy Web Rules](13-3d-heavy-web-rules.md)
