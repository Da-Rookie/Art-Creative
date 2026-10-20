# ART CREATIVE — PERFORMANCE BUDGET
## DedDrop Underground Interactive 3D Experience

| Field | Value |
|---|---|
| Document | `PERFORMANCE_BUDGET.md` |
| Version | **1.1 — Updated zone/traversal performance scope** |
| Status | **Draft — targets and candidate ceilings pending representative browser benchmarks** |
| Date | 20 October 2026 |
| Product | Art Creative / DedDrop |
| Intended repository | `Da-Rookie/Art-Creative` |
| Runtime | React + Vite + TypeScript; Three.js + React Three Fiber; Rapier; WebGL2 baseline |
| Primary experience | Single-player third-person exploration; desktop-first |
| Inputs | `SCOPE.md` V2.1, `PRD.md` V1.1, `BLUEPRINT.md` V1.1, `WORLD_DESIGN.md` V1.1, `ART_DIRECTION.md`, `CHARACTER_SPEC.md`, `TECH_ARCHITECTURE.md`, `INTERACTION_SPEC.md`, `ASSET_GUIDE.md` |
| 3D production contract | Build 3D Game Rooms: Function → Form → Runtime approval gates |

> **Authority and meaning of numbers.** Earlier technical and art documents explicitly defer hard per-scene triangle, texture, GPU-memory, download, and draw-call limits until live profiling. This document introduces **candidate planning thresholds** and **measurement-driven acceptance procedures**, not fabricated benchmark results or newly approved hard caps. The already-discussed Low ≈30 FPS / Medium 30–60 FPS / High ≈60 FPS objectives remain **targets dependent on reference hardware**. No implementation, paid generation, or GitHub changes are authorized by this document.

---

## 01. Purpose and performance philosophy

**Goal:** Deliver the *perception* of an AAA-inspired 3D game inside a modern web browser: material realism, distinctive lighting, coherent animation, spatial continuity, readable interactions, and stable frame pacing.

What matters is **the complete playable path**, not how attractive an isolated Blender render looks. A visually impressive HQ that stutters whenever the player turns toward its monitors, or a secret door that opens into unloaded geometry, fails the product goal.

### Non-negotiable invariants

1. **One continuous world**: the bookstore, secret passage, stairs and DedDrop HQ remain logically and physically connected. Streaming may defer cosmetic assets, but cannot teleport the character or remove structural ground below them.
2. **Physics and gameplay parity**: quality settings do not alter collision, stair traversability, interaction distances, logical door state, return path, or world-scale measurements.
3. **Critical assets first**: a world zone may become traversable only after essential collision, visible structural shell and gameplay dependencies are ready.
4. **Original logo preserved**: the full uploaded DedDrop artwork must be used without editing the source file; do not compress/re-encode the canonical JPEG as part of optimization.
5. **Measured before locked**: distinguish product target, candidate guardrail, verified result, and approved hard budget in every report.
6. **Real runtime as authority**: evaluate with the real player controller, working Rapier physics, HDR/color/post-processing configuration and interactive shelf in Chrome/Edge/Firefox/Safari as supported; Blender-only renders cannot establish compliance.
7. **Prefer stable pacing**: excessive particle fog, bloom, shadow cascades and exaggerated texture resolution lose priority before basic game feel does.

## 02. Scope and benchmarked spaces

| Test zone | Spatial scope from World Design | Character workload | Scene pressure |
|---|---|---|---|
| `street` | Compact entrance and facades | Spawn, orbit, shop entry | Outdoor visibility and facade/window materials |
| `bookshop` | PROPOSED 12 m × 18 m | Walk/run, turn between shelves, discover book | Repeated books, glass, indoor lights, close-camera detail |
| `passage` | Real secret shelf + vestibule + U-shaped stairs | Shelf activation, close camera, stairs, reverse | Animated and moving colliders, zone prefetch, occlusion |
| `deddrop_hq` | PROPOSED 22 m × 19 m | Arrival, orbit, inspect identity wall, optional terminals | Dense monitors/server props, emissive lights, decals, large sightlines |
| `boundary` | Street↔shop, shop↔passage, passage↔HQ | Cross both ways and return | Streaming churn, shader warmup, sound crossfades |

**Do not sum independent zone budgets as though all zones render at once.** Investigate the *maximum simultaneously visible/resident* scene, including the worst HQ arrival angle, reflective shop windows and any geometry revealed by an open door.

## 03. Reference hardware and devices

A performance promise must name a physical device and test conditions. Assign actual owned/borrowed machines before final budget approval.

