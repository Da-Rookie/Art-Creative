# ART CREATIVE — CHARACTER SPECIFICATION
## DedDrop Operative · Playable Third-Person Character

| Field | Value |
|---|---|
| Document | `CHARACTER_SPEC.md` |
| Version | `1.1` — Under-store basement coordination |
| Status | **Draft — Technical Parameters Pending Review** |
| Prepared | 20 October 2026 |
| Project | Art Creative — DedDrop Underground Experience |
| Repository target | `Da-Rookie/Art-Creative` |
| Parent documents | `SCOPE.md` V2.1 · `PRD.md` V1.1 · `BLUEPRINT.md` V1.1 · `WORLD_DESIGN.md` V1.1 · `ART_DIRECTION.md` V1.1 |
| Planned runtime | React · TypeScript · React Three Fiber · Three.js · Rapier |
| Character codename | **DedDrop Operative** |

> **Document authority.** This specification translates the **approved hooded, masked hacker character direction** into production requirements. **LOCKED** marks previously confirmed decisions. **PROPOSED** marks new measurements, animation priorities, camera parameters, and workflow recommendations, which remain subject to acceptance in a runnable browser prototype. This document does not approve spending, generating assets, writing gameplay code, creating branches, or deployment.

---

## 01 — Design intent

The **DedDrop Operative** is a single, original, realistically proportioned humanoid playable character who serves as the player's physical presence throughout the world: street → vintage bookshop → hidden bookshelf → descending stairwell → DedDrop underground HQ.

The character must read as a contemporary person who could plausibly blend into an ordinary city and simultaneously belong to a clandestine digital collective. **The silhouette should be memorable, but not an imitation of Watch Dogs/DedSec character outfits.** The experience is exploration-first, not combat-first.

### Experience pillars

1. **Readable from behind.** Most screen time comes from a trailing third-person camera, so silhouette, posture, clothing fit, and motion must work from rear and three-quarter angles.
2. **Believable motion.** Movement reacts smoothly to input, architecture, slopes, and stairs.
3. **Tactile interactions.** Approaching and activating the bookstore mechanism has readable animations and feedback.
4. **Camera-space safety.** The character and camera fit through the narrowest functional spaces without visual or physical clipping.
5. **Technical scalability.** Production meshes and animation data can be compressed, swapped between LOD tiers, and tested in a real browser.

### Scope

**P0 — Required for first complete playable slice:** one controllable character; model; materials; humanoid rig; idle/walk/run/turn/start-stop transitions; locomotion controller; third-person camera; collider; stair traversal; interact trigger; recovery/respawn handling.

**P1 — Polish:** deliberate interact hand gesture, eye/head attention, footwear differences per surface, additional breathing/fidget idle, cinematic turn/look event, optimized LOD variants.

**P2 — Future:** outfit customization, emotes, expanded parkour, contextual object handling, NPCs.

**Explicitly excluded initially:** combat, weapons, damage, multiplayer replication, voice acting, facial performance capture, elaborate cloth simulation, motion-matching systems, animation-driven stealth, and real-world hacking abilities.

---

## 02 — Immutable and approved decisions

| ID | Decision | State |
|---|---|---|
| CH-L01 | One original **DedDrop Operative** is the playable avatar | **LOCKED** |
| CH-L02 | Humanlike, realistic proportions; not cartoon/low-poly aesthetics | **LOCKED** |
| CH-L03 | Dark charcoal/black oversized hoodie, mask, cargo/tactical-streetwear pants, gloves, sneakers | **LOCKED** |
| CH-L04 | Cyan and magenta details are subtle accents, not an all-over glow | **LOCKED** |
| CH-L05 | Third-person follow/orbit/zoom camera; keyboard movement and `E` interaction | **LOCKED** |
| CH-L06 | Idle, walk, run and turning are indispensable | **LOCKED** |
| CH-L07 | Traversal must work through shop, functional secret opening, and **up/down stairs** | **LOCKED** |
| CH-L08 | **Original user-provided DedDrop logo may not be modified** | **LOCKED** |
| CH-L09 | Do not visually replicate a named game franchise's distinctive character design | **LOCKED** |
| CH-P01 | Body height, body measurements, silhouette styling and exact mask geometry | **PROPOSED** |
| CH-P02 | Skeleton structure, clip specifications, capsule parameters and movement speeds | **PROPOSED** |
| CH-P03 | Camera numeric defaults, LOD budgets and animation sourcing | **PROPOSED** |

