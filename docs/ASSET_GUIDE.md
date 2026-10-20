# ART CREATIVE — 3D ASSET PRODUCTION GUIDE
## DedDrop Underground Interactive Experience

| Metadata | Value |
|---|---|
| Document | `ASSET_GUIDE.md` |
| Version | **1.1 — Under-store spatial coordination** |
| Status | **DRAFT — Asset Strategy & Production Review** |
| Date | 20 October 2026 |
| Target repository | `Da-Rookie/Art-Creative` (private) |
| Product | Browser-native, AAA-inspired, third-person exploration |
| Production skill | **Build 3D Game Rooms** · `gameplay-room` family |
| Related specifications | Scope Revision V2, Blueprint, PRD v1.0, `WORLD_DESIGN.md`, `ART_DIRECTION.md`, `CHARACTER_SPEC.md`, `TECH_ARCHITECTURE.md`, `INTERACTION_SPEC.md` |

> **Approval boundary.** This document defines *how* assets should be specified, created, reviewed, exported and loaded. It does **not** approve any particular reference image, chargeable Meshy submission, model, floor plan, code change, upload or deployment. Every new numeric budget is **PROPOSED** until real-scene profiling. Previously locked requirements take precedence.

---

## 01 — Executive asset direction

The project is a **real traversable 3D world**, not a website with a 3D image or a decorative canvas. Every traversed room, doorway, staircase, floor and wall has authored geometry, correct scale, and appropriate collision. Production assets must serve a specific visual, navigational, or interaction purpose.

The three connected environments are:

1. **Surface World:** small urban street, believable heritage-green bookshop, warm timber interiors, densely varied books.
2. **Hidden Transition:** interactive sliding bookshelf, real architectural opening, service vestibule, physically traversable U-shaped stairs.
3. **DedDrop HQ:** industrial underground room; workstations, command centre, server banks, lounge, and the **exact supplied DedDrop image** on its main identity wall.

The approved player identity is the **DedDrop Operative**: original realistic hooded/masked cyber-streetwear humanoid, rigged and animated for third-person gameplay. Clothing quality matters most in the follow-camera rear and three-quarter views.

**Quality principle:** maximize *perceived realism per rendered millisecond*, not raw polygon count. Clean scale, silhouettes, materials, texture response, composition, structural plausibility, animation, contact and lighting matter more than indiscriminate geometry density.

### 01.1 Locked requirements

- All mission-critical architecture is physical 3D geometry and all required passages are real openings.
- The player can physically enter, descend, explore and return without teleportation.
- The secret shelf is a moving object with animation/collision synchronization, not a texture-only effect.
- DedDrop branding uses the user's original logo **unchanged**, including its entire rectangular background.
- The project uses Blender for authored production meshes and GLB/glTF for web runtime assets. Procedural geometry is preferred for walls, stairs and structural shells.
- The interactive world remains compatible with React Three Fiber, Three.js and Rapier.
- A review gate blocks the next stage if required evidence or approval is missing.

### 01.2 Status vocabulary

- **LOCKED:** established by explicit earlier decision; cannot be changed silently.
- **PROPOSED:** useful default; requires review and can change after testing.
- **P0:** required for the first complete playable journey.
- **P1:** important polish after core functionality.
- **P2:** enhancement/future work.
- **APPROVED:** has an explicit record for this specific asset/stage, not inferred from another approval.

---

## 02 — Asset taxonomy and ownership

| Class | Content | Preferred production method | Priority |
|---|---|---|---|
| Structural shell | Floors, walls, ceilings, beams, stairwell | **Procedural/architectural Blender** | P0 |
| Structural openings | Storefront doors/windows, hidden aperture, HQ entrance | **Blender Boolean + tested dimensions** | P0 |
| Hero functional prop | Secret sliding shelf, lever book, mechanical rails | **Custom modeling + animation and collider** | P0 |
| Player character | Hooded Operative, skeleton, outfit | **Original rigged hero asset** | P0 |
| Main environment hero | HQ command assembly and logo wall mounting | **Custom authored** | P0 |
| Modular shop furniture | Bookcase units, desks, display stands, stools | Blender + reused modular pieces | P0 |
| Repeated contents | Books, crates, cable loops, small hardware | Instanced reusable prop families | P0/P1 |
| Electronics | Monitors, server racks, keyboard, power panels | Modular Blender or licensed models | P0/P1 |
| Environment dressing | Posters, signs, utility boxes, wear decals | Authored materials and licensed art | P1 |
| Audio assets | Footsteps, mechanical slide, room tones | Original/appropriately licensed source | P1 |
| Cinematic VFX | Safe neon pulses, restrained screen effects | Runtime effects, not altered logo artwork | P1 |
| Secondary dressing | Extra screens, documents, cups, tools, furniture variants | Modular kitbash or optional AI 3D | P2 |

**Production-method choice** is based on function:

- **Procedural architecture** for predictable dimensions, wall thickness, room envelope, Boolean apertures and collider source.
- **Hand-authored hero items** for objects whose mechanism, rig, door path, animation pivot or camera-facing composition must be deterministic.
- **Licensable reusable props** for secondary realism when rights, scale and topology are good.
- **AI-generated mesh candidates** only for approved, isolated props when they reduce actual modeling time and pass the review gates.
- **Never AI-generate or rebuild the supplied logo.** It is an existing immutable art asset.

---

## 03 — World scale and coordinate contract

Author in **metres**. In the game runtime, **+Y is up**, X is lateral, +Z points inward from the street/bookshop frontage. The world origin is the bookstore threshold `(0, 0, 0)` as **proposed** in `WORLD_DESIGN.md`. Convert Blender axis/orientation consistently at export/import and validate once in a sample scene.

