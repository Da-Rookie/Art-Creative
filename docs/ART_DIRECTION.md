# ART CREATIVE — ART DIRECTION & VISUAL PRODUCTION BIBLE
## DedDrop Underground Interactive 3D Experience

| Field | Value |
|---|---|
| Document | `ART_DIRECTION.md` |
| Version | **1.1 — Draft, corrected underground visual geography** |
| Date | 20 October 2026 |
| Project | Art Creative / DedDrop |
| Intended repository | `Da-Rookie/Art-Creative` |
| Source documents | Revised `SCOPE.md` V2.1 → `PRD.md` V1.1 → `BLUEPRINT.md` V1.1 → `WORLD_DESIGN.md` V1.1 (all draft, pending approval) |
| Technical surface | Blender → optimized glTF/GLB → Three.js / React Three Fiber |
| Production method | Build 3D Game Rooms, gameplay-room adapter; Function → Form → Runtime gates |

> **STATUS & AUTHORITY.** This is the **next proposed art-direction artifact**, not permission to start modeling, spend Meshy credits, create branches, push to GitHub, or deploy. Previously approved product decisions and the original uploaded DedDrop logo are authoritative. `WORLD_DESIGN.md` spatial dimensions remain **PROPOSED** until their separate layout approval. All new colors, photometric values, texture sizes, and camera/lighting ideas in this file are **creative starting points** subject to look-development and runtime testing.

---

## 01. Creative north star

**Creative thesis:** *An ordinary, lived-in bookshop hides a credible underground digital collective. The player must feel the world change around them — from familiar daylight and worn timber to humming concrete, dense workstations, and a secret identity illuminated by cyan and magenta.*

The desired first impression is **real location, playable space, cinematic craft** — not an empty tech-demo showroom, a 2D website with a 3D ornament, or a neon-saturated set where everything competes for attention.

### Five non-negotiable visual pillars

1. **Believable before spectacular.** Architecture must make physical sense: real structural thickness, reveals, steps, railings, object scale, support, use and wear.
2. **Contrast as storytelling.** The street/bookshop feels welcoming and ordinary; the concealed passage introduces unease; the HQ is active, secretive and unapologetically digital.
3. **One controlled visual hierarchy.** At each story beat there is a single dominant read; clutter and light support it instead of drowning it.
4. **Tactility.** Wood grain, paper edges, rough concrete, powder-coated steel, scuffs, screen glass, cables and fabric respond differently under light.
5. **True game-space.** Every shot must remain plausible from the actual third-person player camera; screenshots alone do not count as finished world quality.

### Emotional sequence

| Beat | Dominant emotion | Visual cue | What must remain legible |
|---|---|---|---|
| Arrival | Curiosity | Deep-green facade on a daylight street | Store entrance and playable character |
| Browsing | Calm → suspicion | Warm pool lights, books, one subtle anomaly | Main aisle and credible shop depth |
| Discovery | Tension | Quiet shelf movement; a dark void revealed | **Actual** opened passage |
| Descent | Anticipation | Color temperature and materials change by stages | Treads, railing, return path |
| HQ reveal | Wonder | Full industrial volume with illuminated tech and original logo | HQ silhouette, clear route, logo artwork |
| Exploration | Fascination | Workstation micro-stories and selective light motion | People-scale paths and interactables |

---

## 02. User references and provenance

These original **user-provided visual references** inform mood, massing and palette; they are not automatically licensed to be used as in-game textures.

| Reference | Uploaded file | Resolution | Used for | Do not infer |
|---|---|---:|---|---|
| REF-01 — storefront / hidden room diptych | `1792450792192.jpeg` | `1536 × 839` | Deep-green vintage bookstore, rear staircase, warm-to-neon juxtaposition | An exact street address, bookshop name or construction-ready floor plan |
| REF-02 — hacker space | `1792450806120.jpeg` | `1536 × 839` | Underground room density, cable networks, concrete, technical desks and mixed neon | The right to copy branded stickers/screens/logos from the picture |
| **REF-03 — DedDrop logo** | **`1792451569913.jpeg`** | **`1536 × 858`** | **Exact brand asset. Locked. See §03.** | Permission to redesign or isolate elements |