| Profile ID | Intended reference, not a guaranteed capability | Baseline viewport | Product focus |
|---|---|---|---|
| `D-LOW` | Laptop/desktop with capable integrated graphics, 8–16 GiB RAM | 1280×720 internal render or equivalent DPR | Low, around 30 FPS |
| `D-MID` | Modern mainstream laptop/desktop; midrange integrated or entry discrete GPU | 1440×900 CSS viewport; DPR under preset control | Medium, 30–60 FPS |
| `D-HIGH` | Modern desktop with strong discrete GPU and ≥16 GiB RAM | 1920×1080 CSS viewport; DPR under preset control | High, approximately 60 FPS |
| `M-EXP` | Representative modern mobile device, selected later | Actual portrait/landscape viewport | **Experimental/P2 only**; not a V1 desktop acceptance device |

For each device, capture **brand/model, exact CPU/GPU, installed RAM, operating system, browser/version, browser GPU backend, viewport CSS pixels, devicePixelRatio, selected render scale, battery/AC, power mode, thermal state, background applications and network conditions**. GPU marketing class names alone are insufficient evidence.

**Do not claim mobile support simply because the page loads.** Functional joystick/touch gameplay is deferred and has its own QA gate.

## 04. FPS and frame-time targets

Frame time is more useful than an instantaneous FPS counter.

| Preset | Proposed experience goal | Ideal frame period | Suggested review rule |
|---|---|---|---|
| Low | **30 FPS** on designated `D-LOW` | 33.33 ms | Aim for P95 displayed frame time ≤33.3 ms in steady scenes |
| Medium | **30–60 FPS** on designated `D-MID` | 33.33–16.67 ms | Establish measured steady target per device; report P50/P95 and 1% lows |
| High | **60 FPS** on designated `D-HIGH` | 16.67 ms | Aim for P95 ≤16.7 ms after shader/asset warmup |

*These are review thresholds to test, not validated pass claims.* The delivery team must record whether P95 includes first-arrival/loading transitions or steady-state frames. If thresholds fail, profile and optimize; do not merely change the approved expectation silently.

### 04.1 Measurement methods

- Use `performance.now()` and `requestAnimationFrame` intervals for a **pacing proxy**, but distinguish frame presentation intervals from CPU/GPU workload.
- Use browser Performance traces for main-thread scripting, JS, rendering and long tasks.
- When supported and reliable, use WebGL2 GPU timing via `EXT_disjoint_timer_query_webgl2`, handling **disjoint/invalid samples**. Unsupported devices report `GPU timer unavailable`, not fictitious GPU numbers.
- Sample **P50, P95, P99**, worst sustained seconds, and long-frame count. Report a fixed warmup and sample window; see §18.
- FPS must never be reported without the **viewport/DPR/quality preset** and hardware profile.
- Monitor game responsiveness separately: movement and `E`-interaction should not feel blocked by asynchronous asset loading.

### 04.2 Proposed design allocation at 60 FPS (profiling hypothesis)

| Work | Initial investigative target | Notes |
|---|---|---|
| Fixed physics tick CPU | ~1–2 ms typical | Measure collision-heavy stairs and moving shelf |
| Character/camera/game-state CPU | ~1–2 ms | Avoid heavy React state updates per frame |
| Other JS/render submission CPU | ~2–5 ms | Includes culling, animation updates and command generation |
| GPU draw/shading | Investigate ~8–12 ms | Varies radically with resolution, shadows and effects |
| Scheduling/jitter headroom | Preserve meaningful slack | CPU and GPU may overlap; **do not add all numbers as a literal frame sum** |

These numbers are **investigation prompts**, not enforceable acceptance limits until a representative game prototype is profiled. Measure main-thread stalls caused by GLB decode, textures, shader compilation and GC separately.

## 05. Quality presets — feature parity guaranteed

| Feature | Low | Medium | High |
|---|---|---|---|
| Gameplay physics / colliders | **Identical** | **Identical** | **Identical** |
| Player animations / inputs | Core clips, full functionality | Core clips, full functionality | Core clips, full functionality |
| Relative internal render scale | PROPOSED 0.65–0.85 | PROPOSED 0.8–1.0 | PROPOSED 1.0 |
| Effective DPR ceiling | PROPOSED 1.0 | PROPOSED 1.5 | PROPOSED 2.0, if hardware supports |
| Lighting | Baked/ambient + essential practicals | Baked + selective dynamic accents | Higher-quality selective lights/shadows |
| Shadows | Very low cost or static | Limited casters, measured maps | Better selective quality, still capped |
| Bloom/post effects | Off or minimal | Very selective | Targeted moderate bloom/grade |
| Screen-space AO / reflections | Off by default | Only if measured worthwhile | Only where visible; no indiscriminate effects |
| Tiling world materials | Compressed smaller tier | Normal tier | Higher tier for proven hero closeups |
| Small props, cables and stickers | Distant decorative cull/LOD | Selective density | Full approved decorative density |
| Character | Same silhouette/control; optimized textures | Standard | Higher visual tier if justified |
| DedDrop original artwork | **Exact same unchanged JPEG** | **Exact same unchanged JPEG** | **Exact same unchanged JPEG** |