| Element | Proposed planning envelope | Source of truth |
|---|---|---|
| Bookshop | ~12 × 18 m; 3.6–4.2 m clear height | World Design, pending spatial approval |
| Service vestibule | Behind rear-right shelf; `Z≈18–20`, near `X=+2…+5.5` | World Design V1.1, proposed layout |
| Stair descent | **U-return 2×15 risers; proposed 5.20m drop**, rearward first flight and returning lower flight | World Design V1.1, **not** a validated buildable stair |
| Underground HQ | **Below bookshop**: X[-11,+11], Z[-1,18], floor Y=-5.20m, clear height 4.40m; central command underneath store | World Design V1.1 proposed blockout; needs Function Gate |
| Player | ~1.80 m standing height | Character Spec; pending rig calibration |
| Hidden shelf aperture | ~1.60 × 2.35 m clearance | World Design; explicitly constrained hidden entry |
| HQ main entry | ~2.40 × 2.50 m opening | World Design; pending opening review |

No mesh, collision geometry, animation root or imported prefab is allowed to use arbitrarily different units. **Do not scale the character to solve an architectural fitting problem.** Actual clearances must be measured with the live character capsule, rig silhouette and camera envelope.

### 03.1 Structural shell and opening standards

1. Walls, floors, ceilings and stairs must have physical thickness and consistent support.
2. Every door/window/secret aperture is documented in the opening schedule: ID, wall, type, size, position, threshold, backing/destination and collider rule.
3. Apply an **evaluated Boolean cut** through the wall before placing doorframe, trim, track or decoration. A black plane behind a bookshelf is not a functional passage.
4. Seal exterior boundaries; use purposeful surrounding geometry, not accidental world-background leaks.
5. Validate normals, overlapping surfaces, manifold expectations, thin slivers, wrong collision layers and bright-environment light leaks.
6. Source and runtime structural/collision meshes must align; dynamic shelf collider uses the authored animation coordinate frame.

Use the opening IDs defined in `WORLD_DESIGN.md`: `OP-EXT-01/02/03`, `OP-SEC-01`, `OP-STAIR-01`, `OP-HQ-01`. Do not silently rename their semantics.

---

## 04 — Proposed production asset inventory

The table lists **asset families**, not a promise of one unique mesh per line. Props marked `P0` must exist in a usable form for the vertical slice. Instance counts and final mesh budgets are determined after the approved floor plan.

### 04.1 Surface / street

| Asset ID (proposed) | Name | Function | Method | Tier |
|---|---|---|---|---|
| `ST-ARCH-001` | Bookshop structural facade | Believable exterior and entry | Procedural Blender | P0 |
| `ST-ARCH-002` | Street pavement and curb | Character spawn/navigation | Procedural Blender | P0 |
| `ST-ARCH-003` | Neighbor facade kit | Bounded urban context | Modular Blender | P0 |
| `ST-DOOR-001` | Main storefront entrance | Walkable doorway | Authored opening/door | P0 |
| `ST-GLASS-001` | Storefront display glazing | View inside from street | Glass/PBR meshes | P0 |
| `ST-SIGN-001` | Public bookshop signage | Ordinary bookstore identity | Authored original sign | P0 |
| `ST-PROP-001` | Street lights/bollard family | Context, grounded scale | Reusable kit | P1 |
| `ST-PROP-002` | Posters/planter/street clutter | Lived-in street | Reused limited kit | P1 |

**Bookshop name is TBD.** Do not put DedDrop branding on the public storefront.

### 04.2 Bookshop interior

| Asset ID | Name | Purpose | Method | Tier |
|---|---|---|---|---|
| `BK-SHELL-001` | Floors, walls and ceiling | Sealed traversable shell | Procedural Blender | P0 |
| `BK-FURN-001` | Modular tall bookcase | Readable architectural rhythm | Authored reusable kit | P0 |
| `BK-PROP-001` | Book family: standing, stacked, closed | Filling shelves without clones | Modular/instanced | P0 |
| `BK-FURN-002` | Cashier station | Shop identity | Custom/modular | P0 |
| `BK-FURN-003` | Reading desk and chair | Exploration zone | Custom/licensed | P0 |
| `BK-LIGHT-001` | Ceiling and table fixture kit | Warm practical lights | Blender + shared fixture manifest | P0 |
| `BK-PROP-002` | Vintage shop objects | Period/material storytelling | Modular/optional licensed | P1 |
| `BK-HERO-001` | Rear hidden-book prop | Story trigger (inspect) | Custom, animation anchor | **P0** |
| `BK-HERO-002` | Entire sliding bookshelf assembly | Opens passage | Custom mechanism + collider | **P0** |
| `BK-HERO-003` | Guide track/drive detail | Explains movement physically | Authored functional kit | **P0** |

### 04.3 Hidden passage and stairs

| Asset ID | Name | Purpose | Method | Tier |
|---|---|---|---|---|
| `PS-SHELL-001` | Vestibule structural shell | Real tunnel depth | Procedural Blender | P0 |
| `PS-STAIR-001` | Two-flight stair and landing | Traversal up/down | Engineered Blender geometry | **P0** |
| `PS-RAIL-001` | Guard and handrail | Credible traversal | Authored architectural | P0 |
| `PS-LIGHT-001` | Utility wall/ceiling lights | Progressive color transition | Authored fixtures | P0 |
| `PS-UTIL-001` | Surface conduit and cable trays | Architectural transition | Modular | P1 |
| `PS-DOOR-001` | HQ threshold and trim | Legible destination | Opening/structural | P0 |
| `PS-DETAIL-001` | Grates, pipes, industrial wear | Underground realism | Decal/modular | P1 |

### 04.4 DedDrop Headquarters

