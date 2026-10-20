# ART CREATIVE — INTERACTION SPECIFICATION
## DedDrop Underground Interactive 3D Experience

| Metadata | Detail |
|---|---|
| Document | `INTERACTION_SPEC.md` |
| Version | **1.1 — P0/P1 and geometry coordination** |
| Status | **Draft — Pending Interaction & Gameplay Review** |
| Prepared | 20 October 2026 |
| Project | Art Creative / DedDrop |
| Intended repository | `Da-Rookie/Art-Creative` |
| Primary device | Desktop browser; keyboard + mouse |
| Proposed engine | React · TypeScript · Three.js · React Three Fiber · Rapier |
| References | `SCOPE.md` V2.1; `PRD.md` V1.1; `BLUEPRINT.md` V1.1; `WORLD_DESIGN.md` V1.1; `ART_DIRECTION.md`; `CHARACTER_SPEC.md`; `TECH_ARCHITECTURE.md` |
| Production method | Build 3D Game Rooms — gameplay-room adapter; Function → Form → Runtime gates |

> **AUTHORITY & STATUS:** Previously approved product decisions, the world continuity constraint, the third-person character, and the **unchanged uploaded DedDrop logo** remain authoritative. In this document **LOCKED** describes existing user-approved scope; **P0 / P1 / P2** describe priority; **PROPOSED** denotes a new implementation/detail that requires confirmation and real-runtime validation. This document is a design specification—not permission to code, spend on assets, change GitHub, or deploy.

---

## 01. Purpose and design philosophy

The interaction system turns the DedDrop world from a static 3D visualization into an explorable game-like environment. The player **moves, notices, approaches, activates, observes and continues** without changing to unrelated web pages.

Core design statement:

> **See a clue → approach it → receive an understandable prompt → perform one intentional action → witness a real world-state change → remain in control.**

Non-negotiable properties:

1. **Gameplay-first reality:** the player must physically traverse the shop, concealed opening and stairs; an interaction must not masquerade as a teleport.
2. **One source of truth:** interaction domain state, visual animation and physics collision must represent the same reality.
3. **Deterministic triggering:** pressing `E` once accepts one command; repeated key events do not duplicate animation, audio, telemetry or world state.
4. **Readable and discoverable:** prompts and environmental cues communicate when interaction is possible.
5. **Never trap the player:** return and recovery routes remain available; doors must not close on the avatar.
6. **Cinematic with player agency:** camera cues and sound enrich the reveal but must be short, optional/skippable and compatible with reduced-motion settings.
7. **Brand integrity:** the original DedDrop artwork is displayed intact; no interaction recreates or modifies the logo.

### Out of scope

No combat, shooting, stealth, inventory, complex multi-stage puzzles, network intrusion, credential collection, multiplayer synchronization, long cutscenes or NPC dialogue trees in the first playable vertical slice.

---

## 02. Experience map and interaction beats

```mermaid
flowchart TD
  A[Street spawn] --> B[Walk through bookshop entrance]
  B --> C[Explore warm bookstore]
  C --> D[Discover unusual book at rear shelf]
  D --> E[Press E to activate hidden mechanism]
  E --> F[Bookshelf slides away]
  F --> G[Real structural passage becomes traversable]
  G --> H[Descend staircase]
  H --> I[DedDrop HQ reveal]
  I --> J[Inspect identity wall and explore rooms]
  J --> K[Return upstairs at any time]
  K --> C
```

| Beat | Interactive content | Tier | Essential result |
|---|---|---|---|
| Street | Navigate towards storefront | P0 | Player reaches an actual shop entrance |
| Bookshop entry | Pass through real door/open entry | P0 | No page reload or teleport |
| Bookshop browsing | Observe shelves; discover a clue | P0 | Secret target becomes understandable |
| Hidden book | Press `E` on valid focused target | **P0** | One opening command is accepted |
| Secret bookshelf | Moving shelf + synchronized blocker | **P0** | Opening visibly clears real aperture |
| Service passage | Walk into real vestibule | P0 | Character and camera remain collision-safe |
| Stairs | Walk down and back up | **P0** | No fall-through or control loss |
| HQ arrival | Discover the space and original logo | P0 | Brand is recognizable, path remains clear |
| Identity wall original image | Artwork automatically visible with full image/aspect | **P0** | No interaction required to see branding |
| Identity wall lore overlay | Optional `E` info/inspection prompt | **P1** | Extra lore never changes logo pixels |
| HQ terminals | Power/inspect fictional display | P1 | Self-contained world-only effects |
| HQ ambience | Spatial sound and select light reactions | P1 | Reinforces state and location |
| Extra lore/props | Posters, logbook, crate labels | P2 | Expanded environmental storytelling |

**P0 scope deliberately limits required active gameplay objects.** The hero interaction is the concealed book/shelf; navigable passage and stairs are traversal behaviors rather than repetitive press-to-use prompts.

---

## 03. Input and controls

### 03.1 Desktop control map

| Input | Context | Result |
|---|---|---|
| `W`, `A`, `S`, `D` | Playing | Camera-relative movement |
| Hold `Shift` | Playing and moving | Run |
| Mouse drag (or separately approved pointer lock) | Playing | Orbit camera |
| Mouse wheel | Playing | Zoom within safe limits |
| **`E` key-down** | Playing and focused target available | Interact once |
| `Esc` | Normal exploration | Pause/settings |
| `Space` | Active cinematic cue (PROPOSED) | Skip cinematic cue |
| `Esc` | Active cinematic cue | Exit cue/pause according to explicit priority rules |
| Settings menu | Paused | Quality, audio, sensitivity, reduced motion |
| `Reset position` | Recovery UI | Restore to last known safe navigation anchor |

