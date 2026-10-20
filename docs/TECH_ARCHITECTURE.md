# ART CREATIVE — TECHNICAL ARCHITECTURE SPECIFICATION
## DedDrop Underground Interactive 3D Experience

| Field | Value |
|---|---|
| Document | `TECH_ARCHITECTURE.md` |
| Version | **1.1 — Geometry and event-authority correction** |
| Status | **Draft — technical review and runtime-prototype validation required** |
| Prepared | **20 October 2026** |
| Repository target | `https://github.com/Da-Rookie/Art-Creative` |
| Parents | Scope Revision V2; Project Blueprint; PRD v1.0; `WORLD_DESIGN.md` v1.0; `ART_DIRECTION.md` v1.0; `CHARACTER_SPEC.md` v1.0 |
| Scope | Browser-based single-player real-time 3D exploration |
| Rendering | Three.js + React Three Fiber (R3F), WebGL2 baseline |
| Physics | Rapier through `@react-three/rapier` |
| Asset authoring | Blender → validated glTF 2.0 / GLB |
| Skill process | **Build 3D Game Rooms**; gameplay-room adapter; Function → Form → Runtime review gates |

> **Document governance:** This file is a technical **design proposal**, not an implementation approval. Locked scope and the original DedDrop image are immutable. No branch, project code, asset generation, Meshy expenditure, commit, or deployment is authorized by this document. Numeric budgets, dependency versions, and detailed geometry dimensions remain **PROPOSED** until measured or explicitly approved.

---

## 01. Architecture north star

Build a **real, physically traversable 3D world** accessed in a browser. The player controls a realistic hooded/masked DedDrop Operative in third person; moves from a compact city street into a vintage bookstore; operates a secret bookshelf; descends real stairs; enters a continuous underground HQ; and can walk back outside. This is neither a sequence of panorama images nor a fake 3D landing page.

### Engineering invariants (must hold in every phase)

1. **World continuity:** one physical coordinate system and reliable two-way collision path; no mandatory teleport or visible page replacement across the three world zones.
2. **Independent responsibilities:** Blender/GLB render geometry, physics colliders, the player controller, third-person camera, events, and React UI have explicit ownership boundaries.
3. **Playable before polished:** greybox geometry/collision and camera clearance pass before expensive props or high-resolution textures.
4. **Deterministic-enough movement:** simulation advances at a stable fixed time step; render frame rate variations must not change character speed or interaction outcomes.
5. **Immutable original logo:** the supplied JPEG is used byte-for-byte, with the full frame/aspect ratio preserved, never regenerated or edited.
6. **Graceful degradation:** quality modes alter presentation, not paths, interactability, or core gameplay.
7. **Real-browser verification:** a Blender screenshot does not prove FPS, visibility, controller behavior, shader compatibility, or functional passage clearance.

**First delivery:** a complete playable vertical slice, not an oversized but empty map.

---

## 02. Decisions: locked, recommended, deferred

| ID | Decision | Status | Rationale / condition |
|---|---|---|---|
| ADR-001 | TypeScript + React + Vite SPA | **LOCKED** | Already established frontend scope |
| ADR-002 | Three.js + React Three Fiber and Drei | **LOCKED** | Real 3D engine/runtime inside website |
| ADR-003 | Blender-authored scene and GLB/glTF assets | **LOCKED direction** | High-fidelity editable 3D production |
| ADR-004 | Rapier via `@react-three/rapier` | **LOCKED direction** | Physics and collision system |
| ADR-005 | Third-person playable humanoid | **LOCKED** | Character/camera core experience |
| ADR-006 | Continuous shop → secret entrance → stair → HQ | **LOCKED** | Core experience contract |
| ADR-007 | Immutable DedDrop logo source | **LOCKED** | Explicit asset rule |
| ADR-008 | Zustand for app/UI/event state | **RECOMMENDED** | Small, bounded state store; not per-frame physics state |
| ADR-009 | Kinematic capsule + Rapier character controller | **RECOMMENDED** | Controlled movement with slide/step assistance; verify stairs |
| ADR-010 | Fixed physics time step (nominal 1/60 s) | **RECOMMENDED** | Stable simulation |
| ADR-011 | Single R3F Canvas and persistent physics world | **RECOMMENDED** | No scene reset on zone switch |
| ADR-012 | Data-driven zone loader/prefetch with explicit lifecycle | **RECOMMENDED** | Avoid loading all HQ hero assets during initial spawn |
| ADR-013 | Static Vite build, CDN deployment; no server V1 | **RECOMMENDED** | No accounts or persistent backend required |
| ADR-014 | GLB geometry with verified Meshopt/Draco as appropriate; KTX2 textures | **PROPOSED** | Optimize download/GPU memory after tests |
| ADR-015 | WebGL2 as baseline; WebGPU optional research | **RECOMMENDED** | Maximize broad browser compatibility |
| ADR-016 | Exact dependency versions and package manager | **DEFERRED** | Pin when coding starts after compatibility check |
| ADR-017 | Optional cinematic/animation library | **DEFERRED** | Prefer native Three/R3F mixers; introduce only as needed |
| ADR-018 | ECS/game framework | **NOT ADOPTED V1** | Complexity not warranted for one player / one route |

**Compatibility watch:** `@react-three/rapier` documentation distinguishes its v2 compatibility with React 19 / R3F 9 and v1 with React 18 / R3F 8. Before implementation, select, pin, install, and test a single compatible React/R3F/Drei/Rapier set. Do not independently upgrade major packages without regression checks.

---

## 03. System context

```mermaid
flowchart TB
  P[Player input<br/>Keyboard / Mouse / Touch optional]
  H[React UI Shell<br/>HUD, loading, settings]
  G[Game Runtime<br/>R3F + Three.js]
  W[World & Zone Registry]
  C[Character + Camera]
  I[Interaction/Event System]
  X[Rapier Simulation]
  A[GLB, textures, animation, audio assets]
  D[Static Site / CDN Hosting]
  P --> H
  P --> C
  H --> G
  G --> W
  G --> C
  G --> I
  C <--> X
  I <--> X
  I --> W
  W --> A
  D --> H
  D --> A
```

