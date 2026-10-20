# ART CREATIVE — PROJECT BLUEPRINT V1.1
## DedDrop: Interactive Underground World

| Field | Value |
|---|---|
| File | `docs/BLUEPRINT.md` |
| Version | **1.1 — Reconstructed Consolidated Draft** |
| Status | **DRAFT — Detailed blueprint approval pending** |
| Prepared | 20 October 2026 |
| Parent authority | Explicit user decisions → [`SCOPE.md`](./SCOPE.md) → [`PRD.md`](./PRD.md) |

> **Provenance:** Reconstructed from the earlier conversation blueprint summary and subsequent specifications because an exact standalone source blueprint was not present. This is a **revised, reviewable blueprint**, not a verbatim archived edition. Numeric engineering values are PROPOSED.

## 1. North star

Create a memorable, playable, AAA-*inspired* browser experience. A masked operative begins on an evocative urban street, passes through an intimate bookstore, discovers a false shelving unit, descends functional U-turn stairs, and reaches a vast high-ceilinged basement that belongs to the fictional DedDrop collective.

The emotional transition is deliberate: **everyday → curiosity → secrecy → reveal → free exploration**. The three spatial scenes form **one continuous world**, not three different navigation pages or a teleport portal.

## 2. World topology and revised concept geometry

```text
+Z into property; +Y up
STREET at Y=0, Z=-9..0
  → BOOKSHOP at Y=0, X=-6..+6, Z=0..18
  → HIDDEN SHELF at rear / Z≈18
  → VESTIBULE, +Z toward stair
  → STAIR FLIGHT 1 moving +Z to Y≈-2.6
  → TURN LANDING
  → STAIR FLIGHT 2 moving -Z to Y=-5.2
  → BASEMENT REAR ENTRY near Z≈18
  → HQ occupying X=-11..+11, Z=-1..18 at Y=-5.2
      → central command beneath the bookstore
      → left workstations, right server bank, lounge
      → full original logo at far forward wall Z≈-1
```

**Locked topology:** The HQ is **under** the bookstore. **Proposed blockout:** 22×19m HQ, 4.4m clear height, floor Y=-5.2m, 0.8m reserved upper construction gap, 30 risers/2 flights. The quantitative solution is not yet a certified geometrical staircase or a passed Function Gate; see [`WORLD_DESIGN.md`](./WORLD_DESIGN.md).

### Spatial truth rules

- Structures have continuous floors, real wall/ceiling thickness and deliberate Boolean-cut door/window/stair openings.
- Doorways have a destination, real thresholds and collision clearances.
- Stair return geometry cannot interpenetrate floor slabs or character/camera; review plan + sections.
- Whole bookstore footprint is within the basement projected footprint, while extra HQ wings may extend laterally.
- Public bookstore retains discreet signage; DedDrop identity emerges below.

## 3. Zone blueprint

| Zone | Design/function | Core P0 test |
|---|---|---|
| Street | Contained authored environment, shop facade, entrance | Character approaches and enters shop |
| Bookstore | Warm timber/book-filled shop with readable central lane | Character explores and locates rear clue |
| Hidden mechanism | Concealed shelf + real cut aperture, moving prop and collider | Door opens and corridor physically clears |
| Stair service core | U-return stairs, landings, railings, transitional lighting | Descent and return without fall-through |
| DedDrop HQ | High industrial command hub, servers, workstations and original brand wall | Character can explore; logo immediately visible |

The trigger book, side-slide, one-key activation and shelf-keeps-open policy remain *proposed interaction particulars* until explicit sign-off.

## 4. Character and core game loop

Realistic single Operative with black/charcoal hood, subtle cyan/magenta accents, half-face mask, cargo pants, gloves and sneakers. Third-person camera supports orbit/zoom with collision avoidance. Walking, sprint, turns, stops, stair motion and a contextual `E` interaction form the first slice. Physics root position is authoritative; skinned visual animations reflect actual simulated motion.

**Main loop:** approach → observe clue → enter focus radius → `E` (where available) → accepted world event → synchronized physical and visual change → traverse → optional inspect → return.

## 5. Architecture overview

```mermaid
flowchart TD
  A[React + Vite + TypeScript app shell] --> B[Persistent R3F Canvas]
  B --> C[World layout and streaming manager]
  B --> D[Character and camera runtime]
  B --> E[World interaction state service]
  D --> F[Rapier physics and static colliders]
  E --> G[Authoritative secret shelf progress p]
  G --> H[Animated bookshelf visual]
  G --> I[Rapier shelf collider]
  C --> J[GLB / PBR / baked lighting assets]
```

