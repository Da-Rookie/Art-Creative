# DedDrop — M2 Bookstore Spatial Redesign V2
**Status:** DESIGN PROPOSAL — NOT OWNER-APPROVED / NOT IMPLEMENTED  
**Date:** 2026-10-20  
**Branch:** feat/engine-foundation  
**Phase:** M2 Function design reopening for interior-detail review. Not an M4 asset or a production runtime release.

## 1. Contract with existing source of truth

This proposal responds to Product Owner feedback that the current bookstore and DedDrop HQ read as an undetailed greybox, not as the interior experience promised by the PRD.

Source priority: explicit user instructions → M2-A–D approved decision register → `docs/PRD.md` FR-004/005/006/007/008/009/015 → `docs/WORLD_DESIGN.md` §§5–7 → `docs/ART_DIRECTION.md` → runtime/evidence. Note: the repository copy of `docs/PRD.md` is a **reconstructed draft**; do not misrepresent it as the original verbatim PRD. Explicit locked intent and M2 approvals take precedence.

**Keep from approved M2 (unless new explicit owner change):**
- Store 12 m (X -6..+6) × 18 m (Z 0..18) and ground floor Y=0. Original street entrance and facade apertures stay put.
- Street → bookstore → hidden rear-right shelf → actual aperture/vestibule → U-return stair → HQ beneath bookstore → physical return journey.
- Main public doorway OP-EXT-01: 2.40 m × 2.60 m at X=0/Z=0; windows OP-EXT-02 and OP-EXT-03 retained as glazed openings.
- Concealed OP-SEC-01 remains at X=4.55 / Z=18 with 1.60 m × 2.35 m opening.
- Shelf current closed position [4.55,1.20,17.48], visual/collider travel -2.15 m along X, stays open in V1; hidden book + one E interaction; must work on mobile.
- Logo art original file and SHA stay untouched. Do not expose the DedDrop identity on the public storefront.
- The HQ is physically below the bookshop; HQ and stair dimensions/functional choices stay under the existing M2 approval while this proposal is reviewed.

**Do not assume approved:** any new furniture positions, partitions, geometry, reference images, ceiling fixtures, new openings or final art. This proposal cannot silently supersede M2 A–D.

## 2. Store character and visual promise

A believable, occupied, vintage European-neighborhood bookstore. Heritage-green painted storefront, dark stained timber fixtures, visible paper variety, small brass details, amber/tungsten practicals and soft daylight through real windows. The store must first read as an ordinary retail environment rather than a neon-coded gateway to a hacker HQ. It should have a reason for every piece of furniture: browsing, curated collections, reading, payment, restocking, or a believable concealed rear collection.

**Visual hierarchy when entering:** (1) depth and readable central aisle, (2) varied books/reading corner, (3) attractive rear collection that later rewards exploration. Secret mechanism is not obviously marked from the front.

## 3. Coordinate-based room programme — proposed, not collider-validated

World axes: X lateral, +Z moves from entrance toward rear, Y vertical. All ranges are approximate **design zones**, NOT exact mesh bounds. Only one public room is required; zones can be defined by furniture and joinery, not fake solid walls.

| ID | Functional zone / purpose | Proposed X (m) | Proposed Z (m) | Key furnishing | Notes |
| --- | --- | --- | --- | --- | --- |
| BS-01 | Entrance + decompression / first reveal | -1.4..+1.4 | 0.0..4.8 | mat, floor inlay, signage visible from inside, subtle overhead fixture | Protect 2.4 m actual front door and camera reveal. |
| BS-02 | Left window book display | -5.4..-2.4 | 0.5..2.3 | low book podium, small archival stacks | Below front glazing sight line; no hidden branding. |
| BS-03 | Right window featured editions | +2.4..+5.4 | 0.5..2.3 | stepped low display, edition labels | Asymmetrical material/read, balanced storefront. |
| BS-04 | Reading corner | -5.25..-2.45 | 2.5..4.8 | 2 lounge chairs, low table, wall lamp/rug | Seating faces the conversation table, not the wall; no path obstruction. |
| BS-05 | Left perimeter library | -6.0..-5.3 | 5.0..12.2 | floor-fixed shelving and varied books | Deep/medium-height units alternate; leave an aisle alongside. |
| BS-06 | Left freestanding browsing island | -3.5..-2.8 | 6.0..11.0 | double-sided lower shelf modules | Lower than perimeter racks; allows sight line and camera. |
| BS-07 | Main browsing / player route | -1.2..+1.2 | 0.0..13.4 | **No tall fixtures** | Nominal 2.4 m clear route, to be tested with avatar/camera. |
| BS-08 | Right freestanding browsing island | +2.8..+3.5 | 6.0..11.0 | asymmetrically dressed lower shelf modules | Screen/sightline variation, no empty cloned rows. |
| BS-09 | Right perimeter library | +5.3..+6.0 | 5.0..12.2 | wall-fixed full-height shelves | Leave side browsing gap. |
| BS-10 | Cashier / wrapping | -5.3..-3.0 | 13.4..16.1 | wood counter, register, small paper-wrap shelf, receipt props | Visible customer approach from central aisle; no implausible rear obstruction. |
| BS-11 | Archive / rare-book collection | -2.7..+1.1 | 14.4..17.5 | irregular glass-front bookshelves, special editions, dust/weathering | Wall-side displays only where they do not block travel. No new partition door by default. |
| BS-12 | Rear lateral movement / discovery pocket | +1.25..+5.65 | 13.6..16.6 | wall artwork/low fixtures only | Keep cross-aisle and right-rear approach clear; generous turn before shelf. |
| BS-13 | Concealed rear-right bookcase / story hero | around +4.55 | 17.48..18.0 | mechanically credible shelving, ordinary book trigger, side-slide track | The existing locked M2-C opening and interaction remain authoritative. |