**Render scale** and **DPR cap** must be implemented consistently: do not inadvertently multiply the quality resolution twice. Profile the actual drawing-buffer pixel count; device DPR=2 at a large CSS viewport can quadruple fragment work relative to DPR=1.

**Quality-state invariant:** Quality changes are visual-only. Do not turn off gameplay-critical lights so completely that a staircase becomes unsafe or impossible to see. Do not unload colliders or remap input when switching presets.

### 05.1 Dynamic resolution (optional future improvement)

Automatic resolution adaptation is **not required for P0**. If later introduced, use hysteresis and a sustained multi-second trend, set explicit min/max bounds, and **avoid repeated rapid scale oscillation** during secret-door animations and HQ reveals. Default manual user selection remains available.

## 06. Candidate numeric scene-density guardrails (NOT HARD CAPS)

Earlier documents intentionally left triangle/draw budgets `TBD`. The following are **initial yellow-flag thresholds for a first Medium-preset benchmark**, useful for reviewing scene composition. They **do not represent tested performance** and may go up or down after actual traces.

| Simultaneously visible scene test | Investigative triangles/frame* | Investigative draw calls/frame | Why inspect here |
|---|---:|---:|---|
| Street-facing bookstore | ~0.3–0.7 million | ~150–300 | Facade, glass, exterior boundary |
| Deep bookstore view | ~0.5–1.0 million | ~200–400 | Books and repeated shelves |
| Secret passage / stair camera | ~0.2–0.6 million | ~120–250 | Dynamic door, tight-space camera |
| Full HQ hero arrival / workstation view | ~0.8–1.5 million | ~250–500 | Multiple electronics, signage and lights |

*Triangle values mean **actual rendered triangles for a sampled camera frame**, including submitted visible meshes, not only the unique triangle count in authored `.blend` files. Actual triangles vary with instancing and renderer statistics. These figures are **discussion ranges**, not official Three.js/AAA standards.*

**Escalation rule:** Crossing a candidate guardrail opens a profiling task, not an automatic rejection. A lower triangle count does not guarantee good FPS; draw calls, shadows, shader complexity, fill rate and memory may dominate.

### 06.1 Asset classes and density control

- **Architecture:** procedural sealed floors/walls/ceilings, real wall booleans, stable collision proxies; avoid unnecessary sculpted flat surfaces.
- **Books and duplicate props:** prefer instanced or merged materials/atlases where visibility, interaction IDs and variation allow.
- **Hero moving bookshelf:** keep a controlled hierarchy and a performant moving collider; profile animation and collider update jointly.
- **HQ monitors:** reuse frame geometry/materials; dynamic screen content should be limited to hero terminals. Idle monitors may use static or low-update textures.
- **Cables/graffiti/microdetails:** cheap variants or decals, appropriately batched; do not put individual dynamic shadow casters on every cable.
- **Character:** budget skinned meshes separately; prioritize rear-view silhouette and stable animation over unseen geometry.

## 07. Texture, compression and GPU-memory budget

### 07.1 Asset texture starting points (from Asset Guide)

| Asset group | Authoring baseline | Runtime optimization |
|---|---|---|
| Repeatable architecture | 1K–2K tile sets | Texture reuse, atlases, KTX2 where supported |
| Hero secret mechanism / hero equipment | Up to 2K when close-up requires it | Channel packing, mipmaps, compression |
| Books, small monitors, small props | 512–1024px atlases | Instance/reuse; avoid one material per book |
| Character outfit | 1K–2K atlas or small material sets | Skinning/material count and normal-map tests |
| Tiny distant decals | 256–512px | Culling, baked detail |
| **DedDrop logo** | **Original 1536 × 858 JPEG only** | Decode and display the original file, with correct aspect ratio |

### 07.2 Why VRAM cannot be inferred from GLB filesize

A 2K `RGBA8` texture is roughly **16 MiB base-level** and about **21.3 MiB with a full mip chain** before compression. A small network JPEG can still decode into a full-size uncompressed GPU texture. Actual memory varies with block-compression format, mip level count, renderer allocation and runtime driver; count *decoded GPU residency*, not only `.glb` bytes.

**Illustrative working-set review triggers (not approved caps):** Low ~256 MiB, Medium ~512 MiB, High ~1024 MiB **total game texture/geometry working-set estimates**. Treat these as coarse **hypotheses** only. On integrated graphics, VRAM is shared and browser usage/driver memory cannot always be accurately inspected; device-level memory pressure and crash behavior take precedence.

`renderer.info.memory.textures` is a **texture-object count**, not bytes. Record approximate memory based on dimensions, format, mipmaps, GPU capabilities and resource lifetime. Document unknowns instead of pretending precise VRAM telemetry.

### 07.3 Canonical logo exception — immutable

Source: `1792451569913.jpeg` (1536 × 858).

**Verified source SHA-256:** `b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f`