- One persistent physics world; zone streaming may hide/prefetch dressings, not unload safety-critical floors or physics under the player.
- World state / mechanism controller owns the `p` transition; **both** animated mesh and moving collider consume it; never `Visual → Physics` authority.
- React DOM UI handles settings, prompts and accessibility; Three.js handles 3D scene presentation.
- Blender creates architectural shells with evaluated openings; GLB assets and separate physics proxies have stable semantic identifiers.
- Quality presets never alter world topology/interaction behavior.

## 6. Art, audio and brand

Surface: classical facade, Heritage Green signage, sunlight and warm tungsten, old books and tactile PBR wood. Passage: damp concrete, conduit, utilitarian fixtures, subtly increasing cold light. HQ: generous industrial volume, server hum, monitors and restrained cyan/magenta practical illumination.

The user-supplied **complete** DedDrop JPEG has fixed SHA-256 `b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f`. Display without transformation, recropping or redesign. Put in dedicated HQ hero wall near `Z≈-1`, away from occluders; the user can view it **without pressing E (P0)**. Optional lore overlay is P1.

## 7. Technical production phases

| Phase | Deliverable | Gate |
|---|---|---|
| 0. Requirements | Ratified Scope/PRD/Blueprint, source-of-truth docs, decision register | Docs approval |
| 1. Gameplay function | Dimensioned plans, room briefs, opening masks, prop manifest; character/camera/collider greybox | **Function** approval prerequisite |
| 2. Foundation | React/Vite/TS, R3F/Rapier, basic player controls, state/event/zone loading | Prototype QA |
| 3. Bookstore | Physical facade, bookshop layout, convincing material dressing | Form review |
| 4. Hidden route | Shelf mechanism, passage, U-return stairs; bidirectional safety | Form/runtime verification |
| 5. HQ | Command, workstations, servers, logo wall, ambient narrative | Form review |
| 6. Performance and polish | Lighting, audio, animation, quality presets, usability and real browser benchmark | Runtime review |
| 7. Release | Source-rights, QA, gate approval, deployment decision | Explicit release approval |

Prioritize *working character + geometry + camera* over expensive decorative art. Meshy is optional, third-party, paid and separately approved per submission.

## 8. Quality and acceptance system

- Required test journey: street → front door → bookshop → rear clue → reveal → stairs downward → HQ → stairs upward → bookshop → street.
- Verify ramp/stair collision parity, character root/collider alignment, side effects of changing graphics settings, input de-duplication and door-state safety.
- Four corner renders and three ceiling views are needed in actual 3D Form review, along with wall-section/Boolean evidence.
- Measure frame time and GPU/resource budgets in a loaded browser, never only in Blender; target Low ~30 FPS, Medium 30–60, High around 60 on appropriate hardware **without claiming verified values**.
- Game and artistry quality must work at the real production camera, not only carefully staged static shots.

## 9. Deliverables and responsibilities

| Track | Artifact authority |
|---|---|
| Product | `SCOPE.md`, `PRD.md` |
| World / character / visual | `WORLD_DESIGN.md`, `CHARACTER_SPEC.md`, `ART_DIRECTION.md` |
| Engineering | `TECH_ARCHITECTURE.md`, `INTERACTION_SPEC.md`, `PERFORMANCE_BUDGET.md` |
| 3D manufacturing | `ASSET_GUIDE.md`, future room manifests/Blender source |
| Governance | `README.md`, `DECISION_REGISTER.md`, updated audit |

## 10. Risks and unresolved approvals

**Highest risks:** geometric headroom/landings; third-person camera in 1.6m passage; streaming at stacked Y-levels; shelf collider animation sync; large HQ resource cost; model/rig quality and licensing; missing dimensioned Function-gate drawings. Every proposed risk mitigation requires test evidence, not reassuring words.

**Not approved yet:** exact numeric geometry/stair fabrication; target book/shelf mechanism detail; paid asset generation; final character mask; runtime budgets; asset/publication rights; pushing documents/code; deployment.

## 11. Blueprint change history

| Version | Status | Change |
|---|---|---|
| Previous conversation blueprint | Discussed | High-level 3-zone game-like experience; no standalone file in checked workspace |
| **1.1** | **Reconstructed draft** | Correct under-store topology, precedence, progress-driven collider/visual integration and P1 lore priority |