### Module sizing and fit assumptions
- Store shell: 12×18 m, finished floor Y=0, existing clear ceiling roughly 4 m.
- Clear central walking corridor aim: ≥2.4 m from entrance into main browsing region. Secondary browse corridors target ≥1.6 m; confirm with actual geometry.
- Wall bookshelves: proposed 0.55–0.65 m depth, 2.5–3.0 m height, modular segments with nonrepeating book arrangement.
- Freestanding browsing islands: proposed ~0.70 m deep; X placement is chosen to leave ~1.6 m between island inner face and central 2.4 m route, and ~1.8 m between island outer face and perimeter shelves (subject to exact geometry).
- Maintain a protected full shelf **motion/sweep envelope** across the rear-right wall, not merely the final portal opening. Place no other movable or static furniture inside its sweep.
- BS-07 must turn right through BS-12 to the shelf at about X=4.55/Z=17.48. Keep camera orbit, run stopping distance, prompt raycast and safe reverse passage clear.
- Seating cushions, books, book labels, rugs, frames, register, and lamps use visual-only geometry or simplified semantic colliders; never turn tiny dressing into gameplay obstacles.
- These are layout target ranges; **not verified clearance measurements**. Exact bounding boxes must be built and tested before they replace runtime geometry.

## 4. Ground-plane schematic (not orthographic evidence)

Reading orientation: top is rear wall (Z≈18), bottom is storefront/street (Z≈0). Not to scale. The final Function Gate still needs a real measured orthographic lower-room plan, reflected-ceiling plan, wall elevations, opening-masks contact sheet, and room/prop manifests.

```text
                  REAR WALL / Z=18
 ┌───────────────────────────────────────────┐
 │ ARCHIVE / RARE BOOKS │   SECRET SHELF ◇   │
 │ BS-11                │   BS-13 → STAIRS   │
 │ CASHIER BS-10        └─ BS-12 ────────────┤
 │                  WIDE REAR TURN           │
 ├──────────────┬────────────┬───────────────┤
 │ WALL SHELF   │ CLEAR      │ WALL SHELF    │
 │  BS-05       │ CENTER     │    BS-09      │
 │    ◧ ISLAND  │  BS-07     │ ISLAND ◨      │
 │    BS-06     │            │ BS-08         │
 ├──────────────┴────────────┴───────────────┤
 │ READING       ARRIVAL     FEATURE        │
 │ CORNER        & AISLE     DISPLAY        │
 │ BS-04          BS-01       BS-03         │
 │ DISPLAY BS-02                           │
 ├──── WINDOW ─────── DOOR ───── WINDOW ────┤
                 STREET / Z<0
```

## 5. Concrete prop families — intended authoring, NOT final meshes

| Family | Intent and variation | Attachment/collision | Gate |
| --- | --- | --- | --- |
| Vintage perimeter shelving | 2–3 bay silhouettes, uneven wood finish, original book-spine variety | anchored to walls and floor; coarse solid collision | requires isolated reference and Form |
| Low two-sided island shelves | multi-height browsing shelves, book ends, stacked magazines | floor anchored, static envelopes | design + capsule path approval |
| Reading furniture | two upholstered chairs, side table, rug, warm lamp | seating aimed at table, coarse collider for furniture only | design review |
| Cashier unit | real knee space, counter, wrap, register, return shelves | floor anchored; no floating props | design review |
| Rare-book archive | glass-front cabinets, curated specimen cases, visibly purposeful rear curation | fixed against rear/side supports | design review |
| Book visual set | reusable book-block atlases plus sparse hero objects | instanced visual details; no per-book rigid body | visual budget testing |
| Concealed shelving mechanism | preserved book-trigger and shelf-slide M2-C state | one authoritative transform drives render and collider | geometry/interaction re-test |
| Lamps and architectural trim | mounted/suspended with believable contact | ceiling and wall fixture evidence | reflected-ceiling/Form |
| Street-facing windows and sign | existing glazing and fully framed storefront | no new aperture unless separately reviewed | opening schedule |