- Keep the source JPEG byte-for-byte identical, never crop/resize/recolor/retype/AI-regenerate.
- Decode the same source into a runtime image texture without rewriting the canonical file; normal GPU sampling/filtering does not constitute source-file modification.
- Do not produce a different compressed/material-derived **canonical logo** to improve FPS; any additional visual derivative needs separate user approval.
- Preserve ratio `1536:858`; adjust display-panel geometry to fit.
- Limit the number of logo instances if a full-image wall panel suffices; do not rasterize many redundant per-object versions.
- Verify source checksum in asset validation, along with scene screen-space appearance.

## 08. Geometry import and GPU resource lifecycle

### 08.1 Authoring to runtime

`Approved Blender source → Validated GLB → Optional Meshopt/Draco (benchmark chosen) → Texture compression/fallback → Asset manifest → CDN/static host → R3F loader → Rapier colliders + render geometry`

Do not use both Draco and Meshopt indiscriminately for the same asset. Choose a compatible codec per asset family based on real decode time, quality, network payload and browser support.

### 08.2 Resource budgets and leakage checks

- Reuse textures, materials and geometries rather than cloning per mount.
- Dispose render resources only when **no live zone/component** references them; keep reference counting or ownership manifest to avoid freeing shared assets under an active player.
- Unmounting decorative zones cannot remove active structural floors, doors or stairs.
- Repeated enter/leave trips should not steadily increase geometries, textures, listeners, materials, animation mixers or physics bodies without reaching a stable plateau.
- Track JavaScript heap via available browser tooling. Some GPU allocations will not appear in JS heap; inspect browser task/system memory when possible.

## 09. Lighting, shadows and post-processing cost policy

Lighting follows `ART_DIRECTION.md`:

- **Street:** modest daylight and believable facade/window readability.
- **Bookshop:** warm practicals and baked/static fill where feasible; no gratuitous dynamic shadow on every book.
- **Passage:** economical working lights that support safe stair visibility; restrained mood transition.
- **HQ:** cyan/magenta digital accents, readable neutral material response, monitor emissives; keep hero-logo composition visible.

**Prioritized cost cuts:**

1. Remove/scale screen-space effects that do not improve physical realism.
2. Reduce dynamic shadow casters and expensive soft-shadow samples.
3. Reduce unused light reach/ranges and overlapping shadow passes.
4. Lower render resolution/DPR before mutilating critical environment geometry.
5. Replace repeated high-frequency decorative objects with authored atlas/baked details/instances.
6. Lower hero texture tier only when camera-distance tests show acceptable visual parity.

Monitor screens may use **emissive material without individual dynamic point lights**; an emissive surface does not automatically illuminate surroundings in standard WebGL PBR lighting. Bake or author limited nearby lighting deliberately.

**Do not:** make the logo illegible, plunge interactive stairs into darkness, remove all character contact shadows in a way that visually detaches feet from the ground, or overexpose the neon to conceal low-detail geometry.

## 10. Asset download and startup loading policy

### 10.1 Startup state contract

`BOOT → CAPABILITY_CHECK → CRITICAL_ASSETS_LOADING → READY → PLAYING` with explicit `ERROR/RETRY` alternatives.

The player may enter the active world only after the initial zone has a working character, camera, essential floor/collision, navigation geometry and required control/interaction state. Cosmetic details can continue downloading after start.

**Provisional lab checkpoints, not SLAs:** Evaluate **first interactive** at ≤8 seconds on a designated desktop broadband **warm-cache** run and ≤15 seconds under a selected controlled **cold-cache network profile**; final thresholds are *TBD* once the first fully functional build exists. Never report these checkpoints as real results before capture.

### 10.2 Network budgeting starter hypotheses

| Payload class | Initial investigation target | Notes |
|---|---|---|
| Frontend JS/CSS boot | Prefer small, chunked critical runtime | Analyse dependency cost with production build |
| Spawn/entry critical 3D set | PROPOSED ≤15–25 MiB compressed transfer | Includes avatar, nearby collision and near shop; verify cold load |
| Initial deferred shop dressing | Prefetch opportunistically | Prioritize missing close visible detail over distant props |
| Passage critical (stair/floor/shelf) | Must finish before shelf opens | Exact transfer cap TBD |
| Full HQ cosmetic art | Stream before arrival when possible | HQ is not allowed to appear as black void |
| Total authored production library | **No global MB cap until profiling** | Disk/build bytes not equal active memory or network requests |

**Important:** `15–25 MiB` is an **investigative compressed transfer range**, not a promise. The right number depends on texture codecs, asset fidelity, hosting/CDN and test bandwidth.

### 10.3 Streaming and visibility rules

