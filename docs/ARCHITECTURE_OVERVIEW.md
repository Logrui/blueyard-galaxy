# Blueyard Galaxy – Architecture Overview

This document explains how the project is structured and how the major parts work together. Use it alongside the code to build an intuition for the rendering pipeline, shader system, and assets.

---

## High-Level Mental Model

- **Three pillars**
  - **Scene & Rendering (CPU)**: Three.js creates a scene, camera, and renderer in `js/app.js` and orchestrates each frame.
  - **Shaders (GPU)**: Custom GLSL shaders in `js/shader/` decide how each particle looks and moves.
  - **Data Textures**: Textures (not just images) feed per-particle data (positions, colors, scales) to the GPU efficiently.

- **Goal**: Render 32,768 particles with unique behavior without looping per particle on the CPU each frame. Instead, the GPU does this in parallel using data textures and shader logic.

---

## How the App Boots

- **Entry HTML**: `index.html`
  - Creates a full-viewport `#container` and loads the module `js/app.js`.

- **Main Class**: `Sketch` in `js/app.js`
  - Initializes `THREE.WebGLRenderer`, `THREE.PerspectiveCamera`, and `OrbitControls`.
  - Creates a `THREE.Points` mesh: a single draw call that renders all particles.
  - Wires a `THREE.RawShaderMaterial` to custom shaders (`vertexParticles.glsl`, `fragment.glsl`).
  - Sets up input handling, raycasting, GUI controls, resize listeners, and the render loop.

---

## Particle System Design

- **Geometry**: Built in `js/app.js` (around lines 294–338)
  - `position` attribute: `Float32Array` of random positions for 32,768 particles.
  - `uv` attribute: 2D coordinates laid out across a 256×128 grid. These coordinates index into tiled data textures so each particle can fetch a unique row of data.
  - Result: `const points = new THREE.Points(geo, material)` renders all points in one efficient draw call.

- **Material**: `THREE.RawShaderMaterial` (lines ~174–268 in `js/app.js`)
  - Key uniforms (parameters sent to the GPU):
    - `posTex`: EXR texture carrying particle position frames.
    - `color`, `scaleTex`: PNG textures for per-particle color/scale lookup.
    - Runtime controls: `time`, `fade`, `glow`, `superScale`, `focalDistance`, etc.
  - Render state: `transparent: true`, `blending: THREE.AdditiveBlending`, `depthWrite: false` for luminous nebula-like look.

---

## Shaders: GPU Logic

- **Vertex Shader**: `js/shader/vertexParticles.glsl`
  - Inputs: per-vertex `position`, `uv`; uniforms like `posTex`, `color`, `scaleTex`, `time`, `fade`, etc.
  - Uses `uv` to sample the data textures (the crucial scaling trick):
    - Sample `posTex` to compute current world position (often animated vs `time`).
    - Sample `color` and `scaleTex` to assign visual properties per particle.
  - Computes projected size, fog/depth values, and passes data to fragment shader via varyings.

- **Fragment Shader**: `js/shader/fragment.glsl`
  - Renders each point as a soft disc using `gl_PointCoord`.
  - Mixes glow, depth/fog fading, color grading (levels), and opacity into final color.
  - Uses additive blending to accumulate light for a nebula-like effect.

---

## Data Textures & Assets

- **Position EXR**: `ani-tiles.exr`
  - Loaded with `EXRLoader` in `js/app.js` (lines ~270–279).
  - High dynamic range (HDR) and high precision—ideal for 3D positions.
  - Combined with the UV atlas (256×128) so each particle has a unique sample location.

- **Color Tiles**: `color-tiles.png`
- **Scale Tiles**: `scale-texture.png`
  - Loaded via `THREE.TextureLoader` and sampled in the vertex shader for stylized color/size.

- **Scene Data**: `scene.json`
  - Imported in `js/app.js`. Large path data ("biology") not currently used by the main loop, but available for custom trajectories or future extensions.

---

## Interaction & Controls

- **Pointer Input**: `simple-input-events` wraps mouse/touch events on the renderer element.
- **Raycasting**: A hidden plane receives ray hits; intersection point is stored in uniform `interaction` (xyz + activation w).
- **Visual Feedback**: `this.ball` is a small sphere that moves to the interaction point (for debugging/visualization).
- **Camera**: `OrbitControls` enables orbit, zoom, and pan.
- **GUI**: `lil-gui` exposes live controls in `settings()` (progress, `fdAlpha`, `superScale`, `glow`).

---

## Render Loop & Glow Layering

- Defined in `render()` (lines ~366–401 in `js/app.js`):
  - Increments `time` and updates shader uniforms.
  - Two-step render for a lightweight glow pass:
    1. Set `glow = 1`, render scene (bright pass).
    2. `clearDepth()`, set `glow = 0`, render again (normal pass).
  - Updates 8 orbiting planet meshes for additional motion/interest.

---

## Build & Runtime Pipeline