**Reference fidelity:** Recreate **spatial and material qualities**, not pixel-perfect derivatives of the first two images. Avoid copying any existing DedSec mark, brand, face or licensed game art onto final meshes. The DedDrop asset is distinct and controlled by the following immutable-asset policy.

---

## 03. DedDrop logo: immutable brand asset (LOCKED)

**User instruction:** “Gunakan logo yang gua kasih tadi ya, jangan ubah logonya.”

### 03.1 Canonical identity

The **entire original JPEG rectangle** is the approved brand design. It includes the skull / envelope motif, eyes, **DedDrop** lettering, magenta/cyan paint, code/grid marks, drips and dark image background. The complete composition must stay intact.

**Verified source file hash (SHA-256):**

```text
b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f
```

**Proposed repository source path** (only after the build is authorized):

```text
public/assets/brand/deddrop/deddrop-logo-original.jpeg
```

### 03.2 Permitted

- Copy the original file **byte-for-byte**, maintaining its original stored checksum.
- Display the **whole image** on a planar poster, framed print, full-image digital screen or flat sign with an appropriate aspect ratio of `1536:858` (≈ `1.7902:1`).
- Uniformly scale the display **object**; use padding/letterboxing where aspect ratios differ.
- Design an independently lit frame, neighboring cables, decals, scene lights, mounting brackets or screen casing **around** the image.
- Use it in splash/loading/UI at its original aspect ratio without cropping.

### 03.3 Not permitted without new express approval

- AI redraw, vector tracing, remaster, background removal, recolor, typography changes, changing skull or envelope shape.
- Slicing elements into a separate icon, mask or translucent decal.
- Non-uniform scale, arbitrary crop, masking, distortion, glitch on logo pixels, intentional image degradation, replacement text or added visual elements **inside** the image.
- “Improved” upscales or regeneration, even if visually similar.

### 03.4 Rendering and compliance

- For artwork-critical panels, render the original image with suitable **unlit/emissive** material treatment to keep artwork colors stable rather than repainting its source. Verify correct sRGB color-space mapping; avoid accidental tone-mapping/exposure and bloom changes **on the artwork itself** where feasible.
- Note: physical display, monitor calibration and browser color management can still affect perceived colors; **byte identity**, no distortion and visual review are the measurable guarantees, not physically impossible cross-screen pixel-perfect appearance.
- Keep an untouched archival original in source control when authorized. Derived GPU compression files may only be introduced through a **separate explicitly approved** process; they must never replace the canonical JPEG and must pass a visual fidelity audit.
- Add a build/preflight hash check and capture front-on and angled runtime screenshots of each placement.
- Verify copyright/trademark usage rights separately before public/commercial deployment.

**Hero placement:** Rear identity wall of DedDrop HQ per `WORLD_DESIGN.md`, framed by purpose-built environmental lighting. The full artwork remains the dominant brand read; create atmosphere around it rather than changing the logo.

---

## 04. Palette system: environment only

The colors below are **suggested scene / material / practical-light accents**, **not a replacement for the JPEG’s authentic logo colors**.

| Token | Proposed HEX | Application | Behavior |
|---|---|---|---|
| `surface.forest` | `#234C3C` | Bookshop painted facade | Slight weathering, satin finish |
| `surface.deepGreen` | `#142E28` | Door frames, shadows, trim | Deeper neutral contrast |
| `surface.brass` | `#B68C52` | Storefront lettering, lamps | Subtle metallic warmth |
| `surface.wood` | `#75513B` | Bookcases, tables | Multiple natural variations |
| `surface.paper` | `#D0BCA0` | Paper, book edges | Aged—not sepia everywhere |
| `transition.stone` | `#515053` | Stair concrete / old plaster | Mixed neutral midtone |
| `hq.black` | `#101318` | Steel and shadowed bases | Preserve detail in dark values |
| `hq.concrete` | `#383D46` | Concrete walls / floors | Cool neutral roughness |
| `hq.cyanAccent` | `#14D5DF` | HQ neon tubes, UI affordances | Local accent, not whole-room wash |
| `hq.magentaAccent` | `#E02CB9` | Graffiti-side accent lights | Used selectively |
| `hq.limeSignal` | `#9BD14F` | Sparse status LED | Tiny supporting element only |
| `ui.offWhite` | `#EDF0EB` | HUD type | Readable against dark overlays |