**Identity distinction:** The avatar can have small original DedDrop-themed accessories only if they do not modify or create simplified/remade versions of the locked logo. The full logo need not appear on the outfit. The original image remains stored intact as the sole approved brand artwork.

---

## 03 — Visual concept and silhouette

### 03.1 Primary design — “Undercover Technologist”

**Overall form:** human proportions, upright but relaxed, functional layers rather than theatrical combat armor; neutral presentation, no required age/ethnicity/gender identity. No likeness of any real person. Facial detail is largely concealed by the mask.

**Silhouette priorities from the rear:**
- Recognizable hoodie hood and shoulder line.
- Slightly roomy torso, tapering sleeves; avoid an excessively wide costume.
- Cargo trouser volume at upper leg with a cleaner lower-leg silhouette.
- Practical low-profile sneakers; clear foot contact.
- Narrow accent locations near seam edges or a utility clip, not intrusive luminous strips.
- No long dangling objects that visibly penetrate shelves, doors or stair railings.

**Design anti-patterns:** military body armor, large weapons, capes, giant backpacks, oversized neon blades, horror skull masks, copied Watch Dogs masks, exaggerated spikes, implausibly technical attachments.

### 03.2 Proposed outfit breakdown

| Element | Proposed execution | Look-development check |
|---|---|---|
| Hoodie | Dark charcoal cotton/tech-knit; layered hood and natural folds | Shape distinct in shadow and rear view |
| Face mask | Original minimal geometric half-face mask or technical fabric hybrid | Not a recognisable copy of another franchise |
| Trousers | Dark cargo fabric; believable pocket and seam details | No skinning collapse at knees/hips |
| Gloves | Matte textured thin gloves, flexible fingers | Hands can animate near trigger |
| Shoes | Black/dark-grey street sneakers, sole tread and support | Heel/toe never float or sink abnormally |
| Utility accessories | Small belt clip, understated wrist module (optional) | No collision/silhouette clutter |
| Accent | Controlled cyan/magenta stitch or small patch | No constant glowing character outline |

### 03.3 Mask specification — PROPOSED

- Occupies the lower face, covering nose/mouth while retaining a readable head shape beneath the hood.
- Asymmetry is allowed in subtle fasteners/vent arrangement; silhouette must still work from a distance.
- Finish: satin dark polymer or fabric; **not a skull-mask recreation** and not a DedSec-style LED face display.
- Static PBR geometry or normal-map treatment for V1; no mandatory facial rig.
- Keep mask separate as a named model part only if that aids future customisation, maintenance, or LOD.
- Ensure no cloth or mask penetration when the head rotates.

### 03.4 Expressions and identity

Emotion comes from body language (weight shift, glance, small hand movement), not complex facial acting. Character should feel curious and purposeful, not aggressive.

### 03.5 Character in different environments

- **Bookshop:** realistic streetwear remains plausible against warm wooden textures.
- **Hidden passage:** hood/mask silhouette remains readable against practical low-light fixtures.
- **HQ:** restrained accents may catch cyan/magenta reflections without recolouring character textures.
- Do not rely on a permanently illuminated rim outline for visibility. Tune local environment fill and exposure instead.

---

## 04 — Proportions and scale contract

World reference from `WORLD_DESIGN.md`: **metres**, `Y` up, `X` left-right, `Z` depth; surface floor `Y = 0`, proposed under-bookshop HQ floor `Y = -5.20 m` (revised blockout only).

| Parameter | PROPOSED authoring value | Validation |
|---|---:|---|
| Standing character height (sole to hood crown) | `1.80 m` | Adjust within approved range `1.75–1.85 m` |
| Gameplay standing capsule radius | `0.30 m` | No snag on shop props, stair rails or doorway jambs |
| Gameplay standing capsule total height | `1.80 m` | Explicit Rapier capsule dimensions documented |
| Contact footprint | Within `~0.60 m` diameter | Consistent capsule and foot placement |
| Default third-person camera follow target | `1.40–1.55 m` above grounded root | Upper-body composition |
| Reference secret opening | **PROPOSED** `1.60 × 2.35 m` clear | Player + camera can traverse |
| Reference staircase | **PROPOSED** two 15-riser U-return flights, `≥1.60 m` each clear width; `Y=0→-5.20m` | Validate landings, camera, overhead slab and both directions |
| Reference step | **PROPOSED** rise `0.18 m`, tread `0.28–0.30 m` | Stair contact and animation test |