**Client-only V1:** user game state is held in memory; configurable graphics/audio preferences may persist to local browser storage. No business API, authentication, database, account service, AI agent, or authoritative online gameplay server is required for the first vertical slice. If a later feature requires external services, it must pass a separate architecture/security review.

### Responsibilities

- **React shell:** startup, error boundary, controls help, quality settings, audio consent, accessibility, non-3D overlay.
- **R3F runtime:** scene graph, render loop, cameras, model mounting, materials, lighting and scene-level effects.
- **Zone system:** surfaces, assets, load states, activation and unload hints.
- **Physics:** static/dynamic/kinematic colliders, sensors, world-step timing, collision queries.
- **Player:** inputs, simulation-space locomotion, animation parameters and physical character position.
- **Camera:** orbit/follow state, obstacle checks, safe interpolation, cinematic transitions.
- **Interaction:** target discovery, validation, one-shot triggering, world state updates and feedback.
- **Audio:** environmental beds, event one-shots, spatial source positions, user mute/consent.
- **Asset pipeline:** Blender source → QA → compressed runtime GLB/texture tiers → manifest/CDN.

---

## 04. Layered runtime architecture

```text
┌───────────────────────────────────────────────────────────┐
│ Application Shell                                         │
│ React / Vite / Settings / HUD / Error Boundary / Audio UI│
├───────────────────────────────────────────────────────────┤
│ 3D Game Composition                                      │
│ R3F Canvas, WorldZoneManager, Character, Camera, Lighting│
├───────────────────────────────────────────────────────────┤
│ Gameplay Domain                                          │
│ Input Mapper, Locomotion, Animator, Interaction, Events  │
├───────────────────────────────────────────────────────────┤
│ Physics & Spatial                                        │
│ Rapier World, Colliders, Sensors, Scene Queries          │
├───────────────────────────────────────────────────────────┤
│ Asset & Streaming Infrastructure                          │
│ GLB Loader, Texture Manager, Zone Manifest, Prefetch     │
├───────────────────────────────────────────────────────────┤
│ Static Delivery                                           │
│ Built JS/CSS + public asset URLs + CDN                    │
└───────────────────────────────────────────────────────────┘
```

The ownership boundary matters: the React component tree **declares** world components; the physics simulation **owns** player collision-corrected location; the visual rig **reads** that location; game events modify world state **only through controlled APIs**. Avoid duplicated positions with conflicting authorities.

---

## 05. World coordinates and spaces

Adopt the earlier World Design convention exactly:

- Units = **metres**, right-handed Three.js world, **Y is up**.
- `X` is left/right, `Z` goes from street into the site.
- Surface finished floor is `Y = 0`; the revised **proposed** HQ floor is `Y = -5.20m`, with `4.40m` clear height and ceiling underside `Y=-0.80m`.
- Origin `(0, 0, 0)` is the bookshop front entrance threshold.
- Default spawn **PROPOSED** `(0,0,-6)` facing +Z.
- Model export transforms must be documented; feet/root pivot align to contact surfaces.

**Coordinate ownership:** `WorldLayout` defines immutable physical anchors: spawn points, door frame anchors, secret-book interact marker, landings, HQ hero identity wall, no-go bounds, audio sources and loading triggers. Both the GLB placement and the runtime collider manifest refer to the same logical IDs.

**Important:** `WORLD_DESIGN.md` V1.1 relocates the HQ to **under the bookstore** (`X=-11…11`, `Z=-1…18`), instead of the old rear annex (`Z=28…47`). The staircase concept descends **5.20m** via 30 risers / 2×15 in a U-return shaft, moving away from and then back toward the storefront; HQ entrance is at the basement rear wall **`Z≈18`**. These are unapproved metric values pending Blender-dimensional plans, wall Boolean tests and actual character/physics/camera clearance. The world is not implementation-ready merely because the arithmetic is internally consistent.

---

## 06. Runtime render and update loop

**One persistent `<Canvas>`** hosts the scene; do not remount it when the player changes zones. Under it, one persistent `<Physics>` context owns world colliders. Scene zones are activated as components/asset groups as required, without resetting character state.

### Frame ownership and order

1. Capture and normalize input events into an input snapshot.
2. On fixed simulation tick, calculate camera-relative desired planar velocity.
3. Use Rapier controller to resolve collision-aware displacement and grounding/stair rules.
4. Apply corrected next physics transform (kinematic body) and record authoritative simulated pose.
5. Resolve proximity/collision sensor state and pending interaction commands.
6. Derive animation speed/direction and blend poses to current physical movement.
7. Interpolate camera follow position/orbit/occlusion relative to the physical player anchor.
8. Render scene and HTML HUD; update persistent UI state only on semantic changes.

**Implementation note:** R3F's `useFrame` participates in the render update, while Rapier may advance on a fixed physics step; do not accidentally advance the simulation twice. A custom fixed-step manager is optional if the integration already provides a tested fixed step. The exact hook for before/after physics sync must be chosen after checking installed library APIs.

**Do not** run React `setState` for per-frame character/world transforms, recreate 3D geometries/materials inside `useFrame`, or put a new physics world inside every zone.

---

## 07. Player controller and animation integration

### Movement authority

**Recommended P0:** kinematic Rapier body + capsule collider, with Rapier Kinematic Character Controller handling corrected movement, slope/step checks, and collision sliding.

Suggested P0 avatar values from `CHARACTER_SPEC.md`:

| Variable | Initial PROPOSED setting | Role |
|---|---:|---|
| Visual character height | `1.80 m` | Rig/world proportions |
| Capsule radius | `0.30 m` | Contact width |
| Capsule total height | `1.80 m` | Headroom and obstruction |
| Walk speed | `1.9 m/s` | Default exploratory pace |
| Run speed | `3.7 m/s` | Shift-held movement |
| Nominal gravity for scene dynamics | `9.81 m/s²` | Scene physics setting |
| Interaction range | `1.60 m` | Nearby targets |
| Fixed physics delta | `1/60 s` | Recommended baseline |