**Color distribution principle:** Surface is dominated by green/wood/amber; descent is mostly neutral/dark with a controlled cooler intrusion; HQ remains mostly charcoal/concrete, with cyan/magenta **small luminous focal regions**, not flat saturated flood lighting. There is no fixed “60/30/10” formula; evaluate material readability in the actual camera.

**Logo exception:** Its magenta, cyan, black and accent colors are **not sampled, quantized or overwritten** based on these palette tokens.

---

## 05. Surface world art direction — exterior

**Mood:** A plausible small neighborhood bookstore on a European-inspired old street; the venue should feel quietly inviting, not overtly cyberpunk.

### Architecture and composition

- Masonry upper facade with restrained aging; painted deep-green timber storefront, actual door/window frames with recess depth; non-floating sign and trim.
- Real glazed windows with physically plausible reflection and limited transparency complexity.
- Street paving constructed with appropriate repetition and edge variety; contextual buildings and lamp posts as depth cues.
- Neighboring facades should support the main shop without stealing attention or implying a playable open city.
- Foreground composition: readable entry, shop window display, a glimpse of the warm interior, one subtle human-scale prop.
- **No DedDrop logo on the public storefront** unless the product owner explicitly reverses the secrecy premise.
- Public shop name is **TBD**; lettering style can be mocked without hardcoding a final name.

### Production treatment

- Storefront signage should be modeled/mapped cleanly, not AI-generated unreadable pseudo-text.
- Use mesh thickness and correct sills, door reveals and mullions; openings must be actual wall openings.
- Keep readable dark-to-light transition through the entrance; avoid opaque reflective glass that hides the interior entirely.
- Suggested daytime look: soft daylight, modest directional shadow, natural sky fill; final sun angle based on the locked hero camera.

**Reject if:** the storefront looks like a flat facade card, the entrance has no visible passage depth, a massive sign blocks the production camera, or the shop reveals its hidden identity before discovery.

---

## 06. Surface world art direction — bookshop interior

**Mood:** Intimate, warm, lived-in; genuinely furnished enough to explain how the bookshop functions.

### Spatial set dressing

- Tall, diverse wood shelves organized into readable bays rather than identical repeated walls.
- Merchandise/books: varied height, thickness, paper color, wear and binding material; grouped deliberately, including occasional stacks and upright leaning books.
- Cashier and reading area should look purposeful: working surface, lamp, ledger/receipts, chairs with credible support.
- Bookshelves, lamps and books **touch supporting geometry**; avoid hovering and shelf penetration.
- A small amount of organized imperfection is welcome; avoid dirty/grungy all-over noise.

### Material rules

- Wooden cabinetry: PBR base color and roughness variation with grain direction aligned to boards; restrained normal detail; sharper edge bevels where appropriate.
- Book paper: matte, faint edge variation, no glossy plastic treatment.
- Brass: metallic where structurally correct, tarnish localized to handle/trim wear.
- Glass: evaluate from player eye-level, window angle, and actual shadowing; use a physically plausible but performance-safe transmission solution.
- Dust: favor texture/micro-geometry and very sparse atmospheric cues over constant particle fog.

### Lighting

- Warm lamps as convincing fixture-based practicals, not unexplained orange spots.
- Suggested warm fixture range **2700–3200 K** (art direction starting point); daylight retains cooler neutral separation.
- Ensure book titles/edge variation remain discernible without turning shelves into bright display cabinets.
- Consider static lightmaps for heavy wooden fixtures; dynamic lights used only where needed for interaction feedback.

### Secret clue

The shelf should have **one subtle, recognizable anomaly** (e.g. a slightly unusual book or wear pattern) that invites inspection without glowing like a quest objective. A minimal interaction prompt is permitted at close range. **The final precise clue design remains proposed** until user review.

**Reject if:** the room reads as a library with no circulation logic, shelves are empty/repetitive, all surfaces share one roughness, or bright neon contaminates the shop prior to the reveal.

---

## 07. Hidden passage — visual transition grammar

**Narrative job:** Show a credible change in construction era, utility and purpose. Make the reveal memorable without violating physics or collision.

### First reveal: visual stages

