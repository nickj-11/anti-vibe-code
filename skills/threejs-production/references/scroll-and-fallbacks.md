# Scroll-driven scenes and fallbacks

## The pattern: progress in, pose out

```js
// keyframes are data; everything on screen is f(p)
const KEYS = [
  { p: 0.00, cam: [0, 2, 12], look: [0, 1, 0], light: 0.4 },
  { p: 0.35, cam: [3, 3, 8],  look: [0, 2, 0], light: 0.8 },
  { p: 1.00, cam: [0, 6, 4],  look: [0, 3, 0], light: 1.0 },
];
const smooth = (t) => t * t * (3 - 2 * t);
function poseAt(p) {
  const i = Math.max(0, KEYS.findIndex((k) => k.p >= p) - 1);
  const a = KEYS[i], b = KEYS[Math.min(i + 1, KEYS.length - 1)];
  const t = b.p === a.p ? 0 : smooth((p - a.p) / (b.p - a.p));
  const mix = (x, y) => x.map((v, j) => v + (y[j] - v) * t);
  return { cam: mix(a.cam, b.cam), look: mix(a.look, b.look), light: a.light + (b.light - a.light) * t };
}

let target = 0, shown = 0;                    // target from scroll, shown is what we render
function frame(now, dt) {
  // critically damped approach, frame-rate independent; snaps when close
  shown += (target - shown) * (1 - Math.exp(-dt * 10));
  if (Math.abs(target - shown) < 1e-4) shown = target;
  apply(poseAt(shown));                       // set camera, uniforms, visibility from p only
  renderer.render(scene, camera);
  return shown !== target;                    // false -> stop the loop until the next scroll
}
```

Rules:
- Time-based effects inside the scene (ripples, steam) use "story time" derived from p
  (`T = p * storySeconds`), not the wall clock, so a paused scroll is a still frame and scroll-back
  reverses them. Idle ambient motion, if any, is separate and off under reduced motion.
- One source of `target`: ScrollTrigger (`scrub: true`, `onUpdate: (s) => target = s.progress`)
  or your own `(scrollY - sectionTop) / (sectionHeight - innerHeight)` clamped to [0,1].
  Don't let Lenis/ScrollTrigger *and* your own lerp both smooth it (double easing feels laggy);
  pick one smoother.
- Visibility and expensive features switch on p ranges (`stream.visible = p > 0.1 && p < 0.52`),
  so off-range objects cost nothing.
- Pre-compile everything that will ever be visible (`compileAsync` with all of it visible once).
- Section height sets scroll speed: ~300-500 vh for a full story; the canvas sits in a sticky
  container (`position: sticky; top: 0; height: 100vh`), reserved so nothing shifts.

## R3F version

drei `<ScrollControls pages={4}>` + `useScroll().offset` gives p; or read p from a zustand store
updated by ScrollTrigger, inside `useFrame` via `getState()` (no React re-render per frame).

## Fallback ladder (decide before building)

| Condition | Show |
|---|---|
| `prefers-reduced-motion: reduce` | Static key frames or the end state; no scrub, no camera flight |
| Phone / coarse pointer / low `deviceMemory` / `navigator.connection.saveData` | Pre-rendered frame sequence or video scrubbed by p (same keyframes, rendered offline) |
| No WebGL2 (or WebGPU when required) / context lost | Poster image |
| Desktop, budget met | Live scene with adaptive DPR |

Frame sequences: render N frames (24 to 60) offline from the same `poseAt(p)` with a headless
render script, encode AVIF/WebP (measure KB/frame; today's coffee scene used ~24 frames), draw
the nearest frame to a 2D canvas on scroll, preload progressively. The live scene and the
sequence then match exactly, so switching tiers never changes the story.

## GSAP specifics

GSAP (including ScrollTrigger, SplitText, ScrollSmoother) is free for commercial use since
April 2025, but not open source: self-host from npm. Kill triggers on teardown
(`ScrollTrigger.getAll().forEach(t => t.kill())` scoped to the section, or `gsap.context().revert()`),
and call `ScrollTrigger.refresh()` after the canvas size or fonts change layout. Use the
`gsap-scrolltrigger` / `gsap-scrolltrigger-storytelling` skills for timeline craft.

## Theatre.js, Spline, Rive (when someone asks)

- Theatre.js: lovely keyframe editor for camera paths, but `@theatre/core` has not had a release
  since 2024-05. Fine to author with; export the keyframes to data and keep the runtime
  dependency optional.
- Spline: fast for prototyping a look; the runtime is heavy and hard to budget. Export glTF and
  rebuild in three for production.
- Rive: best for 2D interactive vectors with state machines (small runtime, actively released);
  pair it with, rather than replace, a 3D scene.