A keyboard key being **held** must not count as repeated interactions: ignore keyboard auto-repeat and require release before accepting another `E` key-down. After focus is lost (tab blurred), clear latched input state.

### 03.2 Input priority

**Application mode takes precedence over world input:**

1. Critical loading/error → no gameplay commands; display progress/error.
2. Settings/modal open → UI consumes navigation keys; world `E` is disabled.
3. Cinematic in progress → skip control takes priority; interaction dispatch disabled until return.
4. Interaction animation lock (when applicable) → unsafe commands rejected.
5. Normal gameplay → `E` dispatches only to current valid target.

A paused game **must not** accidentally open the secret door when pressing `E` on a settings button.

### 03.3 Mobile policy

Mobile gameplay controls are **P2**. The architecture should allow future actions to originate from virtual joystick/touch buttons, but V1 P0 acceptance is desktop. Avoid displaying nonfunctional touch controls in production.

---

## 04. Interaction system architecture

### 04.1 Ownership boundaries

| System | Owns | Must not own |
|---|---|---|
| Input mapper | Normalized intent per frame, key-down de-duplication | Door state |
| Physics / player controller | Authoritative player pose, velocity, contacts | DOM prompt rendering |
| Candidate detector | Nearby target IDs and line-of-sight checks | Permanent world mutation |
| Interaction service | Guards, command acceptance, idempotency | Direct animation transform mutations |
| World state machine | Secret shelf/terminal states and allowed transitions | Raw keyboard events |
| Scene animation adapter | Visual progress of accepted world events | Independent gameplay truth |
| Collider coordinator | Moving obstruction / sensor sync | Standalone door state |
| Camera controller | Follow/orbit/occlusion and brief cinematic cues | Physics root |
| HUD / accessible UI | Prompt, hints, modal text, feedback | Collider movement |
| Audio director | Consent-aware ambience, spatial event sounds | State transition authorization |
| Zone/asset manager | Essential asset readiness and prefetch | Player movement authority |

**Single source of truth:** the world-state service decides accepted transitions; physics and visuals consume authoritative transition progress. Do not let a texture, GLB animation callback and Zustand reducer each invent different door positions.

### 04.2 Required command lifecycle

```text
INPUT
  ↓
INPUT FILTER (playing? key-down once?)
  ↓
CANDIDATE SELECTION (near? visible? loaded?)
  ↓
VALIDATION (enabled? state allows? correct zone?)
  ↓
ACCEPTED COMMAND (unique requestId)
  ↓
WORLD STATE TRANSITION (authoritative)
  ↓
SYNCHRONIZED ANIMATION + COLLIDER
  ↓
ONE-SHOT AUDIO / CAMERA / HUD FEEDBACK
  ↓
EVENT COMPLETION + NEXT AVAILABLE STATE
```

### 04.3 Proposed interaction data contracts

The following TypeScript types are **specification sketches, not implementation files**. Exact module APIs can be finalized in the coding architecture.

```ts
type ZoneId = "street" | "bookshop" | "passage" | "deddrop_hq";
type InteractionPriority = "P0" | "P1" | "P2";
type WorldDoorState =
  | "locked"
  | "available"
  | "opening"
  | "open"
  | "closing";

type InteractionKind =
  | "inspect_hidden_book"
  | "use_secret_return_switch"
  | "inspect_deddrop_wall"
  | "toggle_demo_monitor"
  | "inspect_environment_note";

interface InteractionTarget {
  id: string;
  kind: InteractionKind;
  zoneId: ZoneId;
  priority: InteractionPriority;
  anchorWorld: readonly [number, number, number];
  maxDistanceMeters: number;
  focusConeDegrees?: number;
  requiresLineOfSight: boolean;
  enabledWhen: string; // declarative guard key, not eval'd code
  labelKey: string;
  loadingDependencyIds?: readonly string[];
  feedbackId?: string;
}

type GameCommand =
  | { type: "INTERACT"; targetId: string; requestId: string }
  | { type: "CINEMATIC_SKIP" }
  | { type: "RESET_TO_SAFE_SPAWN" };

type RejectReason =
  | "paused"
  | "too_far"
  | "blocked_los"
  | "not_loaded"
  | "busy"
  | "invalid_state"
  | "no_target"
  | "already_handled";

type DomainEvent =
  | { type: "SECRET_CLUE_DISCOVERED"; atMs: number }
  | { type: "SECRET_DOOR_OPENING"; atMs: number }
  | { type: "SECRET_DOOR_OPENED"; atMs: number }
  | { type: "SECRET_DOOR_FAILED"; atMs: number; reason: string }
  | { type: "ENTERED_ZONE"; atMs: number; zone: ZoneId }
  | { type: "INTERACTION_REJECTED"; atMs: number; targetId: string; reason: RejectReason }
  | { type: "MONITOR_TOGGLED"; atMs: number; targetId: string; enabled: boolean };
```

`atMs` means **game elapsed time**, not wall-clock time or a server timestamp. Persist event IDs or a bounded handled-request set only as needed for session idempotency; do not grow an unbounded in-memory log.

### 04.4 Fixed-step contract

Sample input at frame boundary. Validate/mutate the world on the fixed simulation tick; drive authoritative collision and animation progress consistently. The visual render loop may interpolate transforms, but physics must never rely on a specific 60 FPS render cadence.

---