| Asset ID | Name | Purpose | Method | Tier |
|---|---|---|---|---|
| `HQ-SHELL-001` | Concrete floor/walls/ceiling | Room integrity | Procedural Blender | **P0** |
| `HQ-ARCH-001` | Structural beams/columns | Scale and depth | Authored Blender | P0 |
| `HQ-HERO-001` | Central command station | Visual focal gameplay destination | Custom hero | **P0** |
| `HQ-FURN-001` | Hacker desk/chair kit | Workstation zone | Reusable variations | P0 |
| `HQ-TECH-001` | Screen/display kit | Ambient and optional interactive outputs | Modular with screen surface | P0 |
| `HQ-TECH-002` | Server rack and power module | Server corner | Modular/instanced | P0 |
| `HQ-TECH-003` | Cables/ducts/trays | Visual continuity | Procedural curves/kit | P0/P1 |
| `HQ-LIGHT-001` | Cyan/magenta and neutral practical fixtures | HQ illumination | Shared fixture manifest | **P0** |
| `HQ-BRAND-001` | Primary original-logo display plane + physical surround | DedDrop identity anchor | **Exact immutable source artwork** | **P0** |
| `HQ-FURN-002` | Sofa and lounge objects | Humanizes HQ | Authored/licensed | P1 |
| `HQ-PROP-001` | Tools, crates, spare hardware | Environment narrative | Modular/instance | P1 |
| `HQ-DECAL-001` | Original secondary graffiti/poster family | Richness beyond logo | Custom original art | P1 |
| `HQ-UX-001` | Fictional command-screen artwork | Non-intrusive diegetic interface | Authored 2D screen texture/UI | P1 |

### 04.5 Character and motion

| Asset ID | Name | Required outputs | Tier |
|---|---|---|---|
| `CH-HERO-001` | DedDrop Operative mesh | Blender source, rig, skinning, PBR and GLB | **P0** |
| `CH-ANIM-001` | Locomotion base | Idle, walk, run, turn/start/stop or equivalents | **P0** |
| `CH-ANIM-002` | Stair locomotion | Credible stair-up/down behaviors | **P0** |
| `CH-ANIM-003` | Hand/book activation | Reach/inspect animation | P1 |
| `CH-RIG-001` | Gameplay skeleton | Consistent humanoid joint map and retarget report | **P0** |
| `CH-LOD-001` | Optional lower-detail rig/mesh | Quality/memory variants after profiling | P1/P2 |

---

## 05 — Asset production decision tree

**Step A: Is it structural architecture?** Build it from approved floor/wall/ceiling plans in Blender; add real openings, collision and thickness.

**Step B: Does it have a critical interaction, movement pivot or rig?** Custom-model/rig it with exact anchors and named transforms. The sliding shelf and player are not casual generated decorations.

**Step C: Will the object be instanced many times?** Make a small authored prop family with scale/material variations; optimize repeated draw calls and geometry/material reuse.

**Step D: Is an existing licensed asset objectively faster?** Check licensing, polygon topology, UVs, style, unit scale, animation rig, file formats, and source provenance before selection.

**Step E: Could a generated asset help?** Only for **approved isolated candidates**. Design the item, image reference and rejection criteria first; review funding/rights before using Meshy or another paid provider.

**Rejection reasons:** wrong silhouette, unmountable support, fused neighboring objects, missing back geometry, insufficient depth, impossible hinge/track, unreadable hero composition, unusable UVs, irreparable topology, or inconsistent material style.

**Do not fill a poorly planned space with random AI assets.** Composition, navigation, support and function come first.

---

## 06 — Skill pipeline: Build 3D Game Rooms

This project follows the installed **Build 3D Game Rooms** skill as a production contract using its **`gameplay-room` adapter**. Every room gets a portable evidence package, with explicit human approval for each gate.

### 06.1 Evidence package per room

```text
production/rooms/
  bookshop/
    room-brief.json
    props.json
    room-layout.json
    openings.json
    plan-metadata.json
    milestone-reviews.json
    final-report.json
    images/
    meshes/
    masks/
    plans/
    renders/
    runtime/
  passage/
    ...same evidence structure...
  deddrop-hq/
    ...same evidence structure...
```

The shape above is **proposed**, not an existing repository directory. Actual paths must be confirmed against the repo before implementation.

### 06.2 Function gate — planning and approval

For each room:

1. Fill `room-brief.json`: purpose, world bounds, runtime surface, hero, circulation, camera and provisional budget.
2. Define symmetry/asymmetry and exceptions. Bookshop and HQ can be **asymmetrical**, but repeated props and architectural bays still follow intentional layout rhythm.
3. Author black-and-white engineering floor and reflected-ceiling plans derived from actual planned geometry, not generic rectangles; include entrance apron, signs, props, openings, route, hazards and camera positions.
4. Create wall elevations and an explicit opening schedule; record every Boolean cutter.
5. Trace opening masks and create a contact sheet for review.
6. Fill `props.json` with dimensions, attachment face, semantic front, purpose, reuse/hero class, target polygons and objective rejection criteria.
7. Approve the layout and isolated asset reference images **explicitly**.
8. Run skill `validate_room.py --gate function` before proceeding.

**Blocking rule:** No paid generation, final composition or authoring gate bypass if Function fails.

### 06.3 Asset-generation gate

- Generate **one isolated prop per reference image** with entire object visible, neutral three-quarter perspective, construction depth and supports, even studio lighting, simple/transparent background; avoid room scenes, people, writing, watermark, floating parts and fused props.
- Save approved reference image, generator/model, prompt, date, object ID and reviewer decision.
- Keep a dated spending approval and current verified pricing in the manifest.
- Do not silently replace a denied candidate with a different image, model or tool.

### 06.4 Form gate — Blender composition

- Generate accurate, thick shell surfaces from `room-layout.json`, and apply real wall Booleans **before decorative surrounds**.
- Import accepted GLBs, normalize scale, attach to declared support, orient front axes, place reusable instances and add the production camera.
- Validate shell closure, manifold expectations, intersections, prop contacts, support alignment, doorway clearance, navigation, visual hierarchy, screen-space clearance, ceiling fixtures and original asset provenance.
- Render four room-corner reviews (120° camera coverage per corner), centre-up ceiling, two opposed ceiling obliques, floor plan, entrances, mechanism clearance and production-camera hero.
- Run `validate_room.py --gate form` and obtain explicit approval before exporting as production-ready runtime tiers.

### 06.5 Runtime gate — playable browser verification