1. **Normal shelf:** looks like part of shop cabinetry; mechanic concealed.
2. **Activation:** book/trigger animates; audible latch; minimal vibration of cabinet hardware.
3. **Movement:** bookcase shifts sideways on a plausible guide; no books drift or clip.
4. **Architecture exposed:** real door reveal, threshold and structural thickness; visible destination behind.
5. **Atmosphere shift:** warm shop light recedes, neutral stone and intermittent cold fixtures emerge.

### Stair language

- Material progression: painted timber/old plaster → service brick/concrete → exposed utility steel.
- Fixtures mounted and spaced to follow real stairs and reveal landings; modest cyan hints only near the lower end.
- Cables routed into trays or brackets; do not stretch cables through the player's head envelope.
- Stair risers/treads and railings must be legible in the low-quality preset and under cinematic lighting.
- Suspense comes from **shadow shape and sound**, not near-black visibility or an overdone lens effect.

**Reject if:** a decorative door sits on an uncut wall, the camera goes through railings, the shelf texture stretches during animation, the stairs cannot be ascended, or the light change looks like instantaneous scene replacement.

---

## 08. DedDrop headquarters — key art direction

**Mood:** A secret collective that actually works here. The space should feel occupied, repaired, improvised and engineered simultaneously.

### 08.1 Macro composition

- Arrival gives a clear central axis into the HQ and a reserved sight line to the **original artwork** on the rear hero wall.
- Exposed ceiling systems establish scale; support beams, conduits and pipe runs correspond to the shell.
- Central command desk anchors the playable floor; workstation clusters define the left side, server mass gives weight to the right side, lounge adds softness.
- Asymmetry is intentional; align beams, equipment and lighting to functional structure rather than random offsets.
- Keep **walkable negative space** around focal items. A dense 3D environment still needs legible voids.

### 08.2 Command centre

- Main screens reflect fictional operating activity using authored, legible UI assets (no nonsensical AI pseudo-type).
- Monitor configurations differ plausibly; arm mounts, cable routing, desk edge, keyboard/CPU position match physical connections.
- Screens are emissive sources of perceived light but should not produce a room-filling wash.
- Central hero table stays below the logo viewing cone from the entry camera.

### 08.3 Workstations

- Visually distinct desk micro-stories: notes, hardware boards, headphones, mugs, power strips and controlled personal clutter.
- Maintain a common equipment design language; individual props must not become mini-heroes.
- Chairs face their functional screens, not arbitrary directions.

### 08.4 Server zone

- Tall rack silhouettes, actual rack depth, maintenance access and routing space.
- LED states varied, small-scale, believable. Avoid rainbow blinking on every server.
- Racks have closed/full geometry where appropriate; don't put “room-like corridors” behind non-traversable facades.

### 08.5 Lounge / utility corner

- One human-scale resting cluster, stored equipment, bicycle/crates if circulation allows, layered posters and small artwork.
- This zone gives the room a lived-in rhythm and must not draw attention away from the original DedDrop hero wall.

### 08.6 Identity wall

- A single **complete, unchanged JPEG composition** displayed on a carefully proportioned panel, monitor wall or planar wall fixture.
- The panel is physically mounted, lit from *outside* and kept free of obstructing furniture or text overlays.
- Surrounding industrial graffiti may be original, but it must not copy, mask or paint directly on top of the DedDrop source image.
- Avoid inventing a 3D neon skull recreation; any such recreation would be a redesign unless separately approved.

**Reject if:** visually striking stills can only be made with a camera not available in gameplay; the logo is clipped or letterboxed incorrectly; cables intersect character paths; monitor glare erases all material detail; the HQ looks like a symmetrical clean showroom.

---

## 09. Character art direction — DedDrop Operative

Previously approved baseline: **original realistic humanoid**, dark oversized hoodie, mask, tactical/streetwear trousers, practical gloves and sneakers; cyan/magenta details restrained.

### Silhouette requirements

- Readable hood/head silhouette against both warm shop background and dark HQ.
- Distinct separation between torso, arms and cargo trouser profile while running.
- Mask is original, not a Watch Dogs likeness or recognizable borrowed mask design.
- From the third-person rear camera, garment seams and backpack/straps (if introduced) must not visually clutter the center of the frame.
- No exaggerated futuristic armor that makes the character implausible in a normal bookstore.

### Surface detail