## 05. Candidate discovery and focus selection

### 05.1 Eligibility rules

An object is interactable only when:

- Player is in a playable mode.
- Target is registered, enabled, and its critical assets are ready.
- Player-target 3D distance is within target-specific range.
- Required line of sight is unobstructed by structural geometry.
- Any required story/world-state guard is satisfied.
- Only one focused target receives the primary `E` prompt.

### 05.2 PROPOSED prototype tuning

| Parameter | Proposed initial setting | Status |
|---|---|---|
| General interaction distance | `1.6 m` | PROPOSED; aligned with Character Spec |
| Hidden book range | `1.2–1.6 m` | PROPOSED |
| Target focus cone | `≤35°` around camera centre or player attention ray | PROPOSED |
| Focus dwell | `~0.10–0.20 s` smoothing | PROPOSED |
| Prompt fade | `~0.10–0.18 s` | PROPOSED |
| Interaction command debounce | One accepted `E` key-down per discrete press | Required |
| LOS origins | Camera/upper-body attention position to target anchor | Prototype validation |

Avoid a focus system that requires pixel-perfect cursor placement on a tiny book spine while controlling the camera. A larger authored interaction volume may select the concealed book while still displaying feedback at its exact location.

### 05.3 Prioritization when objects overlap

1. Closest **valid** story-critical P0 target within view.
2. Closest available non-story target with a clear screen-space focus.
3. Most recently focused target if still valid (small hysteresis prevents flicker).
4. Otherwise no target and no `E` prompt.

Target registry order must not accidentally determine choice. When priorities and distances tie, resolve with a stable ID ordering. Never accept an interaction on an object that is behind an opaque wall.

### 05.4 Activation and highlight

Use a subtle contextual label/marker near the selected object and, optionally, a gentle material/emissive emphasis **on the environment prop**, not on the locked DedDrop artwork. Never obscure the book spine with a huge badge or bright halo.

---

## 06. Interaction inventory and stable IDs

IDs remain fixed across authored Blender metadata, runtime registry, state events and tests.

| Interaction ID | Zone | Trigger / Behavior | Priority | Initial state |
|---|---|---|---|---|
| `shop.hidden_book_01` | `bookshop` | Investigate/activate concealed mechanism | **P0** | Disabled until clue becomes discoverable |
| `shop.secret_bookshelf_01` | `bookshop` | Animated passage blocker; activated indirectly | **P0** | Closed, collider blocks |
| `passage.stair_entry` | `passage` | Traversal marker/sensor, no `E` required | **P0** | Navigation ready on load |
| `hq.identity_wall` | `deddrop_hq` | Show original unmodified image passively | **P0** | Always visible from meaningful arrival view |
| `hq.identity_wall_lore` | `deddrop_hq` | Optional lore overlay separate from image | **P1** | Available in range |
| `hq.command_terminal_01` | `deddrop_hq` | Toggle fictional monitor content | P1 | Idle/off or ambient |
| `hq.server_status_panel_01` | `deddrop_hq` | Read noninteractive server-status fiction | P1 | Available |
| `hq.lore_note_01` | `deddrop_hq` | Open brief fictional log panel | P2 | Available |
| `passage.secret_return_01` | `passage` | Reopen shelf from the inside **if closing is enabled** | Conditional P0 | Not required if shelf stays open |

`street.bookshop_main_entrance` is a **walk-through opening for the first slice**, not an unnecessary `E` action. A manually animated storefront door may be added later without blocking the essential route.

**Proposed target naming rule:** `<zone>.<object_function>_<two-digit-index>`; keep names stable and document remapping if GLB nodes use alternative names.

---

## 07. Discoverability of the hidden book

### 07.1 Design intent

The player notices a plausible, slightly unusual book in the rear of the shop. This is a light environmental discovery, **not a complex puzzle**. The bookshop remains credible from the front; the DedDrop logo must not appear on the public storefront.

### 07.2 PROPOSED P0 clue sequence

1. As the player explores the back-right shop aisle, entering the **rear-shelf discovery volume** reveals a gentle visual clue (slight wear mark, unusual book placement or soft sound).
2. Once the discovery volume is entered **and critical mechanism assets are ready**, emit one `SECRET_CLUE_DISCOVERED`.
3. Transition mechanism from `locked` to `available`.
4. If the player focuses the highlighted book within range/LOS, display `E — Inspect unusual book` or equivalent concise wording.
5. **One intentional `E` press** activates the reveal. Do not force a second press simply to complete an invisible permission state.

The clue volume may be entered repeatedly; the discovery event must be idempotent for the session.

**Pending review:** visual clue style, target book placement and the exact prompt copy. Do not resolve these by building a hard puzzle gate without explicit approval.

### 07.3 Alternative discovery mechanism

A manual “inspect shelf” step can be considered in a future revision, but it must not be silently added to V1 P0. Test users should be able to discover the interaction without instructions from a developer.

---

## 08. Secret bookshelf state machine — P0 hero mechanic

### 08.1 Authoritative states

```mermaid
stateDiagram-v2
    [*] --> locked
    locked --> available: SECRET_CLUE_DISCOVERED
    available --> opening: valid INTERACT + readiness check
    opening --> open: fully clear + collider verified
    opening --> available: failure + safe reset
    open --> closing: explicit close / future option
    closing --> available: completely closed + occupancy safe
    closing --> open: unsafe close / cancelled
```

**Default V1 behavior — PROPOSED:** after the bookshelf opens, **it remains open** until a deliberate world reset or page reload. This avoids player trapping and unnecessary door-state complexity. No automatic closing timer is authorized in V1.