- Partition **render assets** by street, shop, passage and HQ while keeping one persistent gameplay world.
- The central asset manager prefetches passage essentials as the player approaches the secret shelf.
- Opening the shelf requires `ESSENTIAL_READY` for the next traversable route. If not ready, provide a visible *preparing passage* state or safe blocked action; never route into missing floors.
- Prefetch HQ structural visual/collision before the player reaches the final stairs, early enough to avoid a hard hitch.
- Optional workstation decals, distant posters, micro-clutter and nonessential audio can resolve later.
- Keep physics/stair colliders of the currently occupied and immediately adjacent area safe while unloading visual decoration.
- Prevent repeated URL loads by sharing promises/cache across zones.
- Prime shaders/textures **before** a user-facing hero reveal when feasible, and profile this cost separately.

## 11. CPU, React render loop, physics and animation

### 11.1 Gameplay simulation

- Use a fixed-step physics configuration appropriate to the game; **PROPOSED** 60 Hz physics simulation with capped catch-up steps and interpolation at visual framerate.
- Keep player transforms/velocity in game-loop or physics-managed mutable state; avoid updating global React state for player position every RAF tick.
- Use stable event/state APIs for discrete state transitions, such as `secret_bookshelf = opening/open`.
- Reuse Rapier collider shapes; avoid recomputing detailed triangle-mesh colliders every frame.
- For the sliding shelf, use an explicitly coordinated kinematic collision object/animation progress. Physics must remain authoritative about whether passage is clear.

### 11.2 Character system

- One skinned main humanoid, with stable bone mappings and idle/walk/run/turn/stairs locomotion.
- Profile animation mixer and skeletal skinning under realistic HQ lighting.
- Prefer in-place animation with controller-driven movement to avoid double translation.
- Exclude invisible avatar body layers beneath outfit if safe and allowed by lookdev.
- Interaction sensing should not raycast every decoration unnecessarily; use spatial candidates and structural LOS checks.

### 11.3 Browser event and pause behavior

- On tab background/visibility loss, pause or clamp accumulated simulation deltas; no 5-second physics catch-up on resume.
- Clear held input keys on blur; do not treat held `E` as repeated triggers.
- Audio may remain inactive until the user enables it; this must not block gameplay.
- Test resize, high-DPR screens, browser context loss and graphics preset changes.

## 12. Hero interactions and worst-case performance

### 12.1 Secret bookshelf

Must test **before/during/after** motion, when camera sees the moving shelf and additional passage geometry appears:

- Controller continues receiving input when allowed by interaction state.
- No simultaneous doubled audio/animation commands on double `E`.
- No static collider remains behind the open visual shelf.
- No shader-compilation or GLB decode hitch of unacceptable duration at the moment of reveal.
- Actual destination is visible and its essential collision is resident before passage traversal.
- Shelf animated visual, physics motion, audio and state machine remain synchronized even when FPS falls below target.

### 12.2 Descending stairs

- Watch camera occlusion checks; do not multiply expensive raycasts by every tiny stair mesh.
- Prefer authored efficient static collision for the steps, tested for both directions.
- No teleport, sudden FOV hack or character scale changes to hide bad geometry.
- Maintain practical stair lighting at Low.

### 12.3 HQ hero reveal

- Prewarm shaders, emissive materials and essential screen content.
- Avoid simultaneously turning on many dynamic-shadow lights.
- Keep original DedDrop logo readable at runtime camera viewpoint.
- Profiling includes the **single worst camera angle** across command center, server bank and hero wall.

## 13. Tooling and observability

### 13.1 Required instrumentation

| Signal | Suggested tool | Caveat |
|---|---|---|
| Rendered frame intervals / FPS | `requestAnimationFrame` telemetry | Proxy for frame pacing, not direct GPU cost |
| Render calls, triangles, geometries, texture objects | `renderer.info` | Counts, not measured VRAM bytes |
| JS CPU time / long tasks | Browser Performance panel | Capture while actually controlling player |
| GPU frame time | WebGL2 timer query extension where supported | Drop disjoint/unsupported results |
| Network payload and timing | DevTools Network and PerformanceResourceTiming | Resource Timing cross-origin visibility restrictions may apply |
| Build size | Vite production build report / bundle visualizer | Gzip/Brotli and HTTP transfer sizes differ |
| GLB asset inspection | glTF validator, Blender import test | Valid file alone does not prove correct runtime scale/rig |
| Draw-call/state diagnosis | Spector.js or equivalent | Optional tool, validate browser compatibility |
| Physics debug | Rapier collider overlays | Disable in production |
| JS heap and task memory | Browser developer tools | GPU allocations may not appear in heap |
| User flow smoke tests | Browser automation plus manual gamepad/keyboard actions | Verify loaded assets and scene readiness, not screenshot alone |

**Diagnostics release policy:** Debug overlays, profiling tools, expensive counters and verbose logs must be gated to development/benchmark builds. No user credentials or secret environment variables belong in bundled assets.

### 13.2 Required telemetry fields per benchmark run