- Hood/cotton material: mostly matte, micro-weave normal subtle enough to avoid shimmering.
- Nylon/cargo panels: different roughness and weave from hoodie.
- Sneakers: practical sole detail, foot-to-floor contact and normal silhouette.
- Gloves/mask: credible seams and hardware. Tiny luminous details only where helpful for nighttime readability.
- Avatar visibility should come primarily from composition and controlled fill, **not a permanently glowing outline**.

### Animation/model quality gates

- Rigged humanoid; clean retargeting and root alignment for idle, walk, run, turn, start/stop and stair traversal.
- Avoid foot sliding, calf penetration, clipping hood into neck, hovering footwear, and rigid torso response.
- Test garment collision approximation and step height against actual Blender and runtime staircase geometry.
- LOD transitions, normal maps and skinning behavior must hold up at close third-person distance.

Pending separate `CHARACTER_SPEC.md`: exact face/mask design, outfit proportions, rig source, skeletal limits and animation source rights.

---

## 10. PBR shader and material authoring standard

All main geometry uses physically based materials with consistent texture encoding and plausible response to light. **These are reference lookdev ranges, not fixed physically measured values.**

| Material family | Metallic guideline | Roughness look | Key differentiator |
|---|---|---|---|
| Old painted timber | `0` | Satin to worn matte | Edge wear in exposed areas, grain below paint |
| Dark finished wood | `0` | Mid-gloss / semi-matte | Longitudinal grain, subtle surface damage |
| Brass fittings | `~1` if bare metal | Mixed polished/tarnished | Contact scratches and oxidation |
| Paper/book edges | `0` | High roughness | Layered thickness and subtle fuzz |
| Brick/plaster | `0` | Matte | Larger-scale breakup, believable mortar |
| Concrete | `0` | Matte to medium rough | Stains, patch repair, aggregate variation |
| Bare/powder-coated steel | `~1` / `0` as appropriate | Brushed / satin paint | Machined edges and contextual wear |
| Screen surface | Per display setup | Controlled reflections | Clear source content, legible contrast |
| Hoodie/cotton | `0` | High roughness | Cloth folds, fine weave, strong silhouette |

### Texture channel protocol

- Base color/emissive color textures: **sRGB** (when color data).
- Normal, roughness, metallic, AO and displacement data: **linear/non-color**.
- Use consistent normal tangent conventions and glTF PBR mapping.
- UV scale should match real material scale (plank widths, brick size, poster size); avoid stretched grunge maps.
- Use trim sheets, packed ORM maps, atlases and instancing when they provide real performance benefits.
- Bake visually important high-poly detail into normal/AO/curvature only when necessary; do not use dense geometry for invisible micro-surface noise.

### Wear / grunge restraint

Wear comes from believable cause: elbows and sleeve folds, bookcase contact edges, pipe brackets, floor traffic lanes, metal handling points, water damage near plausible sources. Do **not** put identical scratches and grime uniformly over every asset.

---

## 11. Lighting, exposure, fog and post-processing

### Lighting hierarchy

| Zone | Key / motivating sources | Suggested lookdev | Failure to avoid |
|---|---|---|---|
| Street | Soft daylight, sky fill, practical windows | Clean daylight with naturally shaped shadows | Facade blown out or flat |
| Bookshop | Window daylight + 2700–3200 K practicals | Warm interior pools, detailed book faces | Featureless orange wash |
| Vestibule | Spill light + one discreet service fixture | Transitional dim neutral tones | Black stair entry |
| Stairs | Repeated practical utility lights | Readable treads, cooler descent | Clipped camera / invisible steps |
| HQ | Utility key + screen light cues + selective cyan/magenta fixtures | Dramatic contrast with intact midtones | Neon wash, crushed blacks, unreadable logo |

**Rules:**
- Every visible light has a plausible source or a documented cinematic exception; use one fixture manifest shared by authoring/baking/runtime.
- Prefer baked lighting for stable architecture and many static surfaces; use few dynamic shadow-casting lights. Tune actual runtime as final authority.
- Contact shadows and material separation are more important than maximal bloom.
- Tone mapping/exposure must be calibrated across connected rooms; do not cause a jarring visual reset through the hidden door.
- Preserve enough shadow detail for collision/navigation. Avoid blind darkness or photosensitive flashing.

### Post-processing priority