**Rapier capsule convention:** capsule cylinder half-height = `(total_height - 2 × radius)/2`, thus `0.60 m` for total `1.80 m` and radius `0.30 m`.

**Controller-specific caution:** kinematic bodies are not automatically affected by gravity in the same way as dynamic bodies. Grounding, downward motion, snap-to-ground and fall/recovery behavior must be explicitly tested/configured. The built-in character controller computes permitted **translations**; character facing/rotation is handled separately by the gameplay controller/visual rig.

### No double movement

- Player controller proposes input motion.
- Rapier resolves permitted translation.
- Only **Rapier-approved** transform advances gameplay position.
- Animated visible rig follows that transform and has in-place locomotion by default.
- The camera interpolates from the resulting pose.
- Root motion should not independently displace the physics body.

### Animation domain

`IDLE ⇄ WALK ⇄ RUN`, blended turning/start/stop, stair ascent/descent adjustment, interaction-reach (P1), and safe recovery. Drive mixers with measured velocity/grounding. Reserve retargeting metadata with original asset rights and skeleton mapping.

### Collision layers (logical names)

`WORLD_STATIC`, `WORLD_DYNAMIC`, `PLAYER`, `INTERACTION_SENSOR`, `CAMERA_QUERY`, `DECORATIVE_NONCOLLIDING`.

Exact Rapier collision-group bitmasks are implementation details and must be tested. Decorative cables and books should not individually block the player unless explicitly designed as obstacles.

---

## 08. Third-person camera architecture

**Modes:** `FOLLOW`, `ORBIT`, `TIGHT_SPACE`, `CINEMATIC`, `PAUSED`.

The camera controller is **not** the player controller: it reads the authoritative player pose and independently computes a safe optical viewpoint.

**PROPOSED defaults:** `60°` vertical FoV; player follow anchor approximately `1.45 m` above feet; usual camera distance `3.25 m`; orbit/zoom limits `1.5–4.5 m` in open spaces; short collision-aware boom where needed.

### Per-frame camera solve

1. Determine pivot/follow target from interpolated player position.
2. Integrate user yaw/pitch/zoom, respecting pitch/radius bounds.
3. Compute ideal desired camera position.
4. Sweep or shape/raycast along target-to-camera direction against `CAMERA_QUERY` relevant geometry, **excluding player rig and nonblocking decoration**.
5. Clamp to safe surface with near-clip padding; interpolate position and target to avoid jerks.
6. Restore preferred distance when obstruction clears without immediate pop-out.

Narrow corridor/stairfall fallback may require near-camera geometry fading or a closer shoulder camera, but **never hide actual structural flaws** through forced character scaling or camera teleportation. Enter cinematic mode only for short, skippable beats; always return control.

**Debug overlays:** camera desired/actual positions, collision hit distance, frustum/FoV and camera state; disabled in production.

---

## 09. Structural world and collision build

**Architecture source:** one Blender-owned canonical shell with real floor/wall/ceiling thickness; doors/windows/openings cut using approved Boolean geometry **before** decorative jambs and trim.

**Three independent exports/manifests:**

1. **Render geometry:** PBR surfaces, visual furnishings, textures, decals, lightmaps.
2. **Collider geometry:** simplified static walls, stair contact, doors/obstructions; matching physics identifiers.
3. **Semantic metadata:** object IDs, transforms, opening statuses, interaction anchors, culling/zone bounds, camera markers.

Do not depend on auto-generated trimesh colliders for all detailed furniture; this can create costly or snag-prone collision surfaces. Use cuboids/capsules/compound volumes for large static pieces; use justified mesh colliders for irregular walkable architecture only after profiling and navigation QA.

**Opening IDs (from World Design):** `OP-EXT-01`, `OP-EXT-02`, `OP-EXT-03`, `OP-SEC-01`, `OP-STAIR-01`, `OP-HQ-01`. Each opening needs declared wall, aperture geometry, clear dimensions, destination and runtime passability.

**Secret door:** real wall aperture plus visually moving bookshelf collider. Passage through the aperture must not be blocked by an invisible static wall after opening.

---

## 10. Game interaction/event architecture

### Interaction processing

`Proximity/line-of-sight candidate → prompt → user intent → guards → accepted command → domain event → state transition → visual/audio feedback`.

Sensors or proximity calculations identify candidates. The UI prompt shows only for a valid in-range target. Commands are validated in a single central interaction service and applied **once**; DOM components should not directly set arbitrary world transforms.

### Suggested typed contracts (interface sketches only)

```ts
type ZoneId = 'street' | 'bookshop' | 'passage' | 'deddrop_hq';
type DoorState = 'locked' | 'available' | 'opening' | 'open' | 'closing';

type InteractionKind =
  | 'inspect_hidden_book'
  | 'use_secret_return_switch'
  | 'inspect_deddrop_wall'
  | 'toggle_demo_monitor';

interface InteractionTarget {
  id: string;
  zoneId: ZoneId;
  kind: InteractionKind;
  anchorWorld: readonly [number, number, number];
  maxDistanceMeters: number;
  enabled: boolean;
  requiresLineOfSight?: boolean;
}

type GameCommand =
  | { type: 'INTERACT'; targetId: string; requestId: string }
  | { type: 'CINEMATIC_SKIP' }
  | { type: 'RESET_TO_SAFE_SPAWN' };

type DomainEvent =
  | { type: 'SECRET_DOOR_OPENING'; atMs: number }
  | { type: 'SECRET_DOOR_OPENED'; atMs: number }
  | { type: 'ENTERED_ZONE'; zone: ZoneId; atMs: number }
  | { type: 'INTERACTION_REJECTED'; targetId: string; reason: string };
```

**Deduplication:** `requestId`/active-transition guards reject repeated `E` presses while the shelf animation runs. `atMs` is **runtime elapsed time**, not a requirement to synchronize to a server clock. Domain events trigger audio/cinematic/HUD reactions once; state is centralized, not independently reimplemented by a texture, mesh and collider.