**Collider definition:** Rapier capsule's constructor convention must be recorded: *half-height of cylindrical segment plus two hemispherical caps*. With radius `0.30 m`, a total height of `1.80 m` requires cylindrical half-height `0.60 m`. Position/ground offset must be validated visually and physically.

**Reserved movement envelope:** Footfalls, shoulders, arm swing, camera shoulder pivot, bag/accessories and interact gestures must be tested in narrower passage scenarios. Visual mesh may be wider than the capsule; cosmetic clothing must not protrude into structural geometry in normal moves.

**Not permitted:** silently scale the avatar during staircase/doorway transitions merely to make a broken layout appear functional.

---

## 05 — Modeling and topology standard

### 05.1 Source and coordinates

- Editable Blender `.blend` and approved source meshes retained by project.
- Export runtime asset as `.glb` (glTF 2.0), with consistent metre scale and root transforms.
- Runtime +Y up. Define an explicit model-forward convention; **PROPOSED character forward = local +Z**. Document any asset-axis conversion once at import, never scatter rotations throughout gameplay code.
- Place root origin at ground-level character center; feet approximately on `Y=0` at bind/idle reference.
- Separate visible skinned mesh from gameplay root and physics capsule.

### 05.2 Required geometry groups

- `Body`
- `Hoodie`
- `Mask`
- `Pants`
- `Gloves`
- `Shoes`
- Optional small accessories

These names are **semantic requirements**, not strict exporter-generated node names; provide stable mapping in a manifest.

### 05.3 Topology quality

- Controlled subdivision and edge flow near knees, hips, shoulders, elbows, wrists, neck and hood.
- Skinned clothing follows body with controlled weight painting; no hard intersections in walk/run/turn/stairs.
- Clean face normals, closed or intentionally open shells, correct material assignment and no stray geometry.
- No unsupported heavy simulation in the default runtime.

### 05.4 Surface detail

Use sculpt/bake or authored texture detail for seams, wrinkles, woven fabric, mask vents and shoe components. Microdetail should not become excess geometry where normal/roughness mapping suffices.

### 05.5 Lod policy

- `LOD0`: full hero third-person fidelity near player.
- `LOD1`: reduced body/outfit geometry and textures when character is distant or during future wide cinematic views.
- `LOD2`: optional simplified fallback for low graphics preset or mobile.
- Skeleton complexity must stay compatible with animation reuse or use a controlled retargeting pipeline.
- No hard-triangle limit approved yet. Propose limits only after first representative animation/build benchmark.

---

## 06 — PBR materials and textures

| Group | Base tone | Finish |
|---|---|---|
| Hoodie | Charcoal / almost black | High roughness woven cloth |
| Cargo pants | Graphite / neutral dark | Medium-high roughness synthetic fabric |
| Mask | Near-black | Distinct smooth/satin, non-mirror |
| Gloves | Black | Subtle tactile normal variation |
| Sneakers | Dark rubber/fabric | Separated sole/leather/fabric response |
| Accent areas | Very small cyan/magenta | Matte or low-energy accent only |

**Required when applicable:** base color, normal, ORM (occlusion–roughness–metallic) and optional emissive maps; correct texture color spaces. Treat normal/ORM as linear data, not sRGB display color. Apply texture compression (prefer KTX2/Basis) after compatibility tests. Avoid unnecessary unique 4K maps and material splits.

The character is not painted with the full DedDrop logo unless there is a compelling scale/legibility justification; even then, only the **untouched original image** may be applied, with appropriate aspect ratio, not redrawn into a patch.

---

## 07 — Rigging and skeleton

### 07.1 Runtime requirements