### 08.2 State obligations

| State | Shelf visual | Passage collider | Player access | Input |
|---|---|---|---|---|
| `locked` | Fully closed | Blocks passage | No | Book target undiscoverable |
| `available` | Closed | Blocks passage | No | `E` may start mechanism |
| `opening` | Moving on guide track | Conservatively synchronized | No until clearance verified | Repeated `E` rejected |
| `open` | Completely clear of opening | No blocker in player lane | Yes, two-way | Door no longer accepts open command |
| `closing` (future) | Moving toward closed | Collision cannot trap avatar | Guarded by occupancy check | Reject unsafe closure |

### 08.3 Proposed mechanical action

- A distinctive rear-shelf book serves as the interaction target.
- Small book displacement triggers mechanical clunk and a short delay.
- The **whole shelf**, including books and hardware, slides sideways on an authored guide rail.
- Actual structural wall opening exists behind it; the visual shelf moves to expose this opening.
- The shelf must not intersect neighboring shelves, walls, props or player body while moving.
- A service vestibule behind the opening creates physical spatial depth, not a black portal texture.

**PROPOSED timing:** `0.25–0.50 s` trigger/reaction, then `~2.0–3.0 s` shelf translation. These are cinematic tuning candidates, **not guaranteed final durations**.

### 08.4 Collider/animation synchronization

The door system owns a single normalized progress `p ∈ [0,1]` and maps it to both:

- Mesh transforms / authored animation seek time.
- Kinematic blocking collider position/shape (as applicable).

Passage may become traversable **only after** collision and geometry confirm a free path. At completion, compare clear opening width/height and player capsule clearance.

**Forbidden implementation pattern:** `setTimeout()` removes the wall blocker while the visible shelf is still obstructing the door. Also forbidden: leave a static wall collider behind a visibly open shelf.

### 08.5 Scene asset contract

| Semantic part | Proposed identifier | Function |
|---|---|---|
| Structural opening | `shop.secret_aperture_01` | Approved Boolean-cut real opening |
| Animated shelf visual | `shop.shelf_visual_01` | Grouped books, wood, tracks |
| Animated shelf collider | `shop.shelf_collider_01` | Physical occupancy blocker |
| Interaction marker | `shop.hidden_book_01` | User input anchor |
| Reveal animation | `anim.secret_bookshelf_slide` | Deterministic seekable clip |
| Audio source | `audio.bookshop_secret_reveal` | Spatial mechanical one-shot |
| Zone preloader | `zone.passage` | Ensures stair/floor ready |
| Recovery safe anchor | `spawn.bookshop_rear_safe` | Safe player position if transition fails |

### 08.6 Critical readiness and fail-safe guards

Do **not** begin opening before the transition route’s critical geometry/collision has loaded. If a critical dependency fails, show an accessible short message and keep the player in a valid state.

On animation or collider failure:
- Stop accepting new opening commands.
- Retain safe collision (never allow a fall into missing space).
- Display an actionable “Area not ready — retry” message.
- Reset/reconcile mechanism only from a known safe occupancy state.
- Record a development diagnostic with target ID, world state and error reason.

### 08.7 Future close behavior (P1/P2, not default)

If a close sequence is later approved:
- Interior return switch exists.
- Player + camera/character animation envelope cannot occupy the closing sweep.
- Closing is blocked or deferred when an occupancy sensor is active.
- After a safe cancel, authoritative state is `open`, not visually closed/physically open.
- Reset and reload behavior documented.
- Full return-path QA required.

---

## 09. Character interaction animation

### 09.1 P0 implementation

The core interaction must function with a prompt and mechanical reaction even if bespoke hand IK is not ready. Do not delay the playable vertical slice on an imperfect hand-reaching pose.

### 09.2 P1 animation enhancement

A short `interact_reach` upper-body animation moves a gloved hand toward the book. Requirements:

- A named hand target marker authored in the scene.
- Skeletal layer blending with idle locomotion.
- Grounded foot position and correctly aligned reach.
- No arm crossing through shelf geometry or enlarged hitbox.
- The event triggers at a meaningful animation marker or confirmed interaction acceptance.
- Animation failure **cannot prevent** the door state from behaving safely.

The animation is presentation; the world command, not the character visual skeleton, is the authority for whether the mechanism opens.

---

## 10. Passage, staircase and zone transitions

### 10.1 True traversable space

Moving through the secret doorway and descending the stair does **not** issue a “change scene/page” command that teleports the player. The same persistent R3F Canvas and Rapier physics world remain active.

### 10.2 Zone state changes

- `bookshop` → `passage` when authoritative player capsule crosses the passage sensor.
- `passage` → `deddrop_hq` when the avatar crosses the HQ threshold.
- Reverse transitions must work and update ambient audio/culling/streaming accordingly.

### 10.3 Asset-streaming readiness

Approaching the rear shelf should begin passage prefetch. Do not unload collision underneath the character or open a route into a zone that lacks floor, staircase collider or critical geometry.

**Proposed readiness phases:**
`NOT_REQUESTED → PREFETCHING → ESSENTIAL_READY → FULLY_RENDERED`.

Optional decals or secondary monitors may stream later; **essential navigation and structure must already exist**.

### 10.4 Stair rules

- Movement is continuous at human scale; no artificial character shrink/teleport.
- Walk, run, stop, reverse and turn on landings without fall-through.
- Camera enters collision-aware tight-space mode as needed.
- Physically valid service railings, landings and openings exist.
- Stair crossing may trigger lighting/ambience transitions, but **not** a gameplay lock.