- Export GLB and chosen texture tiers; bake static light from the fixture manifest that runtime uses.
- Validate topology, hashes, material maps, lightmap receivers, LOD swaps, collider manifests and file transfer readiness.
- Inspect the **loaded real game browser** only after geometry/textures/lighting/environment/interaction are actually ready.
- Audit with real production camera and third-person character; Blender/proxy screenshots are not authoritative for runtime fit.
- Run `validate_room.py --gate runtime`; record explicit approval before deployment.

### 06.6 After-delivery lessons

Record observed failures and fixes in a postmortem. Proposed skill lessons remain **pending** until explicitly approved; never edit an installed skill's durable lessons directly as though accepted.

---

## 07 — Meshy Image-to-3D safeguards (optional; no work authorised)

Meshy is an **optional third-party paid asset-generation service**, not the core engine and not required for the first blockout. Its output is treated as an untrusted candidate mesh until Blender and runtime validation.

### 07.1 Skill-pinned generation settings

If Meshy is explicitly chosen for an approved prop, the installed skill specifies:

```json
{
  "model_type": "standard",
  "ai_model": "meshy-5",
  "should_texture": true,
  "enable_pbr": true,
  "texture_resolution": "2k",
  "should_remesh": true,
  "topology": "triangle",
  "target_formats": ["glb"]
}
```

The per-prop polygon target and (if used) `texture_prompt` belong in `props.json`. Target polygons are approximate, never assume exact generated counts.

### 07.2 Required before any submission

- Approved asset function, dimensions and isolated input image.
- Confirmation that the reference image and parameters **will leave the environment** and be processed by Meshy.
- **Current official pricing** rechecked at `https://docs.meshy.ai/en/api/pricing`, with UTC verification time, planned per-task estimate and room-level hard credit ceiling recorded.
- The user explicitly authorizes paid consumption, and the command requires `--confirm-spend` or equivalent per submission.
- `MESHY_API_KEY` exists **only** in the execution environment; do not request or expose the secret in chat, project files, prompts, logs or manifests.
- Track an immutable attempt placeholder before submission; store returned task ID atomically and resume/poll the existing task rather than resubmitting.
- Use returned `consumed_credits`, not estimates, for spend accounting.

**Retry limit:** at most **two charged attempts per asset**; retry only after an objective rejection reason. An unresolved submission blocks retry. After two charged rejections, repair in Blender or redesign; no third charged attempt for that asset.

**No current spend estimate is asserted by this document.** The skill template includes example defaults, but real pricing is mutable and must be rechecked at execution time.

### 07.3 Acceptance and import

Review front, back, left, right, UVs, material maps, supports, intended opening/mechanism behavior, topology, scaling and silhouette. Record final GLB hash, accepted file path, attempt ID, credits consumed, provider/licence and approval. Import accepted asset into Blender, repair any remaining manageable defects, normalize it and revalidate.

---

## 08 — Modeling, UV, texture and material standards

### 08.1 Geometry

- Continuous real shell with thickness and purposeful seams. No floating structural sections.
- Mesh faces have consistent normals and appropriate manifold conditions for the mesh purpose.
- Avoid visible Boolean artifacts, excessive coplanarity, z-fighting, inverted polygons, unnecessary hidden geometry and paper-thin architecture.
- Fillet or bevel important hero edges enough for specular highlights, but don't add massive bevel segments where normal maps suffice.
- Hard-surface pivot/origin correctly placed for opening doors, shelf translation and moving props.
- Export the expected transforms without runtime emergency rotations/scaling applied separately to each object.

### 08.2 UVs and texel density

- Use non-overlapping UVs for unique baked maps; overlapping/tiling UVs are acceptable **only where deliberately compatible** with the materials/lightmap pipeline.
- Allocate texel density by proximity and cinematic importance; do not give a distant poster more pixels than the protagonist.
- Texture seams should be placed away from prominent sightlines, with correct padding and mip-safe borders.
- Prefer tileable surfaces/trim sheets/atlases for books, brick, timber, pipes, concrete and modular server banks.
- Lightmap UV set should be explicitly tracked and tested for overlap, padding and runtime compatibility.

### 08.3 PBR map policy

| Map | Encoding | Usage |
|---|---|---|
| Base color / albedo | sRGB | Reflectance/color, not painted-in dramatic shadows |
| Normal | Linear/non-color | Surface detail, correct tangent space |
| Roughness | Linear/non-color | Micro-surface variation; prevent uniform plastic look |
| Metallic | Linear/non-color | 0 for dielectrics, 1 for true metallic regions where appropriate |
| Occlusion | Linear/non-color | Subtle local occlusion where correctly authored |
| Emissive | Correct engine color-space treatment | Monitors and practical fixtures, restrained luminance |
| Lightmap | Runtime-specific linear-space handling | Static lighting when baked |

- GLB materials should use glTF-compatible physically based shading; verify rendered output in the actual R3F runtime, not only Blender.
- Fabric, paper, wood, brass, glass, plastic, steel, stained concrete and screen surfaces require **material separation**, not one dark glossy shader.
- Avoid over-bright emission, unrealistic metalness, and heavy environmental bloom that destroys form.
- Glass transparency/refraction requires browser and ordering/performance tests; do not substitute opaque cardboard windows.

### 08.4 PROPOSED texture resolutions by class

| Asset class | Starting reference | Notes |
|---|---|---|
| Main architectural tiling set | 1K–2K maps | Reuse and tile; profile memory cost |
| Large hero details and close interaction props | Up to 2K maps | 4K requires benchmark and explicit reason |
| Repeated books/small electronics | 512–1024px/atlas | Prefer atlases and material reuse |
| Character hero outfit | 1K–2K atlas/material set | Tune after close/rear camera capture |
| Tiny distant props | 256–512px | Mipmaps and acceptable distance |
| **Original DedDrop logo** | **Keep original JPEG exactly 1536 × 858** | Never resample/source-rewrite; renderer filtering is allowed |

These are **planning ranges**, not an approved VRAM or download budget.

### 08.5 Contact and orientation