- One deterministic, stable humanoid skeleton.
- Skinned mesh and skeleton exported in GLB.
- Animations either embedded as named glTF clips or distributed in a documented, compatible animation bundle.
- Retargeting documented if source clips come from external libraries.
- Bind pose, scale, rest orientation, skeleton mappings and bone hierarchy consistent across clips.
- Avoid dependence on humanoid standards without verifying that the actual asset/export supports them.

### 07.2 Minimum functional joint coverage

- Root/hips/pelvis and spine chain.
- Neck/head.
- Left/right clavicle/shoulder, upper arm, forearm, wrist.
- Left/right upper leg, lower leg, ankle, ball/toe **if available**.
- Finger chains needed for interact reach/pose, if modeled.
- Optional hood/accessory helper bones where justified.

### 07.3 Weight-paint and skinning tests

- Elbow flex, hands near shelf trigger.
- Hip flex, knee bend, ankle contact through full running and stair cycles.
- Torso twist and head look without hoodie/neck clipping.
- No missing weights, unintended object detachment, double skin, broken mirrored weights or stretched pockets.
- Hood should follow head/neck appropriately without rigid clipping into shoulders.

### 07.4 Retargeting contract

Record:
1. Source asset and rights.
2. Source skeleton/rest pose (e.g. T-pose or A-pose).
3. Destination skeleton/rest pose and correction transforms.
4. Hip/root displacement convention.
5. Bone mapping exceptions.
6. Clip names, duration, frame rate and any post-processing.
7. Quality verification results at reference scale.

Do not assume third-party animation packs will be compatible without a retargeting test.

---

## 08 — Animation inventory and state machine

### 08.1 Required clips

| Clip ID | Purpose | Tier |
|---|---|---|
| `idle_base` | Neutral standing | P0 |
| `walk_forward` | Everyday traverse | P0 |
| `run_forward` | Shift-held traverse | P0 |
| `turn_left` / `turn_right` or equivalent turn blending | Heading change | P0 |
| `start_move` / `stop_move` or well-tuned blend | Prevent abrupt sliding | P0 |
| `walk_stairs_up` | Stair ascending pose or context-adjusted walk | P0 (may derive from tuned locomotion) |
| `walk_stairs_down` | Stair descending pose or context-adjusted walk | P0 (may derive from tuned locomotion) |
| `interact_reach` | Activate book/switch with a hand | P1 |
| `idle_variant` | Quiet fidget / glance | P1 |
| `cinematic_look` | Short glance at HQ reveal | P1 |

**Clarification:** P0 does not require dozens of separate exported files; well-tested blended locomotion may satisfy these behaviors. Distinct stair animations are preferred where needed to avoid foot skating.

### 08.2 Animator state flow

```text
INIT
 └── GROUNDED
      ├── IDLE ⇄ WALK ⇄ RUN
      ├── TURN / START / STOP (blend states)
      ├── STAIR_UP / STAIR_DOWN (context-dependent locomotion)
      └── INTERACT (optional partial/upper-body layer)
   └── FALL/UNSTABLE → RECOVERY → GROUNDED
```

### 08.3 Blending rules

- Blend walk/run based on input speed and actual velocity.
- Avoid abrupt transitions, restart flashes and repeated clip resets.
- Head/torso aim correction is subtle and disabled during sequences where it breaks pose.
- Camera rotation and character heading are not forcibly locked for the whole session.
- Handle keyboard release during run transitions without foot glide.
- Preserve a stable feet-to-ground relationship.

### 08.4 Root motion decision — PROPOSED

Use an **in-place locomotion** set for the first implementation. The movement/controller and Rapier capsule are authoritative for horizontal position, while the animator reflects measured speed and state. Store root motion only for narrowly scoped future cinematic/interact clips if necessary.

Do **not** allow both physics movement and animation root translation to move the avatar each frame (double movement).

### 08.5 Step and incline rules

Actual steps may be walked using a combination of collider proxy ramps/compound shapes and visible stair meshes **only after verifying** the resulting motion looks physically credible. Never let a visual ramp fake a permanent solid slab that blocks stair traversal. Foot IK is an optional polish path, not a prerequisite for first gameplay blockout.

### 08.6 Animation reference capture

Capture at least:
- Idle front/side/rear.
- Walk/run side and three-quarter.
- In-place turns left/right.
- One stair ascent and descent.
- One trigger interaction near bookshelf.
- Movement at start and end of a narrow corridor.

