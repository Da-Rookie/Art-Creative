# DedDrop — M2 Function Gate engineering review

**Revision:** 2026-10-20 · `feat/engine-foundation`  
**State:** **M2 A–D OWNER APPROVED ON 2026-10-20 · FUNCTION BLOCKOUT BASELINE ACCEPTED · FORM/RUNTIME PENDING**  
**Source of truth:** `AGENTS.md` → `docs/DECISION_REGISTER.md` → `docs/WORLD_DESIGN.md` → live `src/world/layout.ts` → measured `production/evidence/world-geometry.json`.  
**What this is NOT:** a structural safety certificate, physical building plan approval, Blender Form approval, a final artistic reference approval, or permission for paid generation, public release, or main merge.

## 1. Existing geometry and visible review materials

The room packages already cover the same prototype geometry rendered by Three/R3F and collided against by Rapier: 104 unique runtime box descriptors (84 room structural surfaces and 20 furniture instances). All three room manifests share source digest `3f08a065e1c3f0e55b3f0bf7b33855d3ce81bd2563acd9c3c7414a6753cbcbad` from `src/world/layout.ts`.

| Review item | Existing actual evidence | Owner judgement |
|---|---|---|
| Bookstore floor, entrance, furniture and upper ceiling | `production/rooms/bookshop/plans/lower-room.png`, `reflected-ceiling.png`, `wall-elevation.png` | Approved for M2 Function/blockout |
| Subterranean HQ and equipment footprint | `production/rooms/deddrop-hq/plans/lower-room.png`, `reflected-ceiling.png` | Approved for M2 Function/blockout |
| Two-flight U-turn shaft and landings | `production/rooms/passage/plans/lower-room.png`, `wall-elevation.png`, `reflected-ceiling.png` | Approved for M2 Function/blockout |
| Opening masks/cutters | `production/rooms/{bookshop,passage,deddrop-hq}/masks/contact-sheet.png` and `openings.json` | Approved for M2 Function/blockout |
| Prop reference sheets | Each room's `images/` and `props.json` | Approved for M2 Function/blockout |
| Full source-derived review browser | `production/review.html` | Approved for M2 Function/blockout |
| Capsule/camera interaction in live prototype | `production/evidence/runtime/journey.json`; `production/evidence/mobile/touch-journey.json`; tests | Earlier baseline; retest final art |
| Deterministic M2 contract | `scripts/m2-function-audit.mjs` and `production/evidence/m2-independent-function-preflight.json` | Static evidence reviewed; Product Owner A–D approved |

These images are **geometry/proxy** evidence. They do not certify a finished visual target, production mesh topology or Blender Boolean.

## 2. M2-approved dimensions (Function baseline, not Form/structural certification)

| Candidate | Source result | Why this matters |
|---|---:|---|
| Shop footprint | 12 m × 18 m = **216 m²** | Continuous visible public retail space |
| HQ footprint | 22 m × 19 m = **418 m²** | Spacious floor with central command and ancillary rooms |
| Plan overlap | **216 m²**, all shop area | Proves primary HQ remains beneath the shop |
| HQ floor | **Y = -5.20 m** | Truly below the bookstore, not an adjacent rear room |
| HQ ceiling underside | **Y = -0.80 m** | 4.40 m clear height above finished HQ floor |
| Stair | 2 × 15 risers, rise 0.173333 m | Total 5.20 m vertical transition |
| Stair run | 14 intermediate treads per flight × 0.29 m | Full flight physically separates landings |
| Each nominal stair lane | 1.80 m | Approximate 1.20 m center clearance with 0.30 m radius avatar, before dynamic animation margin |
| Exterior shop opening | 2.40 × 2.60 m | Public entrance |
| Concealed rear opening | 1.60 × 2.35 m | Intentional narrow service-opening exception |
| HQ entry opening | 2.40 × 2.50 m | Arrival from returning lower stair flight |
| Shelf slide | -2.15 m X; leave open in V1 | **Approved M2-C V1 mechanical baseline** |

Five original opening IDs: `OP-EXT-01` (door), `OP-EXT-02/03` (glazed windows), `OP-SEC-01` (concealed door) and `OP-HQ-01` (HQ access). Window glazing remains a physical obstruction; door apertures remain empty in parent wall box cells.

## 3. Independent test observations

The independent source-linked audit derives results from `production/evidence/world-geometry.json`, all three `room-layout.json` and `openings.json` packets and the committed movement/camera configuration.