### Secret bookshelf state and physics invariants

```mermaid
stateDiagram-v2
  [*] --> Locked
  Locked --> Available: discovery / clue activated
  Available --> Opening: valid E interaction
  Opening --> Open: animation + collision safe
  Open --> Closing: optional return/close trigger
  Closing --> Available: restored collider / animation complete
```

| State | Visible shelf | Physical blocker | Walk-through? |
|---|---|---|---|
| `locked` | Closed | Blocked | No |
| `available` | Closed | Blocked | No |
| `opening` | Moving | Blocking corridor until safe clearance achieved | Only when aperture is actually clear |
| `open` | Fully displaced | Corridor unobstructed | Yes |
| `closing` | Returning | Prevent unsafe collision closure | Guard player occupancy |

**Critical guard:** Never close the shelf on an occupied threshold. Option: disable close when a player is inside the hazard volume, or delay until exit. If it auto-closes, an accessible interior return switch must work. Preserve a continuous path back to the store.

### Sequencing a valid event

```mermaid
sequenceDiagram
  participant P as Player
  participant U as Input/UI
  participant I as Interaction Service
  participant S as Secret Door State
  participant R as Physics
  participant V as Visual + Audio
  P->>U: Press E near hidden book
  U->>I: INTERACT(targetId, requestId)
  I->>S: Check range, LOS, transition guard
  alt Accepted
    S-->>I: OPENING command accepted
    S->>S: Advance single authoritative progress p at simulation tick
    S->>R: Set kinematic shelf collider transform from p
    S->>V: Render/seek animated shelf transform from the same p
    R-->>S: Measured aperture/capsule clearance and occupancy
    S->>S: Transition OPEN only after p=1 and clearance verified
    S-->>U: OPEN / passage now traversable
    S-->>V: One-shot audio/feedback event (presentation only)
  else Rejected
    I-->>U: No-op / contextual feedback
  end
```

**Authority contract:** The **Secret Door State/Mechanism Controller** owns `p` and states; both the Rapier kinematic shelf collider and rendered shelf read **the same p**. The visual/animation adapter may report completion telemetry but **must never authorize collider removal, passage clearance or the state transition itself**. A later render frame may interpolate visuals without changing collision. Physics clearance is verified before `OPEN` is published.

---

## 11. Zone manager, preloading and memory lifecycle

### Zone strategy

Use **one world** with logical zones. Conceptual zone order:

`STREET ↔ BOOKSHOP ↔ PASSAGE ↔ DEDDROP_HQ`.

Each zone exposes:
- `id`, world bounds / trigger volumes, render asset IDs, essential collider IDs, optional decoration asset IDs, audio ambiance ID, priority and adjacent zones.
- Status: `unrequested`, `loading`, `ready`, `active`, `inactive`, `failed`.
- LOD/quality selections and per-zone memory ownership.

**Required gating behavior:** do not allow a player to move into a visually or physically absent region. The floor, collider and essential doorway/route assets of a zone must be ready before access is enabled. Decorative HQ props may finish loading progressively *without blocking the game*, but essential collision/navigation is complete first.

### Proposed streaming flow

- **Initial:** load app shell, essential avatar, street/bookshop low/medium geometry and colliders; expose Play when these are ready.
- **Player approaches rear shop:** prefetch passage geometry, collision and door animation.
- **Player opens shelf:** passage must already be usable or show a clear waiting/loading cue; never show an open void without a floor.
- **Player descends:** prefetch HQ structural shell, core props, materials and logo before the HQ reveal.
- **Player returns:** keep neighbouring zones cached within measured memory limits; release high-cost inactive decoration safely if needed.

**Do not** unload currently active colliders, detach the player’s ground, reset world state, discard shared textures in use, or accidentally trigger repeated asset loads during camera orbit.

### Asset state lifecycle

`unrequested → loading → decoded → GPU_ready → active → cached_or_released`.

Loading UI should distinguish asset request/decode failures from unsupported GPU/canvas errors. Shared resources should be reference-counted or persist in a well-scoped cache; dispose resources only when no mounted scene still relies on them.

---

## 12. GLB and texture pipeline

```text
Approved world/function briefs + character design
      ↓
Blender 3D composition / rigging / materials / geometry
      ↓
QA: scale, normals, UVs, bounds, naming, skeleton, collider parity
      ↓
Runtime exports: GLB, source manifests, textures, lightmaps, audio
      ↓
Controlled optimization: Meshopt or Draco; KTX2/Basis when tested
      ↓
Loader compatibility + byte/hash verification
      ↓
R3F scene assembly → runtime browser QA
```

### Asset constraints

- Preserve editable `.blend` files and proof of asset origin.
- Use glTF 2.0 / `.glb` with explicit export transformations.
- Preserve material intent: base color and emissive maps in correct display color spaces; normal/roughness/metallic data maps treated appropriately.
- Meshopt versus Draco is not an aesthetic decision; choose by measured decode cost, compression ratio and runtime device compatibility. Avoid compressing everything blindly.
- For KTX2, configure an appropriate transcoder and detect renderer support. Keep verified fallbacks for devices that cannot use a texture variant.
- Animation clips have stable names and binding metadata. Character geometry, physics and camera use one scale contract.
- Static light baking/lightmaps must line up with the same fixture/environment manifest used by runtime and renderer.
- Derive full scene from validated assets; do not silently use blank cubes or image planes as finished production geometry.

### Asset manifest sketch

```json
{
  "assetId": "bookshop-shell",
  "revision": "draft-v1",
  "zoneId": "bookshop",
  "renderGlb": "/assets/world/bookshop/bookshop-shell.glb",
  "colliderManifest": "/assets/world/bookshop/bookshop-colliders.json",
  "coordinateUnits": "meters",
  "modelForward": "+Z",
  "lods": ["high", "medium", "low"],
  "sourceFile": "blender/world/bookshop.blend",
  "sourceLicense": "project-authored",
  "integritySha256": "TO_BE_FILLED_AFTER_EXPORT"
}
```

