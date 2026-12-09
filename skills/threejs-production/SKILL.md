---
name: threejs-production
description: Ship a real-time three.js (or R3F) scene on a production marketing site or app at a measured frame rate, with correct color, compressed assets, deterministic scroll animation, a phone fallback, readable text over the canvas and a CSP-safe self-hosted build. Use when adding or reviewing a hero/3D scene, scroll-driven 3D, product viewer, shader background, or when a 3D page is slow, janky, washed out, heavy or failing Lighthouse. Covers the budget table, material cost, adaptive DPR, offscreen pause, dispose, KTX2/meshopt asset pipeline, and the verification loop (frame-time on a real GPU, console/validation errors, screenshot strip, contrast over canvas). Not a three.js API reference.
---

# three.js in production

A 3D scene is done when it is **measured**, not when it looks right once. Plausible code that
"renders" is the vibe-coding failure mode: 9 fps on a phone, washed-out color, a 14 MB GLB,
white text on a bright frame, a CDN import the CSP blocks. This skill is the gate against that.

Related skills: `three-best-practices` (broad catalog), `r3f-best-practices` (React), `threejs-tsl`
+ `webgpu-threejs-tsl` (WebGPU/TSL), `gsap-scrolltrigger` (timelines), `source-driven-development`
(verify APIs), `design-review` (visual QA). Check APIs against the installed `node_modules/three`
and `https://threejs.org/docs/llms.txt`, not memory.

## 0. Decide if it should be real-time at all

| Need | Use |
|---|---|
| Fixed camera move on scroll, no interaction | Pre-rendered frame sequence (AVIF/WebP on a canvas) or a scrubbed video. Cheapest, identical everywhere. |
| Interaction, live lighting, product configurator | Real-time three.js / R3F |
| 2D interactive illustration, state machines | Rive (small runtime) |
| Designer-built scene | Spline is fine for prototypes; for production export glTF and render with three (runtime is heavy, hard to budget) |

Real-time on desktop + frame sequence on phones / reduced motion / Save-Data is a strong default
(what a shipped marketing-site scene used).

## 1. Budgets (write them down before building)

| Budget | Desktop | Phone |
|---|---|---|
| Frame time (p95, real GPU) | <= 16.7 ms (60 Hz) | <= 33 ms or fall back |
| Draw calls (`renderer.info.render.calls`) | < 100 | < 50 |
| Triangles on screen | < 500k | < 100k |
| GPU texture memory | < 256 MB | < 64 MB |
| 3D JS (gzip, lazy) | < 200 KB | same, loaded only if used |
| Assets before first 3D frame | < 2 MB | < 1 MB |
| LCP / CLS (page) | LCP <= 2.5 s, CLS <= 0.1: the canvas must not be the LCP element or shift layout |

Lazy-load the whole 3D bundle (dynamic `import()` on IntersectionObserver / idle), reserve its box
with CSS `aspect-ratio`, show a poster image until the first rendered frame.

## 2. Renderer and color (get this right once)

- `outputColorSpace = SRGBColorSpace` (default), `ColorManagement.enabled = true` (default).
- Color textures (`map`, `emissiveMap`, ...) need `texture.colorSpace = SRGBColorSpace`; data textures
  (normal, roughness, metalness, AO) stay `NoColorSpace`. GLTFLoader does this for you.
- Tone mapping: `ACESFilmicToneMapping` (punchy), `AgXToneMapping` (truer highlights) or `NeutralToneMapping`
  (product color accuracy). Pick one, set `toneMappingExposure`, never stack it twice.
- With post-processing, render linear HDR into the composer and convert once at the end (`OutputPass`);
  otherwise you get double tone mapping / gamma (the washed-out look).
- Lighting: image-based first. `PMREMGenerator` + `RoomEnvironment` (no download) or a small HDR,
  assigned to `scene.environment`; add 1 to 3 direct lights only where shadows or specular need them.
- `setPixelRatio(Math.min(devicePixelRatio, cap))`, cap 2 desktop, 1.5 phone; then adapt (section 4).
- `powerPreference: 'high-performance'`; `antialias: true` only when there is no post chain (use MSAA
  on the composer target or FXAA/SMAA instead).

## 3. Material and effect cost (most to least expensive)

| Feature | Cost | Rule |
|---|---|---|
| Transmission (glass) | Re-renders the opaque scene to a texture every frame | Single-sided, low `transmissionResolutionScale` (0.5), few objects. Often fake it: MeshPhysical with low opacity + env reflections + fresnel rim. |
| Bloom / DOF / SSAO / SSR | Full-screen passes at full res | Half-res, one combined pass, selective bloom, off on phones. On one shipped marketing scene bloom measured ~4x the rest of the frame; a fresnel rim + soft highlight halo replaced it. |
| Real-time shadows | Extra scene render per light (6 for PointLight) | One directional light, tight shadow camera, `shadowMap.autoUpdate = false` for static scenes, or baked / contact-shadow plane. |
| Clearcoat, sheen, iridescence, anisotropy | Extra shading lobes per pixel | Only on the hero object. |
| Transparency, many overlapping sprites | Overdraw, sorting | Alpha test / alpha hash, fewer layers. |
| MeshStandard | Baseline PBR | Default. MeshBasic / Lambert for background props. |