- **Room parity:** all 104 gameplay descriptors account for exactly 84 structural surfaces plus 20 functional prop instances.
- **Footprint:** shop area 216 m² fully inside the plan of the 418 m² HQ.
- **Stair arithmetic:** 30 total risers across two flights; 28 intermediate tread surfaces, plus upper/turn/lower landings. Tread positions and elevation steps have a deterministic contract.
- **Openings:** five scheduled and verified empty *prototype wall cells*; two windows still block traversal with glazing. This is not an independent evaluated Blender Boolean check.
- **Forward path sample:** 754 waypoint-interpolated points at maximum 0.08 m projected spacing, with the secret shelf modeled at its fully open position. None intersects the tested static wall/railing/furniture envelopes.
- **Narrowest static horizontal margin:** ~0.49 m remaining after the 0.30 m player radius, nearest the stair divider at the far turning landing.
- **Lowest sampled route headroom:** ~3.20 m under the passage ceiling. Character nominal height 1.80 m. This is a route-envelope estimate, not 360° animation/camera or regulatory clearance proof.
- **Camera:** source uses a collision-aware third-person follow camera, whose real dynamic boom reduction is covered by earlier browser tests, not by a static full-envelope approval.

**Independent source-level measurements** were executed against authenticated GitHub data; results are committed in `production/evidence/m2-independent-function-preflight.json`. `scripts/m2-function-audit.mjs --check` and local Python/Blender/GPU runs still require a functioning runner for separate execution evidence.

## 4. Skill-specific Function Gate exceptions

Build 3D Game Rooms' upstream Function validator previously returned failure for all three room packages. Reasons:

1. **Historical approval-related failures:** dimensions, masks, reference sheets and Function owner approval were pending when the upstream validator was previously run. On 2026-10-20 M2 A–D were approved; historical logs are retained but validator has not been rerun.
2. **Provider schema:** the stock validator mandates Meshy 5 plus current official pricing and positive credit ceilings. This project is presently procedural/zero paid spend. Never fabricate Meshy pricing or chargeable provider permissions merely to satisfy that template.

The separate `m2-function-audit.mjs` verifies source/geometry parity and explicit Function owner-approval fields **without claiming the upstream Meshy-only validator has passed**. The existing upstream failures remain on record in each `function-validator.txt`.

## 5. Product Owner decision — **APPROVED 2026-10-20**

Product Owner explicitly approved **“Setujui M2 A-D”**, ratifying the following four specific baseline choices:

- **A · Spatial contract:** shop 12×18, HQ 22×19, HQ at Y=-5.20 with clear height 4.40 m; HQ center beneath the shop.
- **B · Physical circulation:** 30 risers, 2×15 U-return, two 1.80 m lanes, connected forward/reverse passage and current 3.20 m sampled minimum headroom.
- **C · Openings and interaction:** five scheduled openings with masked geometry and glazed windows, 1.60 m secret doorway exception, sideways sliding shelf -2.15 m remaining open for the first slice.
- **D · Reference family:** the existing procedural prop/reference contact sheets are acceptable **as blockout/authoring targets** (not final art and not a license for paid AI generation).

Approval is recorded in `docs/DECISION_REGISTER.md`, `production/evidence/m2-owner-approval.json`, all three room `milestone-reviews.json` and `final-report.json`, and the `openings.json`/`props.json` entries. **M2 Function owner approval is complete for the agreed blockout scope.** This does NOT approve final meshes, characters, paid providers, visual rights, Form/Runtime or public release.


**Function closure qualification:** the Product Owner approval passes the M2 design decision gate. The separate third-party stock validator remains historically **FAIL / not rerun** because of provider-specific Meshy-only paid schema; do not fabricate credits. New automated tests have not passed a CI runner in this turn.

## 6. CI and execution status

GitHub Actions attempts `39373936666` and `39374078879` both reported `startup_failure` before any job began (zero jobs). Consequently there are **no CI PASS results for this revision**. To prevent repeated startup failures during feature authoring, `.github/workflows/m2-function.yml` now supports manual dispatch only; the existing full `validate.yml` also includes the M2 audit in its manual quality path.

When GitHub Actions can start again, run:

```bash
node scripts/m2-function-audit.mjs --check
python -m unittest discover -s tests/python -v
npm run typecheck && npm run lint && npm test && npm run build
npm run test:e2e
```

The no-dependency M2 script can also run in the existing Work terminal. It does not require Blender for static Function checks.

**M4 candidate authoring may proceed with the Product Owner-approved M2 spatial baseline.** Final assets still require Blender/Form evidence, a subsequent Form approval, verified rights, real-browser Runtime validation and separate merge/release approval.