`run_id`, `build_commit`, `zone`, `scenario`, `device_profile`, `hardware_cpu`, `hardware_gpu`, `ram_gib`, `os`, `browser_version`, `gpu_backend`, `viewport_css`, `pixel_ratio`, `drawing_buffer_px`, `quality_preset`, `sample_seconds`, `warmup_seconds`, `cache_mode`, `network_profile`, `fps_mean`, `frame_ms_p50`, `frame_ms_p95`, `frame_ms_p99`, `frames_over_33ms`, `frames_over_50ms`, `render_calls_p95`, `triangles_p95`, `textures_count`, `geometries_count`, `js_heap_peak_mb`, `gpu_time_p95_ms_if_available`, `js_mainthread_longtasks`, `input_to_feedback_ms`, `first_interactive_ms`, `outcome`, `notes`.

If telemetry is unavailable, mark it `N/A: unsupported` or `not measured`, never zero.

## 14. Measurement scenarios and camera paths

**Record deterministic movement instructions or camera/character trajectories** so screenshots, traces and regression runs compare like-for-like.

| ID | Test case | Duration target | Critical observation |
|---|---|---|---|
| `PB-01` | Cold load to playable street | Startup event | First interactive, network, shader compile, error feedback |
| `PB-02` | Warm load same browser | Startup event | Cache benefit and regressions |
| `PB-03` | Street orbit of storefront/window | ≥30s | Glass, sunlight, facade silhouette |
| `PB-04` | Bookshop central aisle walk/run | ≥60s | Book instancing, light and camera depth |
| `PB-05` | Hidden book activation, shelf opening | Entire reveal ×3 | Animation and collider frame spikes |
| `PB-06` | U-shaped stair down/up, stop/reverse | ≥60s | Camera collision, physics and headroom |
| `PB-07` | HQ wide hero arrival | ≥60s | Worst visible workload and original logo |
| `PB-08` | HQ desk/server orbit at varied camera distances | ≥60s | Screen shaders, high visual density |
| `PB-09` | Entire route street→HQ→street | Full traversal ×3 | Zone streaming, leaks and return functionality |
| `PB-10` | Preset switching Low→Medium→High→Low | Full switch cycle | Memory disposal, no physics change |
| `PB-11` | Background/resume, resize and reset | ≥3 repetitions | No large physics deltas, stale keys, context issues |
| `PB-12` | Extended exploration loop | ≥15min | Heap, geometry, textures and FPS drift |

### 14.1 Benchmark procedure

1. Build a **production** bundle for measurement; avoid interpreting development-mode React behavior as production speed.
2. Log browser hardware, build SHA, power mode, CSS viewport, drawing buffer size and cache/network conditions.
3. Run at least **30 seconds warmup** for a steady-state test or until required assets, lights and shader paths have settled; document exactly when warmup ended.
4. Capture **≥60 seconds** per steady scene where feasible; capture all finite interaction sequences individually and repeat them 3 times.
5. Run at least **three repetitions** on the same device/preset/zone and summarize the median of per-run metrics, plus variability and worst run.
6. Include first-visit/shader-warmup measurements as a separate category, not quietly excluded from all reports.
7. Capture failure traces and screenshots/recording from the actual player camera, including the secret door and logo.
8. Label all metrics with `MEASURED` only after a successful, reproducible run.

### 14.2 Handling variance

A single brief spike may be shader compile, GC, OS scheduling, GPU driver or asset decode; do not hide it. Classify it. Benchmark under both steady warm conditions **and** a cold/startup run. For repeatability, avoid major OS background updates, browser extensions and unstable power mode during controlled measurement.

## 15. Budget enforcement and regression policy

### 15.1 Status levels

- `PROPOSED`: candidate target/threshold without browser evidence.
- `MEASURED`: actual trace collected, with device/build/scenario recorded.
- `APPROVED`: stakeholder accepted numeric target for that device/preset/scene.
- `REGRESSION`: a previously approved target now fails, or a critical gameplay invariant fails at any preset.
- `WAIVED`: explicit documented exception identifying device/scene/technical tradeoff; never silently waived.

### 15.2 Build and review gates

**Gate A — Function (before detailed/paid asset work)**

- Approved world bounds, door/stair geometry, camera circulation, hero reserves and prop manifest.
- Device reference profiles selected.
- Candidate budgets documented in room briefs and performance report.
- Preliminary greybox benchmark or explicit documentation that results are pending.
- No paid Meshy generation before prop/image approval and separately confirmed pricing/spend.

**Gate B — Form (before runtime export)**

- Validate actual Blender mesh/texture/LOD families and structural openings.
- Record authored triangle counts, materials, textures and animation assets.
- Audit hero prop clearance, character contacts, and real camera views.
- Review four room corners, upward ceiling and two oblique ceiling views as required by the room-production skill.
- Export only after approved geometry and art.

**Gate C — Runtime (before public deployment)**