All materials and props must come from original Blender/procedural work or properly approved sources. No paid Meshy or third-party submission is authorized by this proposal.

## 6. Player-path / acceptance contract

1. From street spawn, character can see a genuine deep-green vintage bookstore, an actual doorway and interior depth.
2. On entering, the player sees a spacious, **furnished** and visually credible room with a central path and browsing spaces that can be entered.
3. The two shop windows, display cases, reading furniture, cashier and rear archive are recognizable as distinct functional arrangements, not repeated cubes.
4. Traversal is real and reversible: entrance → central aisle → rear turn → distinctive but not overtly branded book → E/Interact → physically opening shelf → passage, and exactly back again.
5. Secret aperture 1.60×2.35 m, shelf slide -2.15m X, and original five apertures remain unchanged until separate owner approval.
6. Collision audits cover capsule and dynamic turning/animation/camera envelopes with shelf closed, moving, and fully opened.
7. Visual dressing and alternate quality levels do not alter story route, physics or interaction geometry.
8. Test desktop and mobile touch input, camera collision and performance after source-derived layout and colliders are updated.
9. No false doors, paper-thin wall, books suspended without support, empty pasted-on windows, or leaked exterior geometry.

## 7. Review package required before changing the runtime

- A dimensioned black-and-white orthographic floor plan from source-backed meshes, **not** only the text diagram.
- Separate reflected-ceiling plan; actual pendant/bracket and sight-line positions.
- Entrance elevation, rear wall with closed/open shelf, both side-library elevations.
- Updated full `bookshop/room-layout.json`, `props.json`, `openings.json` (no new opening by default), review metadata and masks; exact object positions and envelopes.
- Proposed before/after collision & navigation route samples, plus player/camera line-of-sight and recovery anchors.
- At least: street arrival, entry-facing-rear, central browsing, reading corner, cashier/archive, closed-shelf clue, open-shelf passage, overhead and ceiling review frames.
- Explicit Product Owner **M2 Bookstore Redesign V2 Function approval**. The prior M2 A–D approval remains on record; this new furniture layout is not yet accepted.
- Re-run independent M2 geometry audit and browser regression after integrating the approved new layout. M4 Blender authoring only after geometry and Function revision are reviewed.

## 8. PRD traceability (source vs new detailed design)

| Source requirement | Applied here | Status |
| --- | --- | --- |
| FR-004: connected street/store | kept original threshold/openings, real interior depth | design proposed |
| FR-005: furnished, classic bookshop + rear clue | BS-02–13 physical uses and clear clue location | design proposed |
| FR-006: recognizable secret entrance | BS-13 concealed in ordinary rear shelving | preserved M2 mechanism |
| FR-007/008: guarded E interaction & visual/collider sync | one trigger and one authoritative shelf transform | preserved M2-C |
| FR-009/015: true continuous, two-way journey | BS-07→BS-12→BS-13→stair, reverse safe | requires renewed runtime QA |
| FR-014: Low/Medium/High | cosmetic LOD only, same authored topology and physics | budget unmeasured |
| WORLD_DESIGN §5 bookstore: 0–5 arrival, 5–12 retail, 12–18 back-of-shop | direct three-part mapping and coordinate programme | included |
| WORLD_DESIGN §7 HQ: command, hackers, server, lounge, identity wall | **not omitted**; these belong in separate M2 HQ Redesign V2 design task | HQ not yet redesigned |

## 9. Next task: HQ redesign (PRD-compliant continuation)

The HQ MUST include a coherent central command/workstation system, distinct hacker desk clusters, dedicated server equipment zone and a real usable lounge, while preserving the original full DedDrop logo on the identity focal wall. Derive its actual partition plan from `docs/WORLD_DESIGN.md` HQ-01..HQ-06 and FR-010/011/012. Do not introduce sealed server-room partitions, doors or new openings before review of their physical impact and opening schedule.

**Current design gate:** proposed only, awaiting spatial review. **Runtime boxes, room packages, M4 Blender scene and legacy M2 approval evidence have NOT been changed by this document.**