1. Tone mapping and color management (fixed, tested across scenes).
2. Selective subtle bloom on neon/tech lights **outside** the source artwork.
3. Light ambient occlusion, if GPU budget allows and only where it adds contact depth.
4. Optional restrained local haze for light shafts (HQ), disabled at Low.
5. Lens effects, chromatic aberration and intense glitch **off by default** or reserved for optional nonessential moments.

**Important:** particle fog and volumetric shafts are not proof of AAA visual quality. Good geometry, materials and composition win first.

---

## 12. Graffiti, signage and diegetic UI

### Graffiti language

- Industrial-street-art collage with visually coherent poster layers, paint drips and pixel motifs; keep effects original.
- Avoid replicating any DedSec skull, slogan, faction emblem, existing graffiti artwork or third-party identity.
- Provide location-specific age, surface absorption and weathering. Do not paint every wall equally.
- Important text must be **authored typography**, never left to hallucinated texture details from a generated scene.

### Screens and holographics

- Use fictional operating dashboards, network status patterns, maps and coded abstractions — visibly interface-like but not instructions for real intrusion.
- Maintain a small, consistent visual system for on-monitor typography, chart strokes, grids and status LEDs.
- Avoid high-frequency animations and illegible tiny monospace from the runtime camera.
- Holographic objects are optional; physical monitors and screens remain the primary credible technology language.

### Interactable highlights

- Prefer contextual UI prompts / subtle material emphasis on approached objects.
- Do not permanently outline every interactive object with neon.
- Provide a keyboard and color-independent interaction cue.

---

## 13. Cinematic composition and required shot list

Design each image from the player journey; do not make an attractive render that contradicts routes, camera or real scale.

| Shot ID | Production camera / stage | Visual story | Quality checkpoint |
|---|---|---|---|
| SH-01 | Street eye-level / initial third-person | Bookshop facade with character leading frame | Clear entrance and warm glimpse inside |
| SH-02 | Mid-aisle trailing camera | Shelf rhythms, depth and warmly lit reading zone | No clutter in walkable lane |
| SH-03 | Rear shop, interaction distance | Suspicious book/shelf with subtle visual cue | Mechanism discoverable, not obvious |
| SH-04 | Slight side angle during shelf animation | Real revealed architecture and moving bookshelf | No interpenetration or false doorway |
| SH-05 | Stair landing | Gradual warm-to-cool material/light transition | Foot placement and headroom visible |
| SH-06 | HQ arrival camera | Full industrial volume with rear DedDrop image | Original artwork complete and dominant |
| SH-07 | Workstation eye-level | Dense, functional technical setup | Monitor readability without flashing |
| SH-08 | Rear-facing return route | Stair entry remains findable from HQ | Reverse navigation feels intentional |
| SH-09 | Original logo front-on | Exact source graphic and framing | Hash, aspect, no crop, no overlays |

**Mandatory technical review angles, per authored room:** four corner views; one straight-up centre ceiling view; two opposed oblique ceiling views; floor/circulation plan; openings oblique; structural bright-world leak test; game-camera runtime capture.

A center-ceiling fixture must be physically attached and readable from below. Frames must show intended architecture rather than random close-ups of attractive props.

---

## 14. Asset quality tiers and performance-compatible fidelity

High visual ambition must be accomplished with selective authored quality, not uniform huge textures or unlimited geometry.

| Asset tier | Examples | Modeling emphasis | Optimization strategy |
|---|---|---|---|
| **Hero** | Moving shelf, storefront frontage, command centre, logo mount | Silhouette, unique geometry, refined materials and collision | Dedicated LOD/texture scrutiny and hero-camera testing |
| **Midground** | Desk clusters, major racks, reading table, structural fixtures | Plausible thickness and functional detail | Shared trims/materials; sensible mesh groups |
| **Modular** | Bookcase units, lights, pipes, cable trays, desk modules | Strong reusable construction | Instances, atlases, limited materials |
| **Micro-props** | Books, keys, notes, LEDs, mugs, minor decals | Varied silhouettes and carefully chosen local detail | Instancing, texture variations, aggressive culling |
| **Contextual** | Neighboring houses, street distance scenery | Supports composition only | Low-detail proxy geometry, distance culling |

### Texture sizing: preliminary lookdev suggestions