Separate physics metadata file may refer to named collider meshes; the names must be validated in CI.

---

## 13. Original DedDrop logo — immutability implementation

**This rule has precedence over routine image optimization.** The original uploaded image must remain the **sole canonical artwork**, including black background, grid, glitch marks, skull/envelope, and all lettering.

| Requirement | Canonical value |
|---|---|
| Original uploaded filename | `1792451569913.jpeg` |
| Original resolution | `1536 × 858 px` |
| SHA-256 | `b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f` |
| Intended repository path | `public/assets/brand/deddrop/deddrop-logo-original.jpeg` |
| Render behavior | Uncropped, uniform aspect, neutral mapping |
| Variants | **Not authorized** without explicit separate approval |

### Hard requirements

1. Copy the original **exact file bytes** once from the user upload. Verify SHA-256 immediately and in build checks.
2. Do not transcode, recompress, remove backdrop, isolate skull, redraw, replace typography, recolor, crop, distort, or feed to an AI generator for redesign.
3. In Three.js, place the **complete source image** on a correctly aspect-fitted plane/monitor/wall display. Do not use a cover-style UV crop or non-uniform physical ratio.
4. External sign frame, wall geometry, surrounding lights or camera movements can change; source logo pixels and composition cannot.
5. Do not infer that the image is transparent (it is a JPEG with full rectangular background).
6. Browser-side image decoding into a texture is allowed to display the original; do not ship an altered derivative as the canonical file.
7. Logo may not appear on the bookstore public facade, preserving the secret-identity story premise.
8. Verify source ownership/licensing/trademark risks before public commercial release. The user's request to use an image is not proof of third-party rights.

**Build check proposal:** hash comparison with canonical checksum; image dimension/aspect verification; flag unauthorized extra `deddrop-logo-*` variants in brand asset folder; visual screenshot inspection from main HQ reveal camera.

---

## 14. Scene lighting, PBR and rendering settings

Lighting inherits the art direction: city/daylight → warm tungsten bookshop → dark threshold → deliberate cyan/magenta HQ with readable material separation.

- Apply a consistent tone mapping/color management policy across scene zones; do not change saturation on logo art to match palette.
- **Bookshop:** baked or mostly static soft GI approximation, natural daylight through actual windows, warm visible practical sources.
- **Passage:** transition lights tied to a shared fixture schedule; silhouettes and treads remain visible.
- **HQ:** restrained emissive monitors, branded physical sign lights, a small number of dynamic accents, contact-shadow cues and baked static fill.
- **Materials:** PBR roughness/metalness, baked details/normal maps, UV-provenance, appropriate reflectance.
- **Post effects:** bloom, ambient occlusion, color grading and motion blur remain optional and quality-scalable. No full-screen bloom that blows out monitors or washes away the original logo.
- Render correct shadows where functionally required; avoid every neon light casting high-resolution real-time shadows.
- LOD, instancing, draw-call control and physically plausible props matter more than indiscriminately increasing samples/effects.

**No fake architecture:** a static backdrop may extend a distant city horizon but cannot replace navigable bookstore or HQ geometry.

---

## 15. Quality presets and budgets

**Targets are proposals to validate, not guarantees.** Test on real devices and document actual GPU/CPU hardware, viewport, pixel ratio, browser versions, first load and warm-cache results.

| Preset | Goal | Technical levers | Gameplay invariant |
|---|---|---|---|
| Low | Smooth traversal on constrained desktop / capable mobile | Smaller textures, lower DPR, reduced effects and shadow distance | Same physical geometry/colliders |
| Medium | Balanced visual consistency | Moderate textures, moderate shadows, limited bloom | Same events/routes |
| High | High-end cinematic presentation | Rich PBR materials, higher shadow resolution, selected post-FX | Same events/routes |

**PROPOSED performance targets:** Low ≈30 FPS, Medium 30–60 FPS, High ≈60 FPS on explicitly selected hardware tiers. All values must be measured across street, shop, animation transition, stairs, and busy HQ.

### Hard numerical budgets (intentionally TBD)

| Metric | Measurement requirement | Status |
|---|---|---|
| Initial payload MB / first interactive time | Cold cache and warm cache | **TBD through profiler** |
| Total triangles / visible tris | Per zone and whole runtime | **TBD** |
| Draw calls | Scene hot spots and worst HQ angle | **TBD** |
| Texture/GPU memory | Distinct quality presets | **TBD** |
| JS and physics frame cost | P50/P95 measured frame time | **TBD** |
| Shader compilation stalls | First visit/camera orbit | **TBD** |
| Scene load/zone prefetch time | Slow network throttling | **TBD** |
| Physics collider count | Measured collision cost | **TBD** |

Never assert “AAA quality at 60 FPS” on all browsers without supporting measurements. Preserve smooth control/frame pacing over unnecessary micro-details when tradeoffs are required.

---

## 16. Audio architecture

- Soundscape `street`, `bookshop`, `passage`, `hq`, each tagged to zones.
- Interactive one-shots: book click, shelf rail/drive, switch, monitor.
- Surface-sensitive footsteps are keyed by material ID and actual animation/velocity conditions.
- Volume categories: master, ambience, interaction. Spatial sound for placed emitters; nonspatial UI sounds where appropriate.
- Unlock sound after an explicit user gesture due to browser autoplay restrictions.
- Mute setting applies immediately and is persisted locally if user grants normal storage access.
- Fade or crossfade ambient tracks at transitions; avoid duplicated loops when zones remain cached.
- Store licensing/provenance for any external sound resource.

No mandatory soundtrack, voice acting, microphone access, or audio-derived game mechanic in P0.

---

## 17. UI state, persistence and accessibility

**Store separation**:

- `useSettingsStore`: quality, volume, mute, sensitivity, reduced motion; may persist locally.
- `useGameSessionStore`: zone, current interactable target, door state, HUD prompt, camera mode, last safe anchor; in-memory initially.
- `physics/player` internal mutable state: character position, velocity and contacts; **not** a rapidly changing Zustand/React state dependency.
- `asset manager`: async loader and readiness statuses; no redundant per-component fetches.

