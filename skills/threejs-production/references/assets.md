# Asset pipeline (glTF Transform, KTX2, meshopt)

Source of truth: `https://gltf-transform.dev/cli` and `gltf-transform <command> -h`. Flags below
checked against @gltf-transform/cli 4.5.x source (2026-10). Pin the version in the project's
devDependencies (`npm i -D @gltf-transform/cli@4`), and run it via `npx gltf-transform` from that
project; avoid unpinned `npx -y ...@latest` / `bunx` one-liners.

## Default

```bash
npx gltf-transform inspect in.glb                  # what is heavy: geometry, textures, draw calls?
npx gltf-transform optimize in.glb out.glb \
  --compress meshopt \                             # default; draco | meshopt | quantize | false
  --texture-compress ktx2 \                        # ktx2 | webp | avif | auto (default) | false
  --texture-size 2048                              # max dimension; 1024 is plenty for most web props
npx gltf-transform inspect out.glb                 # confirm, and record before/after sizes
```

Other `optimize` switches worth knowing: `--simplify` / `--simplify-ratio` / `--simplify-error`
(meshoptimizer; welds first), `--instance` (auto GPU instancing of repeated meshes), `--flatten` +
`--join` (fewer draw calls for static scenes), `--palette` (merge flat-colored materials into a palette
texture), `--prune`, `--resample` (animations).

## Texture formats

| Format | Optimizes | Notes |
|---|---|---|
| KTX2 / Basis ETC1S | GPU memory + download | Smallest; fine for albedo, environment-ish, UI. `gltf-transform etc1s`. |
| KTX2 / Basis UASTC | GPU memory, quality | Normal maps, hero textures, anything with gradients. `gltf-transform uastc`. Larger files (zstd helps). |
| WebP / AVIF | Download only | Decompressed to full RGBA in VRAM (a 2048² texture is ~16 MB + mips regardless of file size). |

KTX2 encoding needs KhronosGroup KTX-Software >= 4.4 (`ktx` CLI on PATH). If it is missing, use
`--texture-compress webp` and say so rather than shipping PNGs. Keep KTX2 dimensions multiples of 4
(power of two is safest).

## Geometry compression

- **Meshopt** (default): fast decode, also compresses animation; decoder is a small JS/WASM module.
- **Draco**: smallest static geometry, slower decode, needs the Draco decoder files.
- **Quantize only**: no decoder, moderate gains.

## Loader setup (self-hosted, CSP-safe)

```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { KTX2Loader } from 'three/addons/loaders/KTX2Loader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';

const ktx2 = new KTX2Loader().setTranscoderPath('/vendor/basis/').detectSupport(renderer);
const gltf = new GLTFLoader().setKTX2Loader(ktx2).setMeshoptDecoder(MeshoptDecoder);
// Draco only if used: .setDRACOLoader(new DRACOLoader().setDecoderPath('/vendor/draco/'))
```

Copy `node_modules/three/examples/jsm/libs/basis/*` (and `draco/` if used) into the site's own
static folder. The Basis transcoder is WASM: CSP needs `'wasm-unsafe-eval'` in `script-src` and the
worker may need `worker-src 'self' blob:`. Dispose `ktx2` when the scene is torn down.

## Budget check after export

- File: hero model < 1-2 MB on the wire, everything before first frame < 2 MB desktop / 1 MB phone.
- `inspect`: draw calls (meshes x materials) under budget; no 4K textures unless the camera gets close.
- Load in the page and read `renderer.info.memory.textures` / `.geometries` at steady state.

## Authoring hygiene (Blender or code)

Remove hidden faces, merge static meshes that share a material, bake lighting/AO for static props,
use one atlas or palette texture for flat-colored props, apply transforms, name nodes (for code
access and debugging), keep units in meters, export glTF 2.0 (.glb).

## R3F

`npx gltfjsx model.glb --transform` (pmndrs) runs the same optimizations and emits a typed JSX
component; check its output size and flags the same way.