Review from the **actual gameplay camera**, not only Blender camera.

---

## 09 — Character movement / physics

### 09.1 Input contract

| Desktop input | Character behavior |
|---|---|
| `W` / `S` | Move forward/back relative to horizontal camera heading |
| `A` / `D` | Strafe or camera-relative directional move |
| `Shift` | Run while held |
| `E` | Trigger closest valid interaction |
| Mouse drag / pointer-lock as approved | Rotate orbit camera |
| Wheel | Camera zoom |
| `Esc` | Pause/settings or release pointer-lock |

Clarify whether pointer lock is optional or standard in `TECH_ARCHITECTURE.md`; both patterns must not conflict.

### 09.2 PROPOSED tuning values

| Parameter | Initial prototype setting | Tuning guidance |
|---|---:|---|
| Walk speed | `1.9 m/s` | Human-scale bookstore traversal |
| Run speed | `3.7 m/s` | Avoid over-speeding in small rooms |
| Ground acceleration | `~8 m/s²` | Responsive without teleport-like snap |
| Deceleration / stopping | `~10 m/s²` | Reduce glide near bookshelf |
| Character facing turn rate | `~540°/s` | Visually smooth direction changes |
| Physics gravity | `9.81 m/s²` | Rapier-compatible gravity |
| Interaction range | `1.6 m` | From player/interactor anchor, not camera only |
| Default ground snap | TBD | Calibrated against actual stair collision |

These values are **tuning hypotheses**, not hard engineering limits. Store in a central configuration and test against real geometry.

### 09.3 Collision design

- Physics root/capsule is separate from visual rig.
- Collision layers distinguish `world_static`, `world_dynamic`, `player`, `interaction_sensor`, and non-colliding `decor`.
- Use continuous/swept or carefully substepped checks where needed to avoid tunneling at high velocities.
- Moving secret bookshelf maintains visual and physical alignment; open state must expose genuinely walkable aperture.
- Camera collision is independent of player collision.
- Player must not push through bookshelves, server banks or railings.
- Recover cleanly from malformed spawn/unstable fall with known safe anchors.

### 09.4 Stair traversal tests

Reference stair geometry is **not yet final**. Test both descent and ascent at different speeds, stopping mid-step, reversing on landing, making the U-turn, and camera orbit at tight walls. Maintain realistic foot placement. Stair traversal must not require invisible teleportation, abrupt scale reduction or control lock.

---

## 10 — Third-person camera specification

### 10.1 Camera behavior

- Smooth follow on player root/upper torso anchor.
- Full horizontal orbit and a sensible vertical pitch range.
- User-controllable zoom.
- Damping that feels responsive rather than delayed.
- Automatic obstruction avoidance.
- Optional cinematic camera transition on HQ reveal, skippable and brief.
- Always restore user control after an interaction/cinematic.

### 10.2 PROPOSED initial defaults

| Setting | Prototype value |
|---|---|
| Perspective FOV | `60°` vertical |
| Follow target | `~1.45 m` above player root |
| Typical trailing distance | `3.25 m` |
| Normal zoom range | `1.5–4.5 m` |
| Tight-space emergency camera distance | `~0.8–1.2 m` |
| Pitch range | Approximately `-35°` to `+65°` |
| Camera collision probe | Spherecast/raycast with padding (to tune) |
| Snap / smoothing | Configurable damping (prototype tune) |

Validate behavior at exterior, shop aisles, secret opening, staircase landing and HQ. The shortest safe boom must still produce a readable image; if this fails, alter scene layout or implement a proven near-camera transparency strategy, rather than passing through walls.

### 10.3 Camera modes

1. `FOLLOW` — exploration default.
2. `ORBIT` — mouse-initiated look around.
3. `TIGHT_SPACE` — auto-adapted when blocked by architecture.
4. `CINEMATIC` — limited story moment, with explicit entry/exit.
5. `PAUSED` — pointer controls off.

**Screen composition:** player occupies an intelligible percentage of the frame; keep the movement destination, secret entrance or HQ hero visible as much as architecture permits.

### 10.4 Camera prohibitions