### 10.5 Two-way navigation

Player must be able to return from HQ to street. The primary P0 shelf is proposed to remain open, allowing immediate return. “Return” does not mean a menu-only reset button.

---

## 11. Cinematic camera events and skip rules

### 11.1 Cinematic targets

| Event | Tier | Presentation |
|---|---|---|
| First opening of secret shelf | P1 | Brief subtle camera focus/slow pan toward actual aperture |
| First descending stair reveal | P1 | Optional glance toward cyan-lit corridor |
| First HQ entry | P1 | Short reveal toward original DedDrop hero wall |
| Return trip | P0 | Do not replay forced cinematics |

### 11.2 Player agency rules

- Only optional P1 presentation may briefly override follow-camera mode.
- **PROPOSED** duration `~1.5–3.0 s` per moment; no lengthy unskippable cutscene.
- `Space` skips to a safe follow camera without changing physics player position.
- `Esc` priority follows application mode; pausing during a cinematic must not leave the camera in a stuck mode.
- On completion/skip/blur/error, restore camera/controller state deterministically.
- Reduced-motion preference minimizes or removes forced camera paths, shakes, strobe/glitch effects.

### 11.3 No fake reveal

The camera may be directed to the HQ but must reveal the real loaded geometry and the unmodified DedDrop logo; never substitute a composited 2D image for the underground scene.

---

## 12. DedDrop HQ identity wall — P0 brand display; P1 optional lore

### 12.1 Logo integrity — LOCKED

The original user-uploaded DedDrop image is the **canonical artwork**, including its full rectangular composition, black background, skull/envelope, graffiti, cyan/magenta paint and lettering.

| Property | Required value |
|---|---|
| Source file | `1792451569913.jpeg` |
| Resolution | `1536 × 858 px` |
| SHA-256 | `b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f` |
| Proposed repo path | `public/assets/brand/deddrop/deddrop-logo-original.jpeg` |
| Display mapping | Whole image, proportional aspect ratio, no crop |

**Never:** redraw, modify pixels, isolate skull, change letters, retype, recolor, regenerate with AI, crop, distort, export a simplified icon or apply glitch filters that materially change the artwork itself.

External world lighting, wall structure, signage frames and surrounding visual effects may enhance the space; the actual artwork texture remains unchanged. The image is not to be displayed on the outward-facing public bookshop.

### 12.2 P1 optional inspection (P0 is passive logo display)

**P0:** original logo must be visible immediately upon reaching the HQ (no `E` required). **P1 option:** approach the HQ focal wall → prompt `E — Learn about DedDrop` → a brief lore overlay **outside the logo image**. The information modal never replaces, recolors or animates a reinterpreted logo.

The first HQ reveal remains legible even if the player never presses `E`.

---

## 13. HQ terminal and monitor interactions — P1

### 13.1 Fictional terminal behavior

- Approaching a readable monitor presents a focused prompt.
- `E` toggles between ambient screensaver and a fictional DedDrop network-status/demo screen.
- Screen contents are **worldbuilding graphics only**, with no actual access to systems, scanning, intrusion or data extraction.
- Audio remains subtle and respects mute.
- Terminal does not need a long typing animation for P1.
- Toggle state belongs to world state; graphics/texture reflect it.

### 13.2 Proposed terminal states

`off/ambient → booting → active → ambient`

| Event | Guard | Feedback |
|---|---|---|
| `MONITOR_ACTIVATE` | Player within range, terminal ready, not booting | Short boot visual/audio |
| `MONITOR_BOOT_COMPLETED` | Current state `booting` | Show fictional dashboard |
| `MONITOR_DEACTIVATE` | State `active` | Fade back to ambient |
| Repeated `E` during boot | Busy | Ignore or show minimal feedback |

Text on 3D monitors should remain readable from normal interaction distance; do not rely solely on microscopic glyphs. Provide optional accessible HTML summary/modal for any required information.

### 13.3 Other objects

P2 inspection props may show short notes, imagery, fictional logs or ambient status. Keep content consistent with DedDrop; do not require players to inspect every prop to complete the core journey.

---

## 14. HUD, prompts, feedback and accessible UI

### 14.1 Presentation rules

- HTML/React overlay for accessible text and input, not exclusively painted-on 3D text.
- Context prompt anchored sensibly to relevant object/screen position, clamped inside viewport.
- One primary prompt at a time.
- No unsolicited full-screen HUD obscuring bookstore mystery or HQ logo.
- Contrast and readability across warm wood and dark neon backgrounds.
- Localizable keys and prompt labels.

### 14.2 Suggested prompt microcopy

| Context | Prompt (EN, proposed) | Indonesian alternative |
|---|---|---|
| Hidden book | `E · Inspect unusual book` | `E · Periksa buku aneh` |
| Busy mechanism | `Opening hidden passage…` | `Membuka akses rahasia…` |
| Passage not ready | `Passage loading…` | `Lorong sedang dimuat…` |
| HQ wall | `E · About DedDrop` | `E · Tentang DedDrop` |
| Terminal P1 | `E · Activate terminal` | `E · Aktifkan terminal` |
| Return path | `Return to the bookshop` | `Kembali ke toko buku` |

**Final interface language:** not yet locked; avoid producing both simultaneously on-screen unless a language selector is introduced.

### 14.3 Feedback classes