- Floor props rest on their supports with controlled **0–5 mm contact inset**; never float.
- Wall props touch the wall or show a bracket/fixture; their semantic front faces into the room.
- Ceiling-mounted appliqués align their broad face to the visible underside; their shortest depth axis follows the local ceiling normal. Pendants require credible chains/stems/brackets.
- Every asset manifest records **attachment face**, front axis, dimensions and placement. Reject tilted/floating/wrong-face imports.
- Camera-visible silhouette and screen-space collisions must be checked in addition to world-space BVH intersections.

---

## 09 — Character pipeline and animation contract

`CHARACTER_SPEC.md` is authoritative for identity and locomotion. The character is a **hero gameplay asset**, not a Meshy one-click substitute without rig testing.

### 09.1 Character build sequence

1. Approve front, side, back and three-quarter costume and mask concept; the original character must not mimic another franchise's recognisable costume.
2. Model body and separately maintainable hoodie, mask, cargo trousers, gloves and sneakers; verify silhouette from actual third-person view.
3. Build humanoid skeleton and weight-paint stress zones; retarget existing clips only with explicit mapping of source licence, rest pose, bone names and root direction.
4. Produce animations: idle, walk, run, turning, transition, stair ascent/descent; interaction-reach is P1.
5. Export skinned GLB; test clips in Three.js with the exact controller and capsule, not only in Blender.
6. Evaluate deformations at shoulder/hood, elbow, hip, knee, ankle and mask/face; adjust outfit intersections.
7. Benchmark skinning performance and material count; optimize only after correct animation.

**PROPOSED character height:** ~1.80 m. Physically represented by a separate controller capsule; animation visuals do not independently move the physics root twice. Use in-place movement as proposed in `CHARACTER_SPEC.md` until validated otherwise.

### 09.2 Animation and pivot requirements

- Clip names stable (`idle_base`, `walk_forward`, `run_forward`, turn and stair equivalents).
- Rest pose, scale, model-forward axis and root origin documented in a character manifest.
- Foot-ground contact tested on wood floors, concrete stairs and ramps/landings.
- No broken skin, weird snap turns, overlong motion loops or hand gestures intersecting the trigger shelf.
- Player rendering and collision remain independent yet synchronized at the runtime frame level.

---

## 10 — Hero sliding bookshelf: functional 3D asset contract

This is the highest-risk single environment asset. Treat it as a **mechanical assembly**, not an ordinary bookcase mesh.

### 10.1 Functional pieces

| Part | Stable semantic requirement |
|---|---|
| Structural wall aperture | `OP-SEC-01` — actual Boolean-cut opening |
| Shelf mesh group | Moves as one authored assembly with its books |
| Interaction book | `shop.hidden_book_01` — owns click/inspect anchor, not world state |
| Animated object | `shop.secret_bookshelf_01` — receives authoritative transform progress |
| Shelf blocker collider | `shop.shelf_collider_01` — mirrors animation-safe sweep |
| Track/roller/support | Explains sideward shelf motion, no floating mechanics |
| Backing vestibule | Real space and depth visible after opening |
| Preload dependency | Passage critical shell, stair collider, lights |

### 10.2 Assembly requirements

- Author a coherent origin, slide axis, start/end positions and collision proxy in Blender.
- Shelf must clear **the entire player and camera route** before `open` grants traversal.
- Sideways sweep must not hit adjacent furniture, walls, lighting fixtures or player.
- Decorative book piles must move with the shelf; no remaining static books floating in midair.
- Do not separate door animation and collider with independent timeouts; they consume a shared progress/state model.
- On failure, player must remain on safe collision, not fall into an unloaded area.
- The stair route behind the opening must be genuinely walkable and bidirectional.

### 10.3 Review evidence

Request screenshots/contact sheets of `closed`, `25%`, `50%`, `75%`, and `open` progress, **plus** collider overlay, cut-wall validation, foot-level threshold and live camera passage video. Approve with the playable runtime, not merely a convincing animation render.

---

## 11 — DedDrop logo: immutable original asset (LOCKED)

**Source image supplied by the user:** `1792451569913.jpeg`.

| Invariant | Verified source value |
|---|---|
| Dimensions | **1536 × 858 pixels** |
| Format | **JPEG** |
| SHA-256 | `b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f` |
| Proposed repository path | `public/assets/brand/deddrop/deddrop-logo-original.jpeg` |

**Do not alter any source pixel or byte.** No crop, transparency removal, background replacement, recolour, silhouette simplification, letter replacement, vector tracing, AI redraw, generative upscaling or stretched aspect ratio. The **whole rectangular composition**, including the black graphic background, is part of the approved artwork.

### Approved display strategy

1. Copy the exact uploaded bytes into the canonical path **only after the user authorizes repository changes**.
2. Verify SHA-256 is identical before/after copy and during CI.
3. Mount an unmodified full-image texture on a properly proportioned plane, board, wall frame or electronic screen.
4. The default shader should show the image faithfully; use ambient lighting/physical external signage fixtures to frame it. Avoid color-changing material tints applied to the logo map.
5. Image-plane size must preserve `1536:858` ratio; padding/letterboxing is acceptable if the **image itself stays intact**.
6. Normal camera distance, GPU texture filtering and standard display scaling are not source modification; never create a modified canonical asset to satisfy a layout.
7. Show the original art in the HQ identity hero view and, if reused, on in-world monitor/screens and UI without distorting its composition.
8. Verify commercial/public usage rights independently; file provenance does not by itself prove trademark ownership.

**Important distinction:** New graffiti, generic cyber motifs and fictional terminal art may be authored separately, but must not be presented as a redesigned DedDrop logo.

---

## 12 — Lighting fixtures, environment maps and baking

### 12.1 Shared fixture manifest

Every baked light, runtime light or practical fixture should have a common logical ID and authored position/orientation. Proposed groups:

- `light.street.daylight`
- `light.bookshop.warm_practical_*`
- `light.passage.transition_*`
- `light.hq.neutral_fill_*`
- `light.hq.cyan_accent_*`
- `light.hq.magenta_accent_*`
- `light.hq.screen_emissive_*`