- Hero objects: start with 2K textures if justified by screen-space size and materials.
- Ordinary midground assets: commonly 1K or shared atlases.
- Repeated small objects: atlas/trim sheet, often much smaller effective resolution.
- Prioritize texel density consistency; *do not* treat these values as a blanket maximum or entitlement.
- Use KTX2/Basis and optimized GLB packaging **after** visual parity testing. Keep source textures/material definitions available for review.
- Retain the canonical logo JPEG unmodified. Any texture derivation requires its separate policy review.

### Quality presets

| Look feature | Low | Medium | High |
|---|---|---|---|
| Geometry | Lower LOD and culled detail | Balanced LOD | Full approved authored hero detail |
| Textures | Compressed/lower resolution | Balanced | High where visible/affordable |
| Shadows | Few/soft simplified | Selective | Higher selective quality |
| Post FX | Minimal/off | Limited bloom/contact AO | Rich but restrained, GPU-tested |
| Reflections | Simplified | Selective | Higher-quality where material warrants |
| Interaction/collision | **Identical** | **Identical** | **Identical** |
| Original DedDrop logo | **Exact source design** | **Exact source design** | **Exact source design** |

**No fixed triangle or draw-call budget is fabricated here.** Establish numeric budgets per zone in `PERFORMANCE_BUDGET.md` after prototyping representative hardware and benchmark capture. Optimize frame-time bottlenecks rather than arbitrary polygon counts alone.

---

## 15. Build 3D Game Rooms production agreement

Use the installed **Build 3D Game Rooms** skill as a controlled gate-based process for each room or combined connected space.

### Function gate — plan before costly assets

- Prepare `room-brief.json`: purpose, full metre bounds, hero, circulation, production camera, symmetries/intentional asymmetries, performance and credit budget.
- Prepare `room-layout.json`, `openings.json`, `props.json` with actual named objects, dimensions, attachment/orientation, origins and intended placements.
- Create grayscale engineering floor plan from actual orthographic geometry, separate lower-room / reflected-ceiling layers, wall elevations, monochrome opening masks and contact sheet.
- Define objectives and rejection criteria per asset. Obtain explicit human approval on the layout, hero shot and reference contact sheet **before** charged Meshy generation.

### Form gate — Blender review

- Model/compose continuous structural substrates first (floors/walls/ceilings with real thickness).
- Boolean every scheduled aperture **before** decorative reveals or trim.
- Place props with measured support contact; no floating chairs, misoriented wall decals or ceiling-mounted pieces attached only by apparent lighting.
- Validate mesh manifoldness, geometric BVH intersections, walkable clearance, stair geometry, focal silhouettes, symmetry decisions, material response and camera view.
- Provide the full room render coverage, especially three required ceiling views.
- Obtain explicit Form approval before runtime export.

### Runtime gate — browser is authoritative

- Load the actual character, colliders, original logo source and staged world in the real React Three Fiber app.
- Validate end-to-end entry/reveal/descent/HQ/return, LoD/texture tiering, quality presets, lighting parity, interaction and visual hierarchy.
- Capture real production-camera screenshots **after** all required assets and lighting are loaded; do not let proxy renders stand in.
- Record frame-time and stability in representative devices. Obtain explicit Runtime approval before release.

**Meshy cost safeguards:** inspect current official pricing before any submission; obtain per-asset approval and separate explicit spend authorization; no credentials in source, manifests or chat; never auto-resubmit unresolved tasks; respect the skill's paid-attempt ceiling. The logo must never be sent for AI regeneration or as a source for creating a redesigned emblem.

---

## 16. Naming, review metadata and content QA

### Suggested asset naming

```text
AC_[ZONE]_[TYPE]_[DESCRIPTION]_[VERSION]
AC_SURF_MOD_Bookshelf_A_v01
AC_SURF_HERO_Storefront_v01
AC_PASS_HERO_SecretShelf_v01
AC_PASS_STR_StairCore_v01
AC_HQ_HERO_CommandTable_v01
AC_HQ_MOD_ServerRack_A_v01
AC_HQ_FIX_NeonTube_A_v01
AC_CHAR_HERO_DedDropOperative_v01
```

**Logo exception:** Keep canonical filename as `deddrop-logo-original.jpeg` and hash record. **Do not rename and re-encode the pixels** to fit ordinary naming conventions; a filesystem rename of identical bytes is acceptable only for the initial canonical copy.