- Entire route playable in the real app at the target viewport/device.
- P0 interaction and return-path tests pass at Low/Medium/High (where supported).
- FPS/frame time, load, render-call and memory reports attached.
- Original logo hash checked and whole art displayed proportionally.
- Unsupported browsers receive an actionable fallback, not an empty screen.
- Explicit runtime and release approval.

### 15.3 CI feasibility

Automated checks can reliably validate file integrity, asset manifests, build limits, required GLB references and the logo checksum. A hosted CI GPU benchmark may not represent user hardware. **Do not make an unstable cloud runner FPS measurement the only ship/no-ship gate.** Use controlled reference-machine profiling for final graphics quality decisions.

## 16. Optimization playbook — by observed bottleneck

| Observed symptom | Evidence to inspect | First optimizations |
|---|---|---|
| CPU main thread dominates | JS profiling, draw calls, React updates | Fewer per-frame state updates, object reuse, instancing, less allocation |
| GPU fragment/fill dominates | Timer query, DPR sensitivity, postFX toggle | Lower DPR, reduce full-screen effects, cheaper transparencies/shadows |
| Draw calls dominate | Renderer info by scene angle | Merge safe static objects, atlas materials, instance repeating props |
| Geometry throughput dominates | Triangle histograms/scene statistics | LOD, remove occluded/distant micro-geometry, optimize heroes carefully |
| GPU memory pressure | Texture inventory and browser/device memory | Smaller KTX2 tiers, texture reuse, release inactive decoration |
| Shader compile hitch on reveal | Trace around first HQ arrival | Prewarm permitted shader variants and essential assets ahead of arrival |
| Network stalls | Waterfall, content sizes, latency | Zone prefetch, prioritized requests, caching and asset compression |
| Door/stair stutter | Physics profiler, collision shape count | Simplified static shapes, stable kinematic shelf, fewer raycasts |
| Browser only fails after revisits | Heap/object counts over multiple loops | Cleanup subscriptions, audio nodes, mixers, unreferenced GPU resources |

**Stop optimizing the wrong number.** A lower triangle count that also doubles draw calls can perform worse. Only adopt optimizations with before/after measurements and visible-quality comparison.

## 17. Trade-off and visual-fidelity approval

Use a **paired test**: original scene / optimized scene captured from the **same production player camera**, path and lighting. Review geometry silhouette, PBR realism, image/letter clarity, character quality and player interaction clarity.

**Must never regress:**

- True structural openings/visible destination.
- Working stair passage and return journey.
- Responsive character and camera.
- DedDrop logo artwork integrity/legibility.
- Basic path illumination, player footing and interaction prompt clarity.

**May be sacrificed first:** far-away tiny graffiti, nonessential particle fog, screen-space reflections, heavy bloom, unseen backside microdetails, redundant emissive lights, repeated cable segments and high-resolution shadows on minor props.

## 18. Example benchmark report template (no measurements yet)

This table is intentionally unfilled until implementation exists.

| Field | Example placeholder |
|---|---|
| Run ID | `TO_BE_ASSIGNED` |
| Commit/build | `NOT_BUILT` |
| Device/GPU/CPU | `UNSELECTED` |
| Zone/scenario | `PB-07 / hq hero arrival` |
| Preset/viewport | `High / 1920×1080` *(test configuration only)* |
| Cache/network | `TO_RECORD` |
| FPS mean / P50 / 1% low | `NOT_MEASURED` |
| Frame time P50 / P95 / P99 | `NOT_MEASURED` |
| CPU/GPU timing | `NOT_MEASURED` |
| Draw calls / rendered triangles | `NOT_MEASURED` |
| GPU working set estimate | `NOT_MEASURED` |
| Memory / decoder / shader spikes | `NOT_MEASURED` |
| Input response / first interactive | `NOT_MEASURED` |
| Gameplay validation | `NOT_EXECUTED` |
| Source logo SHA-256 | `b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f` |
| Decision | `PENDING` |

Store machine-readable results after implementation; propose `docs/performance/runs/<run-id>.json` and screenshots/video/logs in appropriately sized storage (avoid large binary repository commits unless explicitly approved).

## 19. Acceptance criteria for the artifact and eventual system

### 19.1 Document completion — review-ready

- [x] Product quality tiers and device-specific goals identified.
- [x] Cold load, streaming and memory safety rules documented.
- [x] Triangle, draw-call and resource candidate guardrails clearly marked **NOT VALIDATED**.
- [x] Repeatable scenarios, sample fields and measurement process defined.
- [x] Door/stair/HQ hero workloads and all quality modes represented.
- [x] Immutable original DedDrop logo requirement preserved.
- [x] Function/Form/Runtime approval gates defined.
- [ ] Hardware reference devices selected by product owner/team.
- [ ] Numeric acceptance ceilings calibrated from real browser traces.
- [ ] Stakeholder approves this specification.

### 19.2 P0 system release — must be demonstrated later