- **Bundler**: Parcel (`.parcelrc`, `package.json`) handles ES modules, GLSL imports, EXR/PNG assets.
- **Development**: `npx parcel index.html` gives hot reload at `http://localhost:1234`.
- **Production**: `npx parcel build index.html` outputs optimized assets to `dist/` (fingerprinted files).

---

## Technology Roles and How They Work Together

- **Three.js (Renderer & Scene Graph)**
  - Provides high-level objects and rendering utilities so you don’t deal with raw WebGL boilerplate.
  - In `js/app.js`:
    - Scene/camera/renderer: `new THREE.Scene()`, `new THREE.PerspectiveCamera(...)`, `new THREE.WebGLRenderer(...)`.
    - Interaction: `OrbitControls` from `three/examples/jsm/controls/OrbitControls.js`.
    - Assets: `THREE.TextureLoader()` for PNGs and `EXRLoader` for `.exr` (HDR) textures.
    - Geometry: `THREE.BufferGeometry()` with `position` and `uv` attributes; rendered as `THREE.Points(geo, material)`.
    - Materials: `THREE.RawShaderMaterial` connects your custom GLSL to the WebGL pipeline while exposing uniforms.

- **WebGL/GLSL (GPU Shaders)**
  - WebGL is the browser API to the GPU; GLSL is the shader language that runs per vertex/fragment in parallel.
  - In `js/shader/`:
    - Vertex shader (`vertexParticles.glsl`): samples `posTex`, `color`, `scaleTex` using the `uv` attribute to compute per-particle position, size, color, fog, etc.; passes results via varyings.
    - Fragment shader (`fragment.glsl`): draws a soft circular sprite per particle (`gl_PointCoord`), applies glow, fog, and color levels, outputs final color with additive blending.
  - Data flow:
    - CPU → GPU once: attributes (`position`, `uv`).
    - CPU → GPU per frame: uniforms (`time`, `glow`, `fade`, `posTex`, `color`, `scaleTex`, `interaction`, etc.).
    - Vertex → Fragment: varyings (`vColor`, `fogDepth`, `vScale`, etc.).

- **Parcel (Bundler & Asset Pipeline)**
  - Handles ES modules and lets you `import` shaders and binary/text assets directly.
  - `.parcelrc` extends the default config and treats `*.{gltf,glb,png,jpg,obj,exr}` as raw inputs via `@parcel/transformer-raw` so imports like `import anitiles from '../ani-tiles.exr'` work.
  - `package.json` includes `@parcel/config-default` and `@parcel/transformer-glsl` so `import fragment from './shader/fragment.glsl'` is supported.
  - Dev server with hot reload (`npx parcel index.html`), production bundling to `dist/` with hashed asset names.

### End-to-End Flow

1. `index.html` loads `js/app.js` and provides the `#container` element.
2. `js/app.js` constructs the renderer, camera, controls, geometry, and `RawShaderMaterial` with uniforms.
3. Assets are imported as modules (GLSL, PNG, EXR) via Parcel; textures are loaded and assigned to uniforms.
4. On each frame, `render()` updates uniforms (`time`, `glow`, etc.), performs a bright pass (`glow=1`) and a normal pass (`glow=0`).
5. The GPU runs vertex and fragment shaders across all 32,768 particles in parallel, producing the final image.

```mermaid
flowchart LR
  A[index.html] --> B[js/app.js]
  B --> C[Three.js Scene/Camera/Renderer]
  B --> D[BufferGeometry (position, uv)]
  B --> E[RawShaderMaterial (uniforms)]
  B --> F[Parcel Imports (GLSL/PNG/EXR)]
  F --> E
  F --> G[Textures: posTex/color/scale]
  G --> E
  E --> H[Vertex Shader]
  D --> H
  H --> I[Fragment Shader]
  I --> J[Framebuffer]
```

---

## Why This Architecture Scales

- **One Draw Call**: `THREE.Points` renders all particles together.
- **GPU Parallelism**: Per-particle work is done in shaders, not in CPU loops.
- **Data Textures**: Let thousands of particles have unique state without uploading CPU-side buffers every frame.
- **Additive Blending**: Creates rich nebula lighting without expensive post-processing.

---

## Key Files (Cheat Sheet)

- `index.html` – Minimal bootstrapping page.
- `js/app.js` – Orchestration: renderer, camera, geometry, material, uniforms, input, render loop.
- `js/shader/vertexParticles.glsl` – Computes per-particle position/size/color.
- `js/shader/fragment.glsl` – Renders particle sprite with glow/fog/levels.
- `ani-tiles.exr` – HDR position data texture.
- `color-tiles.png`, `scale-texture.png` – Style lookup textures.
- `scene.json` – Large path/trajectory data (optional/extendable).

---

## Next Steps & Learning Path

- Start by tweaking GUI values (`progress`, `superScale`) to see live effects.
- Inspect `vertexParticles.glsl` top-to-bottom; add comments and log uniforms in `app.js`.
- Replace `color-tiles.png` with your own palette to re-skin the galaxy.
- Reduce particle count (change `Im = 32768`) to experiment with performance on different devices.
- Extend interaction: use `interaction` uniform inside the vertex shader to push/pull nearby particles.