Many copies of one mesh: `InstancedMesh`; many different static meshes sharing a material: `BatchedMesh`
or merge (`BufferGeometryUtils.mergeGeometries`). Share materials and geometries.

## 4. Runtime discipline

- **Compile before showing:** `await renderer.compileAsync(scene, camera)` and render one frame with
  everything visible, so no shader or shadow pass compiles mid-scroll (that is the first-scroll hitch).
- **Adaptive quality:** sample frame time over ~1 s; above budget, step DPR down (2 -> 1.5 -> 1.25 -> 1),
  then drop effects; recover slowly with hysteresis. R3F: drei `<PerformanceMonitor>` + `<AdaptiveDpr>`.
- **Render only when needed:** stop the loop when the canvas is offscreen (IntersectionObserver),
  the tab is hidden (`visibilitychange`), or nothing changed (render-on-demand; R3F `frameloop="demand"` + `invalidate()`).
- **No allocation in the loop:** reuse vectors/matrices; never `new` in `animate()` or `useFrame`; never setState in `useFrame`.
- **Dispose everything you create:** geometry, material, every texture slot, render targets, PMREM
  output, composer, controls, `renderer.dispose()`, then drop the canvas. Verify `renderer.info.memory`
  returns to baseline after unmount / route change.
- **Context loss:** listen for `webglcontextlost`; show the poster, don't crash the page.

## 5. Scroll-driven scenes: deterministic, not accumulated

- Scene state is a pure function of progress `p` in [0,1]: `pose = f(p)`. Never integrate `+= delta`
  from scroll events, or scrolling back won't replay exactly and fast flicks desync.
- Drive `p` from one source (GSAP ScrollTrigger `scrub`, or your own scroll math); smooth with a
  critically damped lerp on the *rendered* value, not by skipping frames. GSAP and all its plugins are
  free for commercial use since April 2025.
- Keyframes as data (array of `{p, camera, target, values}`) with easing between them; one function maps
  p to everything. This makes scroll-back, screenshots-at-p and tests trivial.
- Reduced motion: no scroll-scrub or camera fly; show the key frames as stills or the end state.
- Pin with CSS `position: sticky` where possible; ScrollTrigger `pin` only when needed.
- Detail and recipes: [references/scroll-and-fallbacks.md](references/scroll-and-fallbacks.md).

## 6. Assets

Default pipeline: `gltf-transform optimize in.glb out.glb --compress meshopt --texture-compress ktx2 --texture-size 2048`
(KTX2 needs KhronosGroup KTX-Software >= 4.4 on PATH; without it use `--texture-compress webp`).
Then `gltf-transform inspect out.glb` and check against the budgets. Loader side: `MeshoptDecoder` +
`KTX2Loader` (transcoder self-hosted, `detectSupport(renderer)`). Full commands, flags and the
Draco-vs-meshopt choice: [references/assets.md](references/assets.md).

## 7. Readability, accessibility, CSP

- **Text over canvas: measure contrast against the rendered frames**, not the CSS background. Text over
  a moving scene needs a scrim, a text shadow or a darker region at every p. Method in references/verify.md.
- Canvas is decorative unless it is the UI: `aria-hidden="true"` (or `role="img"` + `aria-label` describing
  it). Anything clickable in 3D needs a real DOM button equivalent. Respect `prefers-reduced-motion`.
- **CSP:** the user's sites block third-party scripts. Self-host three (npm + bundler, or a cut-down module
  build in `vendor/three/`), the Draco/Basis/meshopt decoders and any HDR. No jsdelivr import maps in prod.
  Workers need `worker-src` (`blob:` for some decoders); WASM decoders need `'wasm-unsafe-eval'` in `script-src`.

## 8. Verification gate (do not call it done without these)

1. Console clean (no errors, no WebGL/WebGPU warnings) at desktop and phone widths.
2. Frame time measured in **headed Chrome on the Mac's GPU** at the heaviest p and while scrolling:
   p50/p95/max + long animation frames. Headless Chromium renders in software (SwiftShader): use it for
   correctness and screenshots only, never for fps.
3. `renderer.info` at the heaviest p: calls, triangles, textures, geometries within budget.
4. Screenshot strip at p = 0, .25, .5, .75, 1 at 1440 / 768 / 390; plus scroll-back check (same p, same pixels).
5. Contrast over canvas measured at each p and width.
6. Fallback path exercised: reduced motion, Save-Data / phone, WebGL unavailable, context lost.
7. Lighthouse (mobile) on the live URL: LCP/CLS/TBT within budget, 3D chunk not on the critical path.
8. Memory returns to baseline after unmount / navigating away (SPA).

Scripts for 2, 4 and 5: [references/verify.md](references/verify.md). Report numbers, not adjectives.

## Anti-patterns (seen in AI-generated 3D)

- Unbounded `devicePixelRatio`; transmission + bloom + shadows all on a phone.
- `+= delta` scroll animation; animation speed tied to frame rate.
- New materials/geometries per frame or per React render; never disposing.
- Tone mapping in renderer *and* post chain; textures loaded without `colorSpace`.
- Loading 4K PNG textures and an uncompressed GLB; Draco decoder from a CDN under a CSP.
- Claiming "60fps" from headless Chrome, or from a single desktop run.
- Effects stacked to look "premium" (see design-skill-stack: edit, don't stack).