- No chronic geometry clipping.
- No full-body character disappearance at every staircase bend.
- No forced cuts on each zone transition.
- No camera movement that overrides controls indefinitely.
- No constantly glowing player outline simply to compensate for poor lighting.

---

## 11 — Interaction and object use

The character is both a locomotion agent and an interaction agent. P0 can use a contextual prompt without a bespoke full-body interaction clip; P1 should include a short reaching gesture where feasible.

### 11.1 Interaction contract

1. Test interaction sensor proximity.
2. Check if target is within reasonable view/character reach.
3. Display accessible contextual prompt.
4. `E` validates target's `available` state.
5. Enter a short interaction mode or continue locomotion if design allows.
6. Dispatch one stable world event.
7. Release animation/interaction mode after completion or cancellation.

### 11.2 Secret book event

- `inspect_hidden_book` resolves to one target with a unique ID.
- Activation triggers bookshelf state machine owned by **world**, not by the character's animator.
- Optional reach hand animation aligns to an authored marker; if visual alignment is poor, prefer prompt-only interaction in P0 rather than conspicuous hand snapping.
- Disabled while bookshelf is actively moving.
- Interaction cannot accidentally replay or leave the player locked.
- A discoverable return mechanism exists on the underground side if passage closes.

### 11.3 Interaction tags

Examples of non-security functionality:

- `read_environment_note`
- `toggle_monitor_showcase`
- `inspect_hq_signage`
- `open_secret_bookshelf`

No genuine cyber-intrusion, credential harvesting, or network attack features.

---

## 12 — Audio, VFX and environmental feedback

### Sound
- Physical footstep events based on observed locomotion state and material: stone/pavement, wood, metal/concrete stairs, HQ concrete.
- Quiet clothing movement optional for close follow view.
- Mechanical bookshelf effect originates from the mechanism, not the character.
- Footsteps stop on paused/idle state; no repeated sound loops from animation blending errors.

### VFX
- Environmental neon glow belongs to world lighting/materials; no always-on electrical aura around the avatar.
- Minor screen-space/scene effects on reveal may be introduced if they pass motion/comfort checks.
- No particle spray that obscures interaction markers or user controls.

### User comfort
- Motion blur and camera shake may be disabled.
- Reduced-motion setting mitigates abrupt moves and glitch flashes.
- Respect browser audio gesture/autoplay requirements.

---

## 13 — Runtime asset structure and integration boundary

**Suggested repository layout (not created yet):**

```text
src/
  game/
    character/
      components/
        PlayerCharacter.tsx
        CharacterVisual.tsx
      controllers/
        PlayerController.ts
        CameraController.ts
      animation/
        animationManifest.ts
        animationStateMachine.ts
      config/
        characterConfig.ts
      tests/
    interactions/
    world/
public/
  assets/
    characters/
      deddrop-operative/
        operative.glb
        character-manifest.json
```

### Runtime loading contract

- Build a stable character asset manifest with model URL, node/material mappings, clip IDs, rig/version, scale/forward orientation, rights and provenance.
- Preload character and minimum idle/walk/run clips before removing loading protection.
- If clips are missing, show a nonfatal diagnostic (in development) and an appropriate fallback; never enter a broken silent input state.
- Dispose meshes/textures when appropriate without releasing shared assets in use.
- Prevent React rerenders from driving per-frame physics motion; keep render loop and character controller responsibilities separated.

**Illustrative character configuration schema (non-implementing spec):**

```ts
type CharacterRuntimeContract = {
  assetId: "deddrop-operative";
  modelUrl: string;
  assetVersion: string;
  modelForward: "+Z";
  heightMeters: number;
  capsule: { radiusMeters: number; totalHeightMeters: number };
  locomotion: {
    walkMetersPerSecond: number;
    runMetersPerSecond: number;
    accelerationMetersPerSecond2: number;
    decelerationMetersPerSecond2: number;
  };
  clips: Record<string, string>;
};
```

**Rig export acceptance:** Blender file and GLB match scale, orientation, rest pose, skeleton/clip behavior, correct color spaces and materials. The player controller must be able to swap visual model versions without rewriting the interaction engine.

---

## 14 — Character performance and optimization

**Goal:** Visual quality must survive third-person gameplay without turning the avatar into the main bottleneck.

### Performance approaches