UI should remain HTML/React for accessibility and control hints rather than embedding all user interface text as tiny unreadable 3D textures.

**Startup state flow:** `BOOT → CAPABILITY_CHECK → CRITICAL_ASSETS_LOADING → READY → PLAYING → PAUSED/ERROR`.

A WebGL context loss, missing GLB, audio denied, or decoder problem requires user-visible recovery/error feedback. Do not silently display a black canvas. Reduced-motion option must tame fast camera cuts and glitch flashes. Keyboard navigation must remain usable for menu/settings.

---

## 18. Error handling, diagnostics, and recoverability

### Failure scenarios

| Failure | Expected behavior |
|---|---|
| Unsupported browser/GPU | Compatibility notice; never blank screen |
| Critical GLB failed | Error UI with retry/reload; no walk into void |
| Noncritical prop load failed | Fallback omission + logged warning; core route remains open |
| Rapier init error | Block entering playable session; meaningful diagnostic |
| Stale interaction / double E | Reject idempotently, keep door state valid |
| Player gets stuck/falls | Manual reset to validated safe anchor; log incident in dev |
| WebGL context loss | Pause, tell player; recover on context restore when feasible |
| Page hidden/tab suspended | Pause/reconcile elapsed time; avoid huge physics catch-up |
| Audio context locked | Await user consent/interaction, continue silent play |
| Asset memory pressure | Reduce quality; unload optional inactive render assets safely |

### Debug build capabilities

Physics collider outlines, zone bounds, event log, current player pose and FPS/frame time, active asset counts, draw calls, texture count, camera probe, world origin, door state, animation state and safe anchors.

Debug tools must be **disabled or gated** in production and never expose API keys.

---

## 19. Security, privacy, rights, and production safety

- Public SPA has no trust boundary for client-side world data. Do not embed secrets or API credentials in Vite-exposed variables or source assets.
- Static assets may be downloaded by users; do not bundle unreleased IP or confidential project files into `/public`.
- No user account/analytics/tracking required for V1; optional analytics require review and privacy-aware settings.
- All externally sourced character models, props, textures, animation packs, and audio must carry license and source records.
- The original user-provided logo remains byte-locked **and** subject to independent rights verification before public/commercial deployment.
- Do not place copyrighted Watch Dogs/DedSec graphics or branded textures copied from mood references in final game assets without rights.
- Paid Meshy/API generation cannot occur without approved asset references, current verified pricing, explicit spend consent, and keys stored outside chat/repository. Never automatically retry ambiguous paid tasks.
- Public deploy approval and domain choice are separate decisions from coding authorization.

---

## 20. Repository and module layout (PROPOSED; not yet created)

```text
Art-Creative/
├── README.md
├── package.json                 # Versions pinned at implementation
├── vite.config.ts
├── tsconfig.json
├── public/
│   └── assets/
│       ├── brand/deddrop/deddrop-logo-original.jpeg
│       ├── characters/deddrop-operative/
│       │   ├── operative.glb
│       │   └── character-manifest.json
│       ├── world/
│       │   ├── street/
│       │   ├── bookshop/
│       │   ├── passage/
│       │   └── deddrop-hq/
│       ├── audio/
│       └── textures/
├── src/
│   ├── app/
│   │   ├── App.tsx
│   │   ├── routes/                # SPA only when actually needed
│   │   └── errors/
│   ├── game/
│   │   ├── GameCanvas.tsx
│   │   ├── runtime/
│   │   │   ├── GameLoop.ts
│   │   │   └── GameSession.ts
│   │   ├── input/
│   │   ├── character/
│   │   │   ├── components/
│   │   │   ├── controllers/
│   │   │   ├── animation/
│   │   │   └── config/
│   │   ├── camera/
│   │   ├── physics/
│   │   ├── interactions/
│   │   │   ├── commands/
│   │   │   ├── events/
│   │   │   └── state-machines/
│   │   ├── world/
│   │   │   ├── zones/
│   │   │   ├── props/
│   │   │   ├── triggers/
│   │   │   └── world-layout.ts
│   │   ├── assets/
│   │   ├── graphics/
│   │   └── audio/
│   ├── ui/
│   │   ├── hud/
│   │   ├── menus/
│   │   └── loading/
│   ├── state/
│   └── types/
├── tools/
│   ├── asset-validation/        # Local tooling after build approval
│   └── benchmark/
├── content-source/              # Only if approved and not publicly shipped
│   └── blender/
├── docs/
│   ├── README.md
│   ├── SCOPE.md
│   ├── BLUEPRINT.md
│   ├── PRD.md
│   ├── WORLD_DESIGN.md
│   ├── ART_DIRECTION.md
│   ├── CHARACTER_SPEC.md
│   ├── TECH_ARCHITECTURE.md
│   ├── INTERACTION_SPEC.md
│   ├── ASSET_GUIDE.md
│   └── PERFORMANCE_BUDGET.md
└── tests/
    ├── unit/
    ├── integration/
    └── e2e/
```

**Source location note:** native `.blend` files may become very large. Store large binaries with an explicitly approved Git LFS or external asset strategy rather than silently committing gigabytes into ordinary Git. Keep shipped `/public` assets separate from editable master assets; treat `content-source/` as optional and decide before implementation.

### Suggested branch control

`main` stable; proposed `develop` integration; focused feature branches for foundation, player/camera, bookstore, secret passage, DedDrop HQ, polish. Branch creation and pushes require a separate execution instruction.

---

## 21. Operational CI / quality gates (design only)

**Proposed CI tasks:**

1. Install dependencies using a lockfile and the chosen package manager.
2. Run formatting, TypeScript type check, lint and unit tests.
3. Validate manifests, asset IDs, file paths and all `GLB` references.
4. Verify **canonical DedDrop JPEG hash and source dimensions**.
5. Validate no secret keys or unsafe large binaries are accidentally committed.
6. Build Vite production bundle and surface warnings.
7. Smoke-test loading and route interaction in a real browser (headless where practical).
8. Run E2E navigation: spawn → bookstore → open shelf → descend → HQ → return.
9. Generate profiling/capture evidence for high-fidelity release candidates.