### Each asset review record should include

- Stable ID / mesh filename / source provenance / right to use.
- Approved reference image and camera angles; purpose and attached face.
- Metre bounds, polygon/texture budget after profiling, UV maps and texture channel interpretation.
- PBR material assignments, collision object requirements, draw-call/material grouping.
- Authoring approval, form approval, runtime screenshot and acceptance/rejection evidence.

### Rejection criteria (global)

- Silhouette is unreadable from expected camera distance.
- Dimensions conflict with the world plan or character scale.
- Geometry has holes, inverted normals, broken UVs or fake non-traversable openings.
- Item floats, clips through supports or blocks an approved player route.
- Generated asset embeds corrupted text, cloned third-party branding or invented DedDrop variants.
- Scene depends on overexposure, extreme bloom or aggressive post-effects to appear detailed.
- Source and license/provenance cannot be established.

---

## 17. Art-direction acceptance rubric

Approve visual content only after both qualitative review and concrete geometry/runtime evidence.

| Gate | Must pass |
|---|---|
| **AD-01 Brand** | Exact full DedDrop JPEG artwork, verified hash and uniform display ratio; no redraw or overlays |
| **AD-02 Surface** | Deep-green classic storefront, believable bookshop operations, convincing warm materials |
| **AD-03 Threshold** | Secret bookshelf genuinely opens onto modeled depth; mechanics/collision/lighting agree |
| **AD-04 HQ** | Industrial visual identity, differentiated functional zones, readable command focal hierarchy |
| **AD-05 Physicality** | Doors/stairs/architecture built as actual walkable geometry; physically attached props |
| **AD-06 Character** | Distinct original third-person hooded operative; natural animation, no borrowed costume identity |
| **AD-07 Lighting** | Warm-to-cool progression, stable exposure, readable travel path, controlled neon accents |
| **AD-08 Render honesty** | Screenshot achieved from real scene and target runtime camera, not an unrelated key-art composition |
| **AD-09 Optimization** | Tested on representative browser hardware, presets preserve topology and gameplay logic |
| **AD-10 Provenance** | Source rights, original references, model/texture provenance and approvals recorded |

**Final art acceptance requires explicit user review**, the Function/Form/Runtime evidence described in §15, and approval of open spatial decisions from `WORLD_DESIGN.md`.

---

## 18. Pending decisions before visual lock

1. Final storefront public name and typography treatment; do not use “DedDrop” openly at ground level by default.
2. Final exact floor plan, stairs and apertures after technical geometry review.
3. Secret shelf mechanism: proposed book trigger + sideways slide, not final animation design.
4. Precise avatar outfit/mask modeling and animation asset sourcing in `CHARACTER_SPEC.md`.
5. Daylight direction and canonical hero camera angles after actual 3D blockout.
6. Device reference matrix and scene-specific triangle/draw-call/texture budgets from profiling.
7. Sign/poster/fictional UI content and its licensing/provenance.
8. Logo rights clearance before public deployment; **does not imply redesign permission**.

## 19. Next artifact and implementation boundary

After approval of this art-direction proposal, the recommended next authored specification is **`CHARACTER_SPEC.md`**, followed by **`TECH_ARCHITECTURE.md`** and a production-ready asset/room manifest. The character should be specified before producing expensive environment assets so movement envelopes, passage widths and camera positions are correct.

**No code, assets, repository files or branches have been changed by this document creation.**

---

**Document end — Art Creative / DedDrop `ART_DIRECTION.md` v1.0 (Draft)**

## 19.1 V1.1 under-bookshop art-direction coordination

The industrial HQ is **physically below** the classical bookshop, not positioned deeper behind the lot. The **proposed** basement reaches `Y=-5.20m`, clear HQ ceiling height `4.40m`, with a ceiling underside at `Y=-0.80m`. Use believable underground structure (service beams, foundations, cable trays) and stage the arrival from the **rear at Z≈18 looking toward Z≈-1**. Place the **unchanged complete original DedDrop logo** on the focal wall near `Z≈-1`, away from clutter, and preserve a real camera sight line from the arrival. These are visual design instructions contingent on approved geometric blockout. Do not add a false doorway or a decorative fake tunnel that contradicts the U-return stair footprint.