- Use skinned meshes with controlled material count.
- Prefer texture and normal detail over enormous model topology.
- Batch/reuse appropriate materials and eliminate invisible body layers where clothing fully covers them.
- Do not attach many independent per-frame bone callbacks where a performant animation mixer can handle it.
- Avoid runtime cloth simulation on Low/Medium modes.
- Test optional transparency or camera proximity fade carefully because alpha materials can increase draw/overdraw cost.
- Asset sizes, triangles, bones, draw calls, animation memory, skeletal skinning costs and texture use must be reported.

### Initial asset budget strategy

No precise triangle count or file-size ceiling is approved yet. At least one realistically dressed rigged avatar with walk/run/turn should be tested before locking:

- LOD triangle targets.
- Skinning influence/bone budget.
- Texture resolution and compression.
- Initial bundle/asset load budget.
- Runtime CPU/GPU frame time.
- Shader count/material count.

Performance is assessed **in the full bookstore and HQ scene**, not an empty editor.

### Device policy

- Desktop/laptop primary: Low, Medium, High supported.
- Mobile secondary: reduced assets/rendering and optional touch-control prototype; do not claim full mobile parity before testing.
- If no suitable 3D acceleration is available, show explicit compatibility feedback rather than an empty canvas.

---

## 15 — Technical QA / test matrix

| Test ID | Scenario | Pass expectation |
|---|---|---|
| CH-QA-01 | Idle at street spawn | Feet grounded, no drift or jitter |
| CH-QA-02 | Walk through shop aisle | No collision snag or camera clipping |
| CH-QA-03 | Run then release Shift | Smooth velocity and animation transition |
| CH-QA-04 | Rapid WASD direction changes | No snapping/interpenetration |
| CH-QA-05 | Rotate orbit behind/around avatar | No unintended sudden facing changes |
| CH-QA-06 | Zoom toward wall and bookshelf | Camera shortens boom, does not pierce geometry |
| CH-QA-07 | Activate book trigger twice rapidly | One valid event; no duplicated animation |
| CH-QA-08 | Opened bookshelf | Player/camera fit through real aperture |
| CH-QA-09 | Descend U-shaped staircase | Correct ground contact and controlled camera |
| CH-QA-10 | Stop/reverse on stair landing | No softlock, no fall-through |
| CH-QA-11 | Return from HQ to street | End-to-end reverse path works |
| CH-QA-12 | HQ cyan/magenta lighting | Cloth/mask readable; character not washed out |
| CH-QA-13 | Switch Low/Medium/High | Animation/physics consistent; no mesh blow-up |
| CH-QA-14 | Pause/unpause/resize browser | Input and camera state restored |
| CH-QA-15 | Reset or recover after invalid state | Safe spawn available |
| CH-QA-16 | Capture actual runtime character | Shape, outfit, shading match approved references |
| CH-QA-17 | Verify source/license manifest | Asset rights and retarget sources recorded |
| CH-QA-18 | Check DedDrop logo in scene | **Only original immutable logo artwork used** |

### Test viewports

Prototype with `1440×900` and `1920×1080` desktop reference captures; add narrow-window and mobile tests before claiming mobile readiness.

### Evidence required

- Screen captures/videos from actual browser runtime, not only Blender renders.
- Animation preview contact sheet.
- Character/capsule overlay during QA.
- Failed-case logs with steps to reproduce.
- Measured FPS/frame time in a representative loaded world.
- Asset license/provenance manifest.

---

## 16 — Art/technical review and sign-off gates

**Gate 0 — Character concept / function (required before paid generation)**
- Front, side, back and three-quarter concept views, consistent silhouette.
- Clear outfit and mask references, original character identity check.
- Target rig and movement envelope, interact markers and camera framing.
- Source licensing plan and any paid-service budget.
- **Explicit approval.** Prompt descriptions do not count as final model approval.

**Gate 1 — 3D form / rig**
- Blender source, geometry checks, weight painting, skeleton mapping, skinned clothing and materials.
- Visual tests for walk/run/turn/stairs and interaction.
- Capsule fit across the proposed bookstore, opening and stair core.
- **Explicit approval before production export.**

**Gate 2 — Runtime**
- GLB loads in React Three Fiber, animations run without errors.
- Real Rapier controller interacts with structural colliders correctly.
- Actual player camera clearance tests pass in the target world.
- Quality/performance measurements documented.
- **Explicit approval before deployment.**