Maintain a single fixture manifest driving **Blender lighting preview, bake authoring and runtime configuration**. Do not light the world twice with mismatched lamps and unrelated sources.

### 12.2 Environment and reflections

Use approved authored environment sources where beneficial. If an equirectangular environment is assigned to a room, record a stable room-to-environment identity and review environmental directions (front/right/back/left/up/down). Reflections need plausible context; no generic black void visible through unintended openings.

### 12.3 Lighting quality constraints

- Preserve contrast between warm shop and cold HQ without making door/stair routes unreadably dark.
- Clear hierarchy around the HQ logo: lit externally without modifying logo pixels.
- Select dynamic shadows only for relevant character and hero objects; static lighting can be baked.
- Bright neon should enhance form, not obliterate roughness, texture depth or color variation.
- `Low/Medium/High` can change fixture cost and shadows, **never actual passages or asset ownership**.

---

## 13 — Export: editable source → GLB → browser

### 13.1 Standard progression

```text
Room brief + approved layout
    ↓
Blender shell / Boolean openings / approved custom props
    ↓
UV, materials, rig/animation, collision metadata
    ↓
Geometry, support, interaction and camera review
    ↓
Signed-off editable .blend source
    ↓
GLB/glTF export per zone/asset
    ↓
Compression / texture tier authoring / hash inventory
    ↓
R3F/Three.js loader + asset manifest
    ↓
Rapier collider / animation / interaction integration
    ↓
Real-browser runtime screenshots + QA + performance metrics
```

### 13.2 Export requirements

- Define real scale, stable node names, baked/consistent transforms, object root and correct axis orientation.
- Remove editor-only helper lights/cameras/markers unless explicitly needed at runtime as metadata.
- Export animation clips for relevant assets; keep stable animation names and logical object IDs.
- Preserve glTF-compatible PBR properties, UVs and tangents where needed.
- Validate material mapping and alpha/refraction in real WebGL; do not assume Blender shading parity.
- Compression candidates: Draco or meshopt for geometry (chosen per loader and benchmark), KTX2/Basis for textures when supported.
- Validate texture color-space and quality after compression; **do not re-encode the canonical logo source** as a modified production file. If renderer compression is required, seek explicit user approval for a separate derivative, leaving canonical source untouched.
- Maintain a documented fallback path if a browser cannot decode a compressed asset.
- Export logical zones separately where that supports streaming but preserve one continuous world-coordinate system.

### 13.3 Asset readiness levels

`NOT_REQUESTED → PREFETCHING → ESSENTIAL_READY → FULLY_RENDERED`.

**ESSENTIAL_READY** must include structural collision/floor/stairs, active door colliders, player movement and critical interactions. Secondary posters and tiny props may load later; never expose an opening into missing collision or a traversable black void.

---

## 14 — Collision models, bounding volumes and asset metadata

Each asset must explicitly say whether it is:

- `structural_static` (bookshop/HQ floors, walls, stair supports)
- `mechanical_kinematic` (moving bookshelf/door)
- `interactable_sensor` (book prompt, monitor, identity wall)
- `decor_nonblocking` (papers, small wires, wall grime)
- `physical_prop` (substantial furniture with collider)
- `character_visual_only` (skinned model; separate authoritative physics capsule)

Use simplified collider proxies when detailed mesh colliders would waste CPU or snag the avatar. Structural colliders must match actual intended boundaries; never allow a simplified collider to cover the secret opening after the shelf is visibly open.

**World-space BVH / overlap checks:** props, walls, stairs, opening sweeps, camera boom and hero focal reserve. **Screen-space checks:** production-camera tangencies, occlusion and readability of the logo and interaction target.

### 14.1 Suggested manifest schema (example only)

```json
{
  "id": "BK-HERO-002",
  "name": "Sliding Bookshelf Assembly",
  "zone": "bookshop",
  "priority": "P0",
  "purpose": "Conceal and reveal OP-SEC-01",
  "sourceType": "custom_blender",
  "sourcePath": "production/source/bookshop/secret_bookshelf.blend",
  "runtimePath": "public/assets/world/bookshop/secret_bookshelf.glb",
  "units": "meters",
  "dimensionsMeters": [2.2, 2.5, 0.5],
  "dimensionsStatus": "PROPOSED",
  "frontAxis": "+Z",
  "attachmentFace": "base",
  "motion": "slide_local_x",
  "interactions": ["shop.hidden_book_01", "shop.secret_bookshelf_01"],
  "openingId": "OP-SEC-01",
  "collisionClass": "mechanical_kinematic",
  "lodClass": "hero",
  "textureTier": "hero",
  "licence": "original",
  "provenance": "pending_artist_review",
  "sourceSha256": null,
  "runtimeSha256": null,
  "approvals": {"function": "pending", "form": "pending", "runtime": "pending"}
}
```

The dimension array above is **illustrative only**. The approved layout and required opening clearance must determine actual mechanical dimensions. Never use example numeric values as hidden, locked implementation requirements.

---

## 15 — Naming and source directory strategy

### 15.1 Naming policy

- Asset family IDs: `ST-...`, `BK-...`, `PS-...`, `HQ-...`, `CH-...`.
- Scene nodes: clear semantic names, e.g. `BK_secretShelf_visual`, `BK_secretShelf_collider`, `HQ_logo_panel`.
- Runtime interaction IDs **must stay identical** to `INTERACTION_SPEC.md`, e.g. `shop.hidden_book_01`, `shop.secret_bookshelf_01`, `hq.identity_wall`.
- Opening IDs **must stay identical** to `WORLD_DESIGN.md`.
- Prefer lowercase ASCII, underscores/hyphens, stable extensions, version metadata in manifest instead of arbitrary final-final filenames.
- Do not rely on Blender-generated `Cube.001` or action names in production contracts.

### 15.2 Proposed repository layout (NOT CREATED)