**CLI examples for a future approved implementation** (illustrative, *not run*):

```bash
npm ci
npm run lint
npm run typecheck
npm run test
npm run build
npm run preview
```

The actual scripts must be defined first; do not assume every command exists just because it appears here.

### Asset validation tests

- Image hash/dimensions; GLB glTF conformance; normals; UV/textures; node/clip names; draw-call budget.
- Collider/visual aperture parity, world bounds, stair navigation, hero/logo screen clearance.
- Blender review renders: four corner views, centre-up ceiling and two opposed ceiling obliques; additional entrance/stair/reveal views.
- Production-camera captures after geometry, textures, lights and interactions report fully ready.

---

## 22. Quality test matrix and non-regression guarantees

| Test ID | Scenario | Acceptance |
|---|---|---|
| TA-01 | Fresh cold load | App shell and essential assets load or show actionable error |
| TA-02 | Street start | Avatar spawns grounded, camera usable |
| TA-03 | Enter bookstore | Door and collision match, no invisible blocker |
| TA-04 | Bookshop orbit and shelf aisles | No prolonged camera clipping or player snag |
| TA-05 | Activate hidden book | One valid state transition from repeated E input |
| TA-06 | Shelf midway through animation | Blocker and visual opening aligned; not premature walk-through |
| TA-07 | Descend entire stair | No fall-through, softlock, visual root scale hack or camera wall pass |
| TA-08 | HQ reveal | HQ core loaded, scene readable, logo fully visible and unchanged |
| TA-09 | Explore zones | Collision usable; optional props can load safely |
| TA-10 | Walk entire route backwards | Return access exists; no passage traps |
| TA-11 | Low/Medium/High | Same geometry, door state and interact rules |
| TA-12 | Resize/window focus loss | Input, camera and fixed physics resume safely |
| TA-13 | Asset decoder or context error | Reproducible diagnostic and recovery UI |
| TA-14 | Logo audit | SHA/dimensions/source integrity correct |
| TA-15 | Character clipping and animation | Rig + capsule agreement across all traversal zones |
| TA-16 | Memory/profile | No unbounded growth across repeated HQ ↔ shop cycles |
| TA-17 | Accessibility motion/audio options | Reduced motion, pause, audio-off function |
| TA-18 | Production capture | Real browser camera/lighting/collision validated, not proxy art only |

### Test progression

- **Unit:** pure camera math, command guards, door transitions, coordinate conversions, manifest parser, quality preference schema.
- **Integration:** Rapier capsule against shop/secret door/stair; zone lifecycle with event bus; animation-to-velocity binding.
- **E2E:** automatic keyboard route plus selected manual perceptual QA for lighting/character appearance.
- **Performance:** run on approved hardware profiles, capturing worst-case HQ, staircase turn, door event and cold loads.

---

## 23. Skill workflow and handoff contracts

**Installed:** Build 3D Game Rooms. Adapt its `gameplay-room` process to multiple physically linked rooms rather than treating the whole site as one generic rectangular room.

### Function gate — before paid prop generation

For each subscene/room, require a `room-brief`, `props`, `room-layout`, `openings`, floor/reflected ceiling plan, elevation review, production camera and `milestone-reviews`. Validate player traffic lane, proposed symmetry/asymmetry, hero focus, and all door/window apertures. **Explicit product-owner approval.**

### Form gate — before GLB room export

Construct real thick shell and exact Boolean openings; position meshes with support/contact; verify the player/camera route; test geometry manifold, collision, wall/ceiling clearances, symmetry exceptions, scale, fixture mounting and provenance. Render required review suite and collect **explicit approval**.

### Runtime gate — before public deployment

Export LOD/texture tiers and fixtures; validate GLB hashes; boot the actual R3F world; ensure frame/collider/door/scene/lighting readiness; record browser captures and FPS; validate the **unaltered logo**; collect **explicit approval**.

**Skill templates:** room brief, prop manifest, room layout, opening schedule, milestone reviews and final report should be created at the implementation/art-production kickoff. `validate_room.py` must be run before crossing the applicable gate. No review warning or successful screenshot substitutes for explicit approval.

---

## 24. Architecture risks and mitigations

| Risk | Root cause | Decision / mitigation |
|---|---|---|
| Browser “AAA” promise exceeds hardware | Too many draw calls/effects/texture allocations | Profile hardware tiers; optimize quality by measured cost |
| Stairwell fails at realistic scale | Incoherent rise/landing/headroom | Full engineering plan, capsule/camera clearance gate before modeling |
| Camera goes through geometry | Follow boom without physics query | Camera obstacle sweep; tight-space safe behavior |
| Secret shelf looks open but blocks avatar | Render and collider have independent state | Unified door state machine with occupancy checks |
| Zone switch drops floor/player | Premature unload / duplicate physics worlds | Persistent physics world; essential-collider-ready precondition |
| Game speed varies with FPS | Render delta applied inconsistently | Stable physics tick; interpolation and timing QA |
| Rig motion slides or doubles position | Animator root motion fights kinematic body | In-place locomotion and single motion authority |
| Logo changes in optimization | Image re-encoding/cropping or UV cover | Canonical bytes, checksum and image-plane aspect check |
| Meshy cost runs away | Unapproved repeats / unresolved tasks | Skill spend gates, budget ceiling and no automatic retries |
| Git grows uncontrollably | Large `.blend` and high-res assets committed raw | Approved Git LFS/external source storage strategy |
| Neon overwhelms realism | Bloom/emissive saturation | Distinct lighting hierarchy and runtime visual acceptance |
| Overengineering | Backend/ECS/cross-platform architecture too early | Client-only P0 and incremental change control |

---

## 25. Implementation milestones and formal exit criteria

### Phase T0 — Architecture and evidence planning

