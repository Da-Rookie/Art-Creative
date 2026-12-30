# DedDrop Stair V3 — continuous bookstore-to-HQ architectural blockout

**Design state:** owner-requested detailed blockout revision, 2026-10-20, **physical runtime/Blender Form review PENDING**. This supersedes the old +X stair spatial arrangement, while retaining the owner-approved 30-riser U-return functional intent, avatar physics dimensions and physical reverse journey. Canonical source: `stair-v3-connected-blockout.json` (200 individual boxes, including non-collision trim).

## Arrival orientation and physically continuous topology

**Street entry:** player walks into bookstore from world Z<0 heading **+Z**. From this perspective the player's LEFT corresponds to world +X; RIGHT is world -X.

1. **Bookstore hidden shelf:** rear-RIGHT, near X=-4.55, Z≈17.48; 1.60m usable aperture in rear wall centered X=-4.55/Z=18, 2.35m tall. The single authorized interaction moves the whole hidden shelf **+2.15m in world X**, kept open for reversibility, and physically clears the real opening. The same mechanism progress controls the visual mesh and kinematic body. Open shelf ends X=-2.40 and must not obstruct the walking path.
2. **Upper landing:** X=-4.55/Z=18.9, floor Y=0, nominal 1.80m wide and 1.80m long. Show an actual threshold seam, supported landing slab, shallow metal anti-slip strip, safe visual light bracket and fixture travel marks; no faux doorway, floating beams or collision across the clear footpath.
3. **Upper flight:** center X=-4.55, downward travel **+Z**, 15 risers total at 0.173333m each and 0.29m nominal tread run. 14 intermediate continuous, collidable stepped treads. Adjacent riser-face plates and metal step-nosing are **visual-only thin blocks**, not competing body colliders. Handrail sections stand on/couple to concrete walls with mount brackets/periodic posts; not suspended decorative bars.
4. **Far U-turn:** centered X=-3.50/Z=24.76, world Y=-2.60, 3.90m spanning both lanes, nominal depth 1.80m. Keep central full-body turning path physically open; floor-to-handrail transitions have no fake collision corners. Rear end wall at Z25.76 is solid.
5. **Lower flight:** center X=-2.45, travel **-Z**, 15 risers total, landing ultimately at Y=-5.20. Same step/nosing dimensions and guard style, but landing, lamp spacing and material tone progressively signal proximity to the industrial HQ.
6. **Lower landing and opening:** X=-2.45/Z=18.90 at Y=-5.20. True HQ wall aperture centered X=-2.45/Z=18, width **2.40m**, height **2.50m**. A real open rear crossover in HQ guides from X=-2.45 toward central protected HQ spine X0.55..3.65 near Z16.85, before heading toward logo.
7. **HQ reveal:** entering HQ player faces **-Z**. Hence the approved glass **server room is RIGHT** (+X), unchanged at X6.25..10.75; six server racks remain at X=8.85. The DedDrop logo stays in the original full frame at wall Z≈-1. HQ command/workstations, lounge, pantry and other V2 anchors remain intact.

## Structural and detailing hierarchy — what must be visible in blockout

| Priority | System | Modeling and placement acceptance |
|---|---|---|
| P0 | Two continuous flights + three landings | Exact 30-riser 5.20m descent and full 1.80m nominal lane footprint; Rapier bodies agree with seen blocks |
| P0 | Two penetrations | Real top shop door and lower HQ door; not fake textured rectangles; no clipping of wall cells |
| P0 | Actual solid shaft | Side walls, rear wall, ceiling, landing guard and shared divider physically align with stair; 37 structure/tread collision boxes |
| P1 | Riser faces and step nosings | Thin visual-only metal strips follow each intermediate tread, visibly stepped instead of smooth ramp, no accidental barrier |
| P1 | Rails and supports | Continuous-looking modular rail segments at believable hand height, short posts/feet and wall brackets; avoid floating ends |
| P1 | Lamp housings and directional markers | Warm-to-neutral transition, wall-mounted on the actual shaft. Mark the way back toward bookstore and the route into HQ |
| P2 (post blockout) | Full-detail archviz/procedural mesh | Real bevels, welds, screws, support anchors, anti-slip pattern, scratched coating, wall plaster/paint breakups, light spill, cable conduit, edge wear and grime where boots touch; not built at M2 |

**Visual hierarchy:** bookstore side is warmer (aged metal, wood-to-concrete transition); mid stair has sealed industrial steel, readable nosing, limited safety marking; HQ arrival becomes cooler and more technical. All fixtures need plausible contact and functional rationale; fine microdetail belongs to the later owner-approved Form art pass.

## Static counts and generation contract

- **200** stair V3 box objects (architecture plus low-cost visual-only details); **37** collidable structures, landings and treads.
- **28** intermediate treads in two runs (14 per flight), corresponding to **30** total risers including landing transitions.
- **5** unchanged opening identities, but **two relocated X centers** of the secret and HQ rear doors. Window geometry and width remain unchanged.
- Bookstore **20 fixtures** and HQ **29 fixtures** preserve their semantic roles; only Bookstore X orientation is mirrored.
- `src/world/layout.ts` directly imports the JSON `blocks` array; `src/world/World.tsx` renders each and creates the same-sized collider when `collision=true`.
- `scripts/export-connected-blockout.mts` exports the live runtime boxes and real aperture centers. `scripts/blender/m2_two_rooms_blockout.py` consumes this current export. Historic room packets do NOT govern V3 Blender authoring.

## Physical QA required before calling blockout accepted

- Avatar can approach/open shelf, pass top threshold, descend every tread, rotate at U-turn, exit bottom doorway without clipping/falling, enter the HQ's central spine and see server room on the player-right. Repeat all movements **in reverse**.
- Camera can orbit/zoom within stairwell without cutting through guard wall; ceiling/headroom, light housing, steps and player size must be measured in a real browser.
- Verify 1.30m glass server door on the HQ right and actual service rack aisle; don't confuse server door with stair entry.
- Verify source logo SHA and the coherent color language without altering any image bytes.
- Run independent desktop AND mobile path E2E; preserve screenshots, browser/Blender geometry receipts, and any failures for Product Owner review.

**This is a detailed blockout to validate circulation and composition, not the final photoreal staircase.** No paid asset generation, final mesh, Form, Runtime, deploy or main-branch merge is authorized by this spec.