**Meshy and other paid tools:** follow the Build 3D Game Rooms safeguards where applicable; do not submit requests or spend credits without reviewing input images, current pricing and explicit authorization. API credentials must never enter project documents or source control.

---

## 17 — Dependencies on other documents

- `PRD.md`: purpose, P0/P1/P2 and project-wide acceptance.
- `WORLD_DESIGN.md`: coordinate system, doorway/stair clearance and actual room layouts.
- `ART_DIRECTION.md`: environmental materials, lighting, original DedDrop brand policy.
- `TECH_ARCHITECTURE.md` (**next suggested artifact**): physics pipeline, render integration, asset loading, state/events and camera/controller architecture.
- `INTERACTION_SPEC.md` (planned): interaction states, sensor logic, secret bookshelf details.
- `ASSET_GUIDE.md` (planned): source provenance, LOD/texture compression and distribution.

Any disagreement affecting locked branding, main experience or camera/character travel requires explicit user resolution before authoring work crosses a review gate.

---

## 18 — Acceptance criteria / Definition of Done

### P0 acceptance checklist

- [ ] Character concept (front/side/back/three-quarter) explicitly approved.
- [ ] Original and distinctive hooded/masked cyber-streetwear silhouette.
- [ ] Character rig and material/source provenance validated.
- [ ] GLB import consistent with metre scale, +Y up, root at ground.
- [ ] Idle, walk, run, turns, transitions and stairs demonstrated.
- [ ] Physics collider aligned; no pass-through of structural world.
- [ ] Responsive keyboard control; Shift running; `E` interaction.
- [ ] Third-person camera: smooth follow, orbit, zoom and wall collision.
- [ ] Can enter shop, open bookshelf, descend and return upstairs.
- [ ] No animation/physics double translation or persistent foot sliding.
- [ ] No camera-initiated gameplay softlocks.
- [ ] Low/Medium/High does not break the controller/animation.
- [ ] Source of original DedDrop brand image remains unmodified.
- [ ] Recorded test evidence from actual browser and representative device.
- [ ] Required concept/form/runtime approvals recorded before release.

### Delivery artifacts after production authorization

1. `CHARACTER_SPEC.md` (this document, approved).
2. Character concept views and approval record.
3. Editable Blender source model with rig.
4. Final runtime `.glb` and character manifest.
5. Animation source, mapping and licensing manifest.
6. Verified movement/camera/collision configuration.
7. Runtime QA videos/screenshots and performance report.

---

## 19 — Open parameters requiring product-owner review

1. **Mask shape:** matte half-face fabric/tech mask is proposed; needs front/side concept approval.
2. **Character presence:** neutral silhouette proposed; no locked gender, age or facial identity.
3. **Accessory density:** minimalist by default; optional small utility clip or wrist device.
4. **Exact capsule/rig dimensions:** proposed 1.80m height and 0.30m radius need geometry tests.
5. **Controller and camera tuning:** all numerical values provisional until in-scene playtest.
6. **Animation sourcing:** original animation, licensed pack or motion capture/retarget approach undecided.
7. **Performance budgets:** to be set from representative hardware profiling.
8. **Feature depth beyond P0:** extra idles and full hand interaction may be moved between milestones by explicit approval.

### Final production recommendation

**Build a movement-and-camera validation prototype using a rigged proxy only after scope approval, then refine the hero character asset.** This reduces the risk of creating an expensive detailed character that cannot pass the bookshelf/stairwell or that looks wrong from the actual gameplay camera.

**End of `CHARACTER_SPEC.md` — Version 1.0, pending review.**

## 20 — V1.1 spatial change control

- The previously proposed `Y=-3.60m` HQ level was superseded by **proposed `Y=-5.20m`** after user approval of an actual under-bookstore, high-ceiling HQ.
- Provisional stair plan: **30 risers, 2×15 flights, nominal rise 0.173333m**, rearward upper flight, forward-facing return flight. Character capsule and camera must be tested with actual headroom/landings and overhead structure.
- The character's visual dimensions, capsule and camera boom are still **prototype parameters**, not independently signed-off geometric clearance.