```text
Art-Creative/
  docs/
    PRD.md
    BLUEPRINT.md
    WORLD_DESIGN.md
    ART_DIRECTION.md
    CHARACTER_SPEC.md
    TECH_ARCHITECTURE.md
    INTERACTION_SPEC.md
    ASSET_GUIDE.md
    PERFORMANCE_BUDGET.md        # planned next
  production/
    rooms/
      bookshop/...
      passage/...
      deddrop-hq/...
    source/
      architecture/...
      environment/...
      characters/...
      fixtures/...
    manifests/
      asset-inventory.json
      asset-rights.json
      fixtures.json
  public/
    assets/
      brand/deddrop/deddrop-logo-original.jpeg
      world/bookshop/...
      world/passage/...
      world/hq/...
      characters/deddrop-operative/...
      audio/...
  src/
    game/
      world/...
      character/...
      interactions/...
      assets/...
```

**Large binary policy:** use Git LFS or versioned object storage where appropriate, after checking actual build/deployment and repository constraints. Editable Blender files, generated reference images and production renders should not automatically be shipped to end-user browsers. Production packaging lists only approved runtime assets and required metadata.

### 15.3 Canonical versus derived assets

- `source` / `.blend` files are editable master geometry.
- `runtime` / `.glb` files are deterministic exports with checksum provenance.
- Original DedDrop JPEG is the **immutable canonical brand source**, not a generated derived texture.
- Promotional screenshots/brand mockups never overwrite canonical source files.

---

## 16 — Provisional optimization plan (not approved hard budgets)

### 16.1 Asset cost classes

| Class | Polygon policy | Materials and textures | Runtime guidance |
|---|---|---|---|
| Structural large pieces | Simple supporting topology; visible silhouette first | Tileable/trim-sheet materials | Batch by zone, keep collider separate |
| Hero interaction object | Detail at actual close inspection distance | Limited purposeful PBR material set | Rig/pivot/collider correctness outweighs raw density |
| Repeated small props | Aggressive mesh and material reuse | Atlases/instances | Books and cables should not create thousands of draw calls |
| Character skinned mesh | Profiled after first realistic model | Few skinned materials, compressed maps | Avoid heavy real-time cloth or excessive accessory bones |
| Screens/emission | Simple planes/meshes with purposeful detail | Reused emissive/UI patterns | Limit unique material/texture updates per frame |
| Full logo asset | Whole unaltered original JPEG | No image reconstruction | Preserve ratio/hash; no derived copy without approval |

The asset inventory must eventually include measured counts for geometry triangles, materials, draw calls, GPU texture usage and initial transfer size. Real browser profiling sets numeric caps in `PERFORMANCE_BUDGET.md`.

### 16.2 Browser quality presets

- **Low:** lighter textures and shadows, reduced postprocessing, restrained particles; gameplay geometry and collision unchanged.
- **Medium:** balance fidelity and frame time.
- **High:** stronger materials, selected higher textures and effects where hardware allows.

High is a target **visual grade**, not a commitment to Unreal Engine/Nanite-level rendering in a browser. Never promise 60 FPS on unspecified devices.

### 16.3 Streaming boundaries

At app start, only surface-critical gameplay assets need to be ready. Prefetch passage before secret-door interaction, prefetch HQ as player approaches. Keep shared geometry/texture caches versioned to avoid duplicate downloads or premature disposal; unload only when safe and no nearby traversal is possible. Physics simulation must not require heavyweight cosmetic assets to become ready.

---

## 17 — Source provenance, licences, security and quality history

Every asset needs a rights/provenance record:

| Field | Requirement |
|---|---|
| `sourceType` | original / licensed / generated / procedural |
| `creatorProvider` | creator name or supplier/generator |
| `sourceUri` | link/receipt/version or local authored source reference |
| `licence` | applicable commercial/public-use permissions and attribution requirements |
| `approvedReference` | exact approved image/asset review ID |
| `sourceHash` / `runtimeHash` | SHA-256 before/after reproducible export |
| `transformHistory` | changes, repairs, versions and author |
| `cost` | verified per-task spend only if a paid tool is used |
| `approvalRecord` | function, form and runtime approval status |

Do not commit API keys, authentication tokens, generated paid-service secrets or private credentials. Check licence/terms for AI output or asset-store items. Source authenticity and an image in chat **do not automatically establish commercial redistribution rights**.

### 17.1 Reject / repair / approve protocol

1. Compare with purpose, reference, scale and construction.
2. Reject only with an objective reason and evidence, not vague taste alone.
3. Determine if repair is possible in Blender with preserved function.
4. Update source/version/manifest and re-run affected geometry, material, interaction and performance checks.
5. Require explicit approval for replacement hero/brand assets or changed mechanical architecture.
6. Preserve earlier attempts and review history; do not hide failed iterations.

---

## 18 — QA matrix and definition of production-ready

| ID | Test | Expected result |
|---|---|---|
| AST-001 | Room bounds, wall thickness and shell seams | Coherent sealed physical environment |
| AST-002 | Entrance/secret/HQ Boolean openings | Real aperture and legible destination |
| AST-003 | Exterior windows | Actual glass/reveal and plausible view |
| AST-004 | Asset prop contact | No floating/falling-through props, correct mounting |
| AST-005 | Scene symmetry/asymmetry | Matches approved layout; deliberate exceptions recorded |
| AST-006 | Player-height scale | Believable 1.8 m human vs architectural space |
| AST-007 | Shelf closed/open animation | Real mechanism, no shelf/prop intersection |
| AST-008 | Shelf movement collider | Sync with authoritative state and player clearance |
| AST-009 | Stair down/up | No clipping, softlock, foot/camera failure |
| AST-010 | Front/back/side inspection of generated meshes | No missing surfaces or wrong support |
| AST-011 | UV/normal/roughness/metal maps | Correct color spaces and realistic material separation |
| AST-012 | Character rig, weights and clips | Clean walk, run, turns, stairs and rest pose |
| AST-013 | Hero composition from real game camera | Bookshop and HQ focal elements readable |
| AST-014 | Ceiling/fixture inspection | Attachment clear in centre-up and oblique views |
| AST-015 | BVH and screen-space clearance | No prop clipping or visual focal tangencies |
| AST-016 | GLB export/reimport | Stable dimensions, transforms, pivots, materials and animation |
| AST-017 | Asset provenance and licence | Every shipped external asset traceable |
| AST-018 | Original logo source hash | Exact SHA-256 preserved |
| AST-019 | Original logo scene use | No crop, distortion, recolour or redesign |
| AST-020 | Graphics quality changes | No geometry/collision/interaction divergence |
| AST-021 | Asset preloading and zone streaming | No exposed empty floor, invisible passage or loading softlock |
| AST-022 | Real runtime capture | Loads materials/lights/assets and passes visual review |
| AST-023 | FPS, draw calls, RAM/VRAM and payload | Measured and compared with approved budget |
| AST-024 | Return route | Player can traverse HQ → bookstore → street |
| AST-025 | Audio asset provenance | Proper rights and no gameplay dependence on autoplay |