**Output:** Approved PRD + World Design + Art Direction + Character Spec + this architecture, initial floor plan, asset manifests, package compatibility matrix, hardware benchmark list. **No coding until authorized.**

### Phase T1 — Engineering greybox

**Output:** Vite/R3F boot; one fixed Rapier world; a capsule/rigged proxy; movement and collision; camera follows/orbits; a geometrically plausible bookshop/secret opening/stair/HQ volume. **Pass:** traverse both directions and keep control.

### Phase T2 — Gameplay state integration

**Output:** interactions, secret shelf state machine, occupancy safety, loading/prefetch, UI prompts, error fallback. **Pass:** no duplicate events; world/physics/visual consistent.

### Phase T3 — Art production and runtime assets

**Output:** approved Blender scenes and hero character; valid GLBs, fixtures, PBR texture tiers, complete original logo display. **Pass:** Function + Form gates satisfied before runtime delivery.

### Phase T4 — Visual/audio polish and quality presets

**Output:** scene lighting, audio, optional cinematic camera, quality tiers, LOD/streaming memory refinement. **Pass:** visual shot review, route always usable.

### Phase T5 — Release validation

**Output:** actual desktop-browser QA captures, FPS/memory profiles, licensing audit, complete reverse route, smoke tests, production build. **Pass:** Runtime approval before deployment.

### Ordering principle

T1 movement/camera/stair proof is more valuable than completing high-detail meshes first; geometry and motion must validate the experience early. Major design deviations require explicit change review, not silent implementation choices.

---

## 26. Unresolved architecture decisions / approval checklist

Before moving into implementation, approve or resolve:

- [ ] Target desktop hardware classes and which browser versions count as supported.
- [ ] Dependency compatibility set (React/R3F/Drei/Three/Rapier) and pinned package manager.
- [ ] Precise floor-plan and headroom geometry for stair core.
- [ ] Camera near-wall fallback based on prototype.
- [ ] Character asset license and rig/animation source strategy.
- [ ] GLB/texture compression test devices and bundle constraints.
- [ ] Asset storage strategy for editable Blender projects / large binaries.
- [ ] Production error logging and whether any privacy-sensitive analytics are desired.
- [ ] Animation state-machine implementation and interaction command ownership.
- [ ] Any paid Meshy budget, per-asset consent, and price verification if used.
- [ ] Official approval of this technical architecture and downstream execution order.

Decisions from previous documents that remain protected: **DedDrop name; exact original logo; hidden bookstore → stairs → underground HQ; third-person playable avatar; true 3D environment; no initial multiplayer/combat.**

---

## 27. Source of truth, references and update policy

**Precedence:** explicit locked user decisions → approved Scope Revision V2 → approved Project Blueprint → approved PRD → approved `WORLD_DESIGN.md`, `ART_DIRECTION.md`, `CHARACTER_SPEC.md` → approved `TECH_ARCHITECTURE.md` → narrower integration and performance specifications → implementation.

Where sibling design docs disagree about a new numeric value, do not silently choose one. Raise a change request or validate the shared constraint in a documented 3D layout/prototype; the architectural dimensional proof governs physical feasibility after approval.

### Technical references (official)

- React Three Fiber documentation: https://r3f.docs.pmnd.rs/
- Drei package: https://github.com/pmndrs/drei
- Three.js GLTFLoader: https://threejs.org/docs/pages/GLTFLoader
- Three.js KTX2Loader: https://threejs.org/docs/pages/KTX2Loader.html
- Three.js DRACOLoader: https://threejs.org/docs/pages/DRACOLoader.html
- React Three Rapier docs: https://pmndrs.github.io/react-three-rapier/
- Rapier JS Character Controller: https://rapier.rs/docs/user_guides/javascript/character_controller/
- Vite static deployment: https://vite.dev/guide/static-deploy.html
- Blender official manual: https://docs.blender.org/manual/en/latest/
- glTF 2.0 specification: https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html
- Installed **Build 3D Game Rooms** skill: Function / Form / Runtime + gameplay-room rules. (Local skill is process authority; not an upstream public hyperlink.)

**Update rule:** bump version and record decisions whenever platform capabilities, plugin requirements or fundamental movement/world policies change. Avoid stale hard-coded package versions. Do not equate this design file with a tested implementation.

---

## 28. Definition of Done — Technical Architecture

This **document** is complete for review when it has:

- [x] Captured architectural intent, ownership boundaries and stack choices.
- [x] Specified physics controller, movement authority and animation relationship.
- [x] Specified third-person camera behavior including wall/obstacle collision.
- [x] Defined stateful, idempotent secret bookshelf interaction.
- [x] Defined persistent connected-zone loading without dropping colliders.
- [x] Documented GLB, materials, lights, asset provenance and quality modes.
- [x] Documented immutable logo preservation and checksum controls.
- [x] Proposed module/repository structure, test matrix and stage gates.
- [x] Separated already approved requirements from pending numerical decisions.
- [ ] Obtained explicit user approval of this artifact.
- [ ] Validated proposed architecture in a functioning browser prototype **after separate authorization**.

**Release definition of done** is separate and requires approved geometry, character, assets, end-to-end browser gameplay, performance, accessibility, licensing and runtime evidence.

**END — `TECH_ARCHITECTURE.md` v1.0 · Draft / Awaiting Review.**

## 29. V1.1 cross-artifact corrections

- **Geometry:** One persistent R3F/Rapier world now follows the under-bookstore basement topology. All scene/zone manifests and safe spawn anchors must be regenerated from approved WorldLayout; do not reuse `Z=28…47` anchors.
- **Mechanism authority:** Domain `SecretDoorState` advances `p` at fixed-step; mesh presentation and Rapier kinematic collider both consume it; physics clearance gates `OPEN`. Visual callbacks must **not** drive collision.
- **Performance:** Low/Medium/High frame targets remain candidates until actual scene/browser/hardware traces.
- **Governance:** Explicit user-locked decisions > Scope > PRD > Blueprint > domain specifications > production gate evidence > implementation.