1. **Success:** mechanical motion, spatial audio, short prompt change.
2. **Unavailable:** concise reason, no animation.
3. **Loading:** explicit waiting state, no opening into missing space.
4. **Cancelled/skipped:** camera/controller safely restored.
5. **Critical failure:** non-silent recoverable error UI.

Accessible labels and keyboard focus must work even if the 3D view is not usable temporarily.

---

## 15. Audio and atmosphere interaction

| Zone/event | Recommended response | Tier |
|---|---|---|
| Enter bookshop | Warm interior sound bed, surface footsteps | P1 |
| Discover hidden clue | Almost imperceptible environmental cue | P1 |
| Pull/activate book | Mechanism click/clunk | P1 |
| Sliding bookshelf | Spatial wood/rail movement sound synced to progress | P1 |
| Descend stairs | Gradual ambience crossfade toward ventilation/electronics | P1 |
| Enter HQ | Controlled electronic hum and workstation activity | P1 |
| Activate fictional monitor | Quiet UI chirp / boot sound | P1 |

**Audio-consent invariant:** browsers may block autoplay. Gameplay continues silently until the user has interacted/granted an audio context start. No required interaction depends on hearing a sound; hints are also visual/textual.

Do not layer constant loud glitch noise or indiscriminate bass that obscures important cues.

---

## 16. Lighting and effects as interaction feedback

Lighting is environment-owned. Gameplay may request named fixture presets rather than editing random point lights directly.

**Named cues (PROPOSED):**
- `shop.warm_normal`
- `shop.secret_opening_practicals`
- `passage.transition_cool`
- `hq.arrival_reveal`
- `hq.monitor_active`

Keep baked lighting the baseline where appropriate and use restrained dynamic accents. Interactive state must not depend on GPU-intensive light changes that fail on Low preset.

**Reduced motion:** suppress strobing/neon glitches, rapid camera shifts and strong screen shakes. Normal interactions must remain fully functional.

---

## 17. Pausing, interruption, recovery, replay

### 17.1 Pause and focus loss

- `Esc` opens menu; stop gameplay input while preserving valid world state.
- Pause freezes/tames fixed-step gameplay simulation consistently.
- On tab hide/focus loss, prevent physics catch-up leaps and clear held keys.
- Re-entering play does not issue stale `E` commands.

### 17.2 Interruptions mid-door

- A paused door does not visually continue sliding while its collider remains frozen.
- On resume, both systems advance from a consistent progress value.
- If visual/collider sync is lost, safely stop/reconcile and present a recoverable error.
- Avoid using wall-clock timers as the door’s authoritative progress.

### 17.3 Recovery anchors

- `spawn.street_entrance`
- `spawn.bookshop_front_safe`
- `spawn.bookshop_rear_safe`
- `spawn.passage_landing_safe`
- `spawn.hq_entry_safe`

These are **proposed logical IDs**; actual coordinates must come from the approved geometry/WorldLayout. Safe anchors need ground/capsule/camera clearance verification and cannot be placed in opening sweep volumes.

### 17.4 Persistence

V1 session world state remains in memory. A page refresh may reset the door to closed at the initial game state; document this visibly where needed. Graphics/audio preferences may persist locally. No server account/save-game system required.

### 17.5 Replay behavior

A newly started session can replay the secret mechanism. Within one continuous session, after it is open, approaching the book should **not** replay audio, duplicate score/events or force the shelf to close.

---

## 18. Determinism, event sequencing and synchronization

### 18.1 Rejected command invariants

A command may be rejected as `paused`, `too_far`, `blocked_los`, `not_loaded`, `busy`, `invalid_state`, `no_target`, or `already_handled`. Rejected commands do not mutate mechanism state or play success audio.

### 18.2 Sequence contract

```mermaid
sequenceDiagram
    participant P as Player Input
    participant D as Candidate Detector
    participant I as Interaction Service
    participant W as World State
    participant R as Rapier Physics
    participant V as 3D Visuals
    participant A as HUD/Audio/Camera
    P->>D: E pressed once
    D->>I: focused target + requestId
    I->>W: validate story and readiness guards
    alt accepted
        W-->>I: transition available -> opening
        W->>R: authoritative movement/collider progress
        W->>V: animate same progress
        W->>A: opening feedback
        R-->>W: aperture traversal validated
        W-->>A: open / passage ready
    else rejected
        I-->>A: contextual reason, no success feedback
    end
```

**Ordering rule:** domain acceptance first; visuals/physics follow. Render interpolation must not grant access before collision says traversal is safe. Scene children may subscribe to event/state projections but cannot independently transition the mechanism.

### 18.3 Stable event telemetry (development)

Suggested structured debug fields: `requestId`, `elapsedMs`, `playerZone`, `playerPose`, `targetId`, `distanceMeters`, `lineOfSight`, `preState`, `decision`, `postState`, `assetReadiness`, `shelfProgress`, `colliderClearance`. Omit private telemetry or external analytics in V1 unless separately approved.

---

## 19. Proposed folder and manifest mapping

**This is documentation only; do not create these folders until explicitly authorized.**

```text
src/
  game/
    interactions/
      registry/
        targets.ts
        prompts.ts
      services/
        candidateDetector.ts
        interactionService.ts
      state/
        interactionState.ts
        secretBookshelfMachine.ts
      events/
        domainEvents.ts
        eventDispatcher.ts
      components/
        InteractionPrompt.tsx
      tests/
        interactionGuards.test.ts
        secretBookshelfMachine.test.ts
    world/
      bookshop/
        SecretBookshelf.tsx
      passage/
        PassageTriggers.tsx
      hq/
        HQIdentityWall.tsx
        DemoTerminal.tsx
    physics/
      collisionLayers.ts
    camera/
      cameraModes.ts
    audio/
      cues.ts
docs/
  INTERACTION_SPEC.md
  WORLD_DESIGN.md
  CHARACTER_SPEC.md
  TECH_ARCHITECTURE.md
```