### 18.1 Required deliverable evidence

- Approved grayscale orthographic room layouts, reflected-ceiling plans, elevations, opening contact sheets.
- Approved isolated prop reference/contact sheets with prompts/provenance.
- Blender authoring source and geometry/attachment/Boolean review reports.
- Hero object and character turnaround views, rig animation QA.
- Render review suite: four corners, centre-up, two ceiling obliques, hero view, entrance/stair case.
- Runtime GLB+texture tiers, checksums, shared fixture manifest.
- Actual browser screenshots and end-to-end third-person traversal video.
- Per-zone performance measures, quality preset comparisons, licensing and approval records.

A room **cannot** claim Form or Runtime approval merely because an attractive render looks finished.

---

## 19 — Asset acceptance gates and sign-off contract

| Gate | Must exist before approval | Approval effect |
|---|---|---|
| **Function** | Brief, physical plan, opening schedule/masks, hero composition, candidate references, costs, route and camera envelope | Authorizes selected asset generation and structural build next stage only |
| **Form** | Accepted full 3D shells, colliders, support/orientation audit, real mechanism, Blender reviews, verified character geometry | Authorizes production export and runtime work |
| **Runtime** | Loaded browser captures, working interaction, player navigation/return, original logo verification, measured performance | Authorizes release consideration/deployment |

All three gates begin **PENDING** in this document. A document being drafted or the user saying “continue to the next artifact” is **not** a blanket approval of paid generation, runtime delivery or public deployment.

---

## 20 — Production order and dependencies

**Stage 0 — Approval and planning:** resolve bookshop storefront name, exact structural dimensions, sliding-shelf travel, HQ hero sightline, character concept, target hardware, and licence questions. Freeze asset inventory v1 and hard budget after function review.

**Stage 1 — Spatial greybox:** construct full storefront → shelves → secret aperture → stairs → HQ connected shell with correct measured collision. Validate third-person route before detail modeling.

**Stage 2 — Critical hero assets:** build rigid sliding shelf, trigger book, branded HQ display frame and first rigged character; verify mechanics and appearance with actual camera.

**Stage 3 — Material/content pass:** warm bookshop modular furniture and books; industrial HQ technology/furniture; physically plausible fixtures and surfaces.

**Stage 4 — Cinematic environment polish:** baked/static light, restrained dynamic highlights, spatial sound, decals, secondary dressing, careful hero composition.

**Stage 5 — Optimize and verify:** streaming, compressed runtime tiers, long-session QA, supported-browser compatibility and release review.

**Recommended next documentation artifact:** `PERFORMANCE_BUDGET.md` for proposed measurement methodology, per-zone profiling, asset-size targets and explicit hardware acceptance thresholds. Numeric limits must derive from a representative build rather than arbitrary commitments.

---

## 21 — Open decisions for review

1. Final approved floor-plan geometry and all opening/landing dimensions.
2. Which hero prop families are fully modeled versus licensed versus generated (if any).
3. Exact costume/rig source, skeleton standard and animation licensing.
4. Public storefront name/signage and whether neighboring street elements are traversable.
5. Material/environment grade references for actual Blender-to-browser parity.
6. Scene chunking boundaries and hosting/storage decisions for large GLBs.
7. Representative desktop/mobile hardware and runtime/texture hard ceilings.
8. Meshy usage and budget: **no expenditure approved**, no task submissions requested.
9. Rights review for original artwork and any third-party asset prior to commercial release.
10. Explicit Function gate approval of physical room layouts and isolated prop references.

---

## 22 — Definition of Done

`ASSET_GUIDE.md` is ready to become an **approved production standard** when the owner agrees to the source-versus-runtime separation, zone inventory, structural authoring rules, immutable logo policy, optional paid-generation safeguards, and Function/Form/Runtime approval workflow.

**Production assets** are ready only when the approved Blender shells and hero props work together in a real browser: the player enters the bookshop, activates an accurately animated/colliding secret shelf, physically descends to the industrial DedDrop HQ, sees the **unaltered source logo**, freely explores and returns, with verified scale, materials, provenance and measured performance.

**Current state:** Specification created as draft. **No repository changes, paid 3D submissions, exported assets or deployment are represented as completed.**

---

*End of `ASSET_GUIDE.md` — Art Creative / DedDrop V1.0.*

## 23 — V1.1 layout and modeling corrections

- Do **not** model HQ as an annex at `Z=28…47`. The proposed HQ footprint encloses the bookshop plan (`X=-11…11`, `Z=-1…18`) at `Y=-5.20m`.
- Stair shell: allocate proposed `X≈+1.45…+5.55`, `Z≈18…25.7`, descending via upper +Z flight, U-turn and lower -Z flight. Provide two separate landing elevations and Boolean opening at HQ wall `Z≈18`.
- Ground-floor finished elevation is `Y=0` and basement clear ceiling underside is proposed at `Y=-0.80m` (**0.80m reserved construction/service gap**). Do not intersect foundations, slab, piping or stair headroom; engineering review mandatory.
- All custom paid assets must wait for explicit approval of design references, price and each service charge; the revised world is a concept contract rather than a passed Function Gate.
