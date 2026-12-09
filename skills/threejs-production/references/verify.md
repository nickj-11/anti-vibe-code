# Verifying a 3D scene

Numbers, not adjectives. Every claim in the hand-off ("60fps", "readable", "works on phones")
needs one of the measurements below behind it.

## 0. Give the page a test hook

Expose a tiny debug surface only when a query flag is present (strip nothing else for it):

```js
if (new URLSearchParams(location.search).has('debug3d')) {
  window.__scene = {
    ready: firstFramePromise,            // resolves after compileAsync + first render
    setProgress: (p) => { setP(p); renderNow(); },   // deterministic pose for screenshots
    info: () => ({ ...renderer.info.render, ...renderer.info.memory, dpr: renderer.getPixelRatio() }),
    backend: () => renderer.isWebGPURenderer ? (renderer.backend.isWebGPUBackend ? 'webgpu' : 'webgl2-fallback') : 'webgl2',
  };
}
```

Because the scene is a pure function of `p` (SKILL.md section 5), `setProgress(p)` gives repeatable frames.

## 1. Frame time on a real GPU (headed Chrome)

Headless Chromium uses SwiftShader (CPU) for WebGL/WebGPU, so its fps is meaningless. On the Mac use
headed Google Chrome (`channel: 'chrome'`) which renders on the Metal GPU. Run from a project that has
`playwright` as a devDependency (or the scratchpad with it installed); don't install globally.

```js
// frametime.mjs  usage: node frametime.mjs http://localhost:4321/?debug3d 1440 900
import { chromium } from 'playwright';
const [url, w = 1440, h = 900] = process.argv.slice(2);
const browser = await chromium.launch({ channel: 'chrome', headless: false });
const page = await browser.newPage({ viewport: { width: +w, height: +h } });
const errors = [];
page.on('console', (m) => { if (m.type() === 'error' || m.type() === 'warning') errors.push(m.text()); });
page.on('pageerror', (e) => errors.push(String(e)));
await page.goto(url, { waitUntil: 'networkidle' });
await page.evaluate(() => window.__scene?.ready);

// collect rAF deltas + long animation frames while scrolling through the scene
await page.evaluate(() => {
  window.__ft = []; window.__loaf = [];
  let last = performance.now();
  const tick = (t) => { window.__ft.push(t - last); last = t; window.__ftRaf = requestAnimationFrame(tick); };
  window.__ftRaf = requestAnimationFrame(tick);
  try { new PerformanceObserver((l) => l.getEntries().forEach((e) => window.__loaf.push(e.duration)))
    .observe({ type: 'long-animation-frame', buffered: false }); } catch {}
});
for (let i = 0; i < 120; i++) { await page.mouse.wheel(0, 40); await page.waitForTimeout(16); } // ~2 s down
for (let i = 0; i < 120; i++) { await page.mouse.wheel(0, -40); await page.waitForTimeout(16); } // and back
const r = await page.evaluate(() => {
  cancelAnimationFrame(window.__ftRaf);
  const ft = window.__ft.slice(5).sort((a, b) => a - b);
  const q = (x) => ft[Math.min(ft.length - 1, Math.floor(x * ft.length))];
  return { frames: ft.length, p50: q(0.5), p95: q(0.95), max: ft.at(-1),
    over33: ft.filter((d) => d > 33.4).length, loaf: window.__loaf.length,
    info: window.__scene?.info(), backend: window.__scene?.backend?.() };
});
console.log(JSON.stringify({ viewport: `${w}x${h}`, ...r, errors }, null, 2));
await browser.close();
```

Pass: p95 within the budget for that class of device, `errors` empty, `info.calls` within budget.
Report p50/p95/max and the display refresh (rAF deltas on a 120 Hz screen are ~8.3 ms).
Also record one run with CPU throttling (DevTools Performance panel, 4x) as a phone proxy, and
trust a real phone over any proxy when one is available. For "why is it slow": a DevTools
Performance trace, Spector.js capture (WebGL) or `renderer.info` per pass.

## 2. Screenshot strip and scroll-back determinism

Headless is fine here (correctness, not speed), but fix DPR and wait for `ready`:

```js
for (const [w, h] of [[1440, 900], [768, 1024], [390, 844]]) {
  const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  await page.goto(url); await page.evaluate(() => window.__scene?.ready);
  for (const p of [0, 0.25, 0.5, 0.75, 1]) {
    await page.evaluate((p) => window.__scene.setProgress(p), p);
    await page.screenshot({ path: `shot-${w}-${p}.png` });
  }
  // determinism: go to 1 then back to 0.5; pixels must match the first 0.5 shot (small tolerance)
}
```

Look at every image (Read the PNGs). Compare the 0.5 shots with an image diff (pixelmatch or
ImageMagick `compare -metric AE`) and state the tolerance. A text-only review misses warped
proportions and bad framing; a render-and-look loop catches them.

## 3. Contrast of text over the canvas

The CSS background is not what the reader sees. For each width and each p:

1. Screenshot A with the overlay text visible, screenshot B with the text set to `visibility:hidden`
   (same p, same frame).
2. Glyph mask = pixels where |A - B| summed over RGB > 40. Background sample = a 2 px ring around the
   glyphs in B.
3. Background luminance = 99.5th percentile of the ring's relative luminance (worst realistic case);
   text luminance from the computed `color`. WCAG ratio = (L1 + 0.05) / (L2 + 0.05).
4. Pass: >= 4.5:1 body text, >= 3:1 large text, at the worst p. Fix with a scrim/gradient behind the
   text, a darker scene region at that p, or a text shadow; then re-measure.

```python
import numpy as np
from PIL import Image
def lin(c): c = c / 255.0; return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
def lum(rgb): r = lin(np.asarray(rgb, float)); return 0.2126*r[...,0] + 0.7152*r[...,1] + 0.0722*r[...,2]
def ratio(a_png, b_png, box, text_rgb):
    x0, y0, x1, y1 = box
    A = np.asarray(Image.open(a_png).convert('RGB')).astype(int)[y0:y1, x0:x1]
    B = np.asarray(Image.open(b_png).convert('RGB')).astype(int)[y0:y1, x0:x1]
    glyph = np.abs(A - B).sum(2) > 40
    ring = np.zeros_like(glyph)
    for dy in range(-2, 3):
        for dx in range(-2, 3): ring |= np.roll(np.roll(glyph, dy, 0), dx, 1)
    ring &= ~glyph
    lb = float(np.percentile(lum(B[ring]), 99.5)); lt = float(lum(np.array(text_rgb)))
    return (max(lt, lb) + 0.05) / (min(lt, lb) + 0.05)
```

Get `box` from `el.getBoundingClientRect()` and `text_rgb` from `getComputedStyle(el).color`.

## 4. Fallbacks and failure paths

- `page.emulateMedia({ reducedMotion: 'reduce' })`: no scroll-scrub, stills or end state shown.
- Phone viewport + `deviceScaleFactor: 3` + touch: the fallback (frame sequence / poster) loads, the 3D chunk does not
  (check the network log).
- WebGL unavailable: launch with `--disable-webgl` (or stub `getContext` to return null): poster shows, no console error.
- Context loss: `renderer.getContext().getExtension('WEBGL_lose_context').loseContext()`: page survives.
- SPA: navigate away and back three times; `renderer.info.memory` returns to the baseline.

## 5. Page-level

Lighthouse mobile on the deployed URL (median of 3): LCP, CLS, TBT; the 3D chunk must not be in the
critical request chain. axe on the page (canvas `aria-hidden` or labelled; real buttons for 3D actions).