### Manifest/source mapping

| Asset field | Required content |
|---|---|
| `id` | Stable logical ID |
| `zoneId` | Street/bookshop/passage/HQ |
| `interactionType` | Kind from the validated registry |
| `anchorWorld` | Position derived from approved WorldLayout |
| `maxDistanceMeters` | Validated gameplay range |
| `requiresLineOfSight` | Boolean |
| `animationClipId` | Only for animated objects |
| `colliderId` | Matches actual physics blocker, if present |
| `audioCueId` | Optional source |
| `readinessDependencies` | Critical asset IDs |
| `promptLabelKey` | Localized accessible copy |
| `priority` | P0 / P1 / P2 |
| `provenance` | Source, license and approvals |

Avoid ambiguous object names such as `Cube.033`, `ArmatureAction.004` or `Trigger1` in runtime contracts.

---

## 20. Verification and test matrix

### 20.1 P0 end-to-end cases

| Test ID | Scenario | Pass condition |
|---|---|---|
| INT-001 | Walk from street into bookshop | No page/Canvas remount or teleport |
| INT-002 | Enter rear discovery area | Clue becomes discoverable once |
| INT-003 | Aim at hidden book within range | Correct focused prompt |
| INT-004 | Press `E` once | Exactly one accepted opening command |
| INT-005 | Hold `E` | No repeated action |
| INT-006 | Double-tap `E` while shelf moves | Duplicate blocked; no event/audio doubling |
| INT-007 | Try `E` outside allowed distance | Rejected without world mutation |
| INT-008 | Try `E` through opaque wall | LOS rule rejects |
| INT-009 | Try `E` while settings modal open | UI captures key; world unchanged |
| INT-010 | Watch shelf reveal | Visible shelf and collider stay synchronized |
| INT-011 | Walk into shelf during opening | Player blocked until actual safe clearance |
| INT-012 | Walk through after `open` | No invisible obstruction |
| INT-013 | Descend stair and turn on landing | No collision failure, clipping or teleport |
| INT-014 | Walk into HQ | Zone sensor/event fires, true scene continuity |
| INT-015 | View original logo in first HQ arrival shot | Logo visible unchanged without interaction; optional lore remains P1 |
| INT-016 | Return from HQ upstairs | Fully walkable reverse route |
| INT-017 | Return to bookshop shelf while open | No unexpected reclose/retrigger |
| INT-018 | Lose browser focus then resume | No stale action or physics jump |
| INT-019 | Error during passage prefetch | Safe block + meaningful retry; no missing floor |
| INT-020 | Pause while shelf moves | Animation/collider state resumes coherently |
| INT-021 | Force player recovery | Safe anchored reset, no world softlock |
| INT-022 | Change graphics quality mid-exploration | Identical interaction/collision behavior |
| INT-023 | Test tight third-person camera | No wall penetration at hidden opening/stairs |
| INT-024 | Refresh page (new session) | Documented, coherent initial state |

### 20.2 P1 and P2 cases

| Test ID | Scenario | Pass condition |
|---|---|---|
| INT-025 | Activate HQ demo terminal | Fictional screen shows correct state |
| INT-026 | Press `E` while terminal booting | No duplicated boot command |
| INT-027 | Mute audio before opening shelf | Interaction fully playable silently |
| INT-028 | Skip HQ reveal cinematic | Follow camera and controls restored |
| INT-029 | Enable reduced-motion option | Camera/glitch effect reduced; gameplay unchanged |
| INT-030 | Close mechanism in future variant | Player occupancy prevents trapping; return switch reachable |

### 20.3 Visual/geometry gate criteria

- Real door and window apertures generated with verified wall Booleans.
- Shelf movement path does not intersect player, props or shell.
- Static wall and moving collider geometry align.
- Stair landing and ceiling clearance measured from the actual runtime camera.
- No false doors, invisible walls, floating interaction markers or misleading objects.
- Gameplay UI can be read against the full scene and at responsive desktop viewports.

### 20.4 Performance and reliability gate criteria

- Measure interaction input-to-feedback latency and command dispatch stability.
- Evaluate animation/collider sync across multiple render framerates and dropped frames.
- Test Low/Medium/High presets in dense HQ and narrow stairs.
- Confirm memory/event subscriptions do not accumulate on repeated zone crossings.
- Ensure return route and safe anchors work after long sessions.
- No fabricated universal FPS guarantee; record actual measured performance by device.

### 20.5 Required evidence

1. Screen recording of entire street → store → mechanism → stairs → HQ → return journey.
2. UI prompt and interaction focus screenshots at in-range/out-of-range cases.
3. Physics-debug overlays showing door collider during opening.
4. Actual browser capture of cinematic exit/skip and camera-space geometry.
5. Tests/logs demonstrating one accepted command per user press.
6. Hash/aspect validation of the user-provided DedDrop logo.
7. Failure-path captures showing safe reload/retry behavior.

---

## 21. Acceptance gates aligned to Build 3D Game Rooms

### Function Gate — before expensive asset creation

- Interaction inventory approved.
- Door/passage mechanism and clue visibility approved.
- Structural opening schedule, stair layout and return path reviewed.
- Camera/character movement envelope and interaction distances reviewed.
- Floor plans/wall elevations/cutting masks and target anchors documented.
- Asset-generation budget agreed; no paid Meshy job before explicit approval.
- **Gate state: pending.**

