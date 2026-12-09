# 13 — 3D & Heavy Web Rules

> [!NOTE]
> **🟡 A 3D scene without numbers is a vibe.**
> Write the budgets before the first line of three.js, measure frame time on a real GPU, and keep a cheap fallback for phones. Load the `threejs-production` skill before any WebGL work.

---

## 🎬 First ask: does it need to be live?

| Need | Use |
|---|---|
| Fixed camera move tied to scroll | Pre-rendered frames (AVIF/WebP) or a scrubbed video |
| Interaction, live light, a configurator | three.js or React Three Fiber |
| 2D interactive illustration with states | Rive |
| Looping loader, success check, empty state | Lottie (ship `.lottie`) |

Strong default for marketing pages: real-time on desktop, frame sequence on phones, reduced-motion and Save-Data get stills, a poster if WebGL fails. Render every tier from the same keyframes so the story never changes between them.

---

## ⚡ Budgets (desktop / phone)

- Frame time p95 under **16.7 ms / 33 ms**
- Draw calls under **100 / 50**; on-screen triangles under **500k / 100k**
- GPU textures under **256 MB / 64 MB**
- 3D JS under **200 KB gzip**, lazy-loaded; under **2 MB / 1 MB** of assets before the first frame
- The canvas is never the LCP element and never shifts layout
- Pixel ratio capped at **2 desktop / 1.5 phone**, stepping down automatically when over budget

---

## 💸 What costs the most

| Feature | Do this instead |
|---|---|
| Transmission (real glass) | Few objects, single-sided, or fake it with fresnel + environment reflections |
| Bloom, DOF, SSAO, SSR | Half resolution, one combined pass, off on phones. Bloom alone can cost 4x the rest of the frame; a fresnel rim plus a soft halo often replaces it |
| Real-time shadows | One directional light, tight shadow camera, static or baked/contact shadows |
| Clearcoat, sheen, iridescence | Hero object only |

**Runtime habits:** compile shaders before showing the scene (`compileAsync`); stop rendering offscreen or in a hidden tab; never allocate inside the frame loop; dispose every geometry, material, texture and render target and confirm `renderer.info.memory` returns to baseline; instance repeats.

---

## 📜 Scroll-driven scenes

- **Pose is a pure function of scroll progress p (0 to 1).** Never `+= delta` per frame. Scroll-back, screenshots and tests all fall out of that for free.
- **One smoother.** Either the scroll library or your own damped lerp, never both.
- **Reduced motion gets stills or the end state**, not a gentler scrub.
- Pin with CSS `position: sticky` and reserve the box so nothing shifts.

---

## 🎨 Colour that doesn't wash out

- Colour textures `SRGBColorSpace`; normal/roughness/metalness/AO stay linear.
- **One tone mapper, applied once.** With post-processing, render linear and convert at the end. Tone mapping twice is the classic washed-out look.
- Light with an environment first (PMREM + `RoomEnvironment` costs no download), then one to three direct lights.

---

## 📦 Assets

- `gltf-transform optimize in.glb out.glb --compress meshopt --texture-compress ktx2 --texture-size 2048`, then `inspect` against the budget. KTX2 stays compressed in GPU memory; WebP only shrinks the download.
- **Self-host decoders and three itself.** A strict CSP blocks CDNs; WASM decoders need `'wasm-unsafe-eval'`.
- Pin build tools in `devDependencies`; no unpinned `npx -y` one-liners.

---

## ✅ Verification (the part vibe coding skips)

1. Console clean at 1440 and 390 widths.
2. **Frame time from headed Chrome on a real GPU** (or a real phone). Headless Chrome renders WebGL in software, so its fps is fiction.
3. Screenshot strip at p = 0, 0.25, 0.5, 0.75, 1 across three widths; same p gives the same pixels on scroll-back. Actually look at the images.
4. **Contrast over the canvas:** measure text against the brightest realistic background behind it at every p. The CSS background colour tells you nothing over a moving scene.
5. Fallbacks exercised: reduced motion, phone tier, WebGL off, context lost, SPA unmount memory.
6. Lighthouse mobile on the live URL (median of three).
7. If you claim WebGPU, **assert which backend actually ran** (`WebGPURenderer` silently falls back to WebGL2).

---

## 🚫 Avoid

- "Build me an open-world game" demos as the quality bar; they fall apart on phones.
- Stacking post effects to look premium.
- New materials or geometries per frame or per React render; `setState` inside `useFrame`.
- 4K PNG textures, uncompressed GLBs, anything from a CDN under a CSP.
- "60 fps" from headless Chrome or one desktop run.


---

## 🔗 Related

- [Anti-Vibe-Code Rulebook MOC](README.md) (parent)
- [06 — Motion & Animation Rules](06-motion-animation-rules.md)
- [11 — Verification & Testing Rules](11-verification-testing-rules.md)
- [15 — Skill Stack (Load Before You Build)](15-skill-stack.md)