- [ ] Original avatar, bookshop, secret bookshelf, stairs and HQ rendered as real 3D geometry.
- [ ] Complete forward and reverse route traversable with one active player/camera/physics world.
- [ ] No unsafe passage opening into missing collision/assets.
- [ ] Door visual animation and physical obstruction are synchronized.
- [ ] Quality presets change graphics only, not gameplay rules or world geometry routes.
- [ ] Low/Medium/High performance measurements recorded on selected devices.
- [ ] Cold load, HQ arrival and repeat traversal provide acceptable feedback without irrecoverable stalls.
- [ ] Asset/heap/resource counts do not leak continuously after repeated zone visits.
- [ ] User-provided DedDrop logo unchanged, un-cropped, and correct aspect ratio.
- [ ] Browser failures have visible fallback or recovery message.
- [ ] Runtime evidence reviewed and release explicitly approved.

## 20. Open decisions and dependencies

1. **Choose actual benchmark devices.** Record specific hardware, screens and browser versions; current `D-LOW/MID/HIGH` are abstract target tiers.
2. **Choose network profiles and first-interactive acceptance times** after testing a first functional asset set.
3. **Profile initial library size and draw-call/triangle hotspots** using live camera views before converting yellow flags into enforceable limits.
4. **Determine required lighting, texture tier and dynamic shadows** per actual room.
5. **Profile camera/physics** in the approved U-shaped staircase and animated shelf corridor.
6. **Record GLB decoder choices**, KTX2 compatibility/fallback and visual parity per browser.
7. **Confirm any paid Meshy generation budgets separately**; this performance document does not authorize expenditure.
8. **Final mobile policy**: keep mobile secondary until true joystick/touch input and reference-device tests are approved.
9. **Review logo rights** before commercial public deployment; technical checksum validation does not establish legal permission.

## 21. Relationship to other source-of-truth documents

- `PRD.md`: overall product requirements and P0/P1/P2 features.
- `WORLD_DESIGN.md`: proposed room dimensions, travel path, stairs and structural openings.
- `ART_DIRECTION.md`: visual look, lighting, material honesty and logo display.
- `CHARACTER_SPEC.md`: rig, animations, player/camera and physics envelope.
- `TECH_ARCHITECTURE.md`: runtime modules, persistent Canvas/physics world and resource ownership.
- `INTERACTION_SPEC.md`: interaction/collider sequencing, readiness and return behavior.
- `ASSET_GUIDE.md`: modeling, PBR/GLB, topology, Meshy approvals and asset provenance.
- **This document**: device-bound performance hypotheses, repeatable metrics, profiling and future acceptance thresholds.

**Conflict resolution:** A newly proposed numerical budget cannot override a locked user decision or a previously approved non-negotiable gameplay rule. If a performance goal proves impossible on designated hardware, surface the trade-off and request approval instead of making unseen product changes.

---

## 22. Final recommendation and approval boundary

Proceed in the order **greybox playable loop → instrumented browser prototype → controlled performance capture → approved budget refinement → higher-detail hero assets → final runtime gates**. Do not commit to a fixed all-assets triangle count or promise 60 FPS on unselected hardware before the representative playable route exists.

This document is **ready for review as a performance specification**, but **not** evidence that any performance target has been achieved.

**Current status:** `DRAFT — PENDING PRODUCT OWNER PERFORMANCE REVIEW`  
**Repository status:** `No repository write or deploy performed for this artifact`  
**Suggested next milestone:** Consolidated documentation audit (`docs/README.md` as source-of-truth index), design/function gate checklist and first playable greybox plan **after** reviewing open spatial/asset questions.

**End of `PERFORMANCE_BUDGET.md` — v1.0**

## 23. V1.1 corrected benchmark topology and data confidence

- **Route:** street `Z<0` → bookstore `Z=0…18, Y=0` → rear secret aperture `Z≈18` → U-return shaft `Z≈18…25.7`, **30 proposed risers** → lower HQ rear entrance `Z≈18, Y=-5.20` → HQ X/Z `[-11,+11]×[-1,18]` beneath shop → exact same route back.
- **Spatial loading:** both the surface bookstore and basement may share the same projected X/Z footprint, but not vertical Y; horizontal-proximity-only streaming/culling is unreliable. Make zone residency/sensors aware of Y, portals, passage visibility and safety dependencies. Keep both levels' critical colliders ready near the transition.
- **Camera/reveal benchmark:** the arriving player looks toward the focal original logo wall near **Z≈-1**. Measure overdraw/visibility from HQ rear threshold, both stair directions and 3D-overlapping level positions.
- **No performance claim is upgraded:** Low ~30, Medium 30–60, High ~60 FPS are still goals; no P50/P95 measurements or hardware reports exist.
- **No geometry gate passes from this file:** section numbers and candidate budgets remain provisional until an actual browser trace is captured.