### Form Gate — before production runtime exports

- Structural mesh thickness and valid Boolean aperture.
- Moving shelf geometry, animation track and collision proxy consistent.
- Scriptable, repeatable interact anchor placement.
- Blender scene reviews from multiple views including ceiling and opening.
- Character clearance and mounted prop contact checks.
- **Gate state: pending.**

### Runtime Gate — before deploy

- Actual React Three Fiber/Rapier build works in target browsers.
- Interactive door reliably changes rendered and physical state.
- Character can traverse and return with one persistent world.
- Logo fidelity validated from canonical file.
- Error, pause, quality settings and control restoration tested.
- Recorded performance and stakeholder sign-off.
- **Gate state: pending.**

A failed gate **blocks** dependent production steps. Render-only previews cannot substitute for an interactive browser test.

---

## 22. Requirement traceability

| Requirement | Source | Implementation owner | Verification |
|---|---|---|---|
| Third-person character, `E` interaction | PRD FR-002/003/007; Character Spec | Input / player / interaction systems | INT-003/004 |
| Real secret door and stairs | PRD FR-008/009/010; World Design | World state / Blender shell / Rapier | INT-010–016 |
| One persistent 3D world | PRD / Technical Architecture | R3F runtime / zone manager | INT-001/014 |
| Cinematic interaction feel | Blueprint / Art Direction | Camera / audio / environment | INT-028/029 |
| Exact logo image | Explicit user approval; PRD; Art Direction | Brand asset / scene display | INT-015 + SHA-256 |
| Low/Medium/High parity | PRD FR-014; Technical Architecture | Settings / rendering | INT-022 |
| Return and recovery | World Design / Technical Architecture | World state / navigation / physics | INT-016/021 |
| Optional fictional monitors | PRD FR-017 | HQ interaction / graphics | INT-025/026 |

**Approval precedence:** Explicit locked user decisions → Scope Revision V2 → approved Blueprint → approved PRD → approved Technical Architecture / World Design / Character Spec / Art Direction → this interaction specification. Any discovered conflict goes through change review; the code cannot silently override a locked requirement.

---

## 23. Decisions pending confirmation

1. **PROPOSED:** One `E` press on the hidden book opens the shelf once the rear-area clue is discovered; no full puzzle chain.
2. **PROPOSED:** The mechanism is a **side-sliding bookshelf**, not a hinged door. Actual travel direction and track must fit engineered room geometry.
3. **PROPOSED:** The shelf stays open during V1. Auto-closing and return switch are deferred.
4. **PROPOSED:** General interaction radius ~`1.6 m`, focused target selection, camera-friendly attention volume.
5. **PROPOSED:** Store entrance is an ordinary walkable opening and not a mandatory press-to-enter UI.
6. **PROPOSED:** Cinematic cues are P1/skippable; `Space` skip.
7. **REVISED:** Original logo display is **P0** and always visible; **any lore pop-up is P1**; monitor toggles remain P1.
8. **PROPOSED:** Exact prompt language, focus visuals and audio cues require runtime usability testing.
9. **REQUIRES ENGINEERING REVIEW:** Actual door opening width, stair dimensions, moving-shelf sweep and camera clearance from `WORLD_DESIGN.md`.
10. **REQUIRES COMPLIANCE REVIEW:** Rights and provenance for the supplied DedDrop image before commercial public release.

---

## 24. Definition of Done

`INTERACTION_SPEC.md` is **ready for approval** when the stakeholder accepts the P0/P1 boundaries, single-press shelf reveal, no-trap return rule, player-camera interaction scheme, and minimal HQ interactions.

The interaction feature set itself is **implemented and done** only when: a real, rigged third-person player enters the vintage bookstore; sees a discoverable book; presses `E` once; watches a synchronized bookshelf reveal a real opening; walks downstairs into the DedDrop HQ; sees the **unaltered original logo**; explores and safely returns—all inside one functional browser-based 3D world, with recorded state/physics/runtime tests and appropriate approval gates.

**Document status:** `DRAFT — Pending Interaction Review`  
**Repository status:** This document has not been committed or pushed.  
**Recommended next artifact:** `ASSET_GUIDE.md` / production asset manifest and 3D modeling standards; `PERFORMANCE_BUDGET.md` after benchmark-driven profiling.

---

**End of INTERACTION_SPEC.md — v1.0**

## 25. V1.1 corrected physical and interaction dependencies

- **Under-store spatial truth:** Bookshop `Y=0`, HQ **proposed** `Y=-5.20m` and X/Z footprint `[-11,11]×[-1,18]`, with entry from the **returning lower staircase near Z≈18**. Zone boundaries must be determined from real collider/sensor geometry, not merely names.
- **Stair readiness:** A 30-riser / two-flight U-return concept is proposed; the second flight reverses toward the store. Prefetch and ground colliders cannot be unloaded during ascent/descent. Headroom/sweep must be validated.
- **Scope correction:** P0 is original DedDrop wall image (passively visible). The `E`-activated information overlay is P1 and not needed to complete the walk-through.
- **Authority confirmation:** Fixed-tick mechanism state/progress exclusively governs render and physics; no `Visual → Physics` instruction is allowed to toggle the passage.
- **Pending approval:** The exact book-lever, side-slide mechanic, shelf-keeps-open policy and `E` prompt wording remain proposals pending a specific Function/interaction review.
