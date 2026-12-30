# DedDrop · M4–M6 execution checkpoint (GitHub only)

## HISTORICAL CHECKPOINT — NOT M4 BLENDER SOURCE (DEC-024)

**STOP FOR NEW WORK:** This engineering log is a dated sequence of previous snapshots. Counts such as **200 stair components / 37 collision objects**, V1 pending owner acceptance and direct historic room-packet references are **superseded** by the current **208-part owner-accepted Stair V3**, current Bookstore V3, HQ V2 and all mobile-tested patches. Preserve this log for audit only; do not derive geometry or new Form Gate decisions from old entries.

**Authoritative Work starting points:** `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json` and `production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md`. Run `npm run verify:m4-source`; export from live `src/world/layout.ts` with `scripts/export-connected-blockout.mts`; run native current wrapper `scripts/blender/m2_two_rooms_blockout.py`. Do not invoke the retired standalone `scripts/blender/m4_blender_review.py` CLI. M4 Blender Form and M5 Runtime still PENDING.

---


**Date:** 2026-10-20  
**Branch:** `feat/engine-foundation`  
**Status:** Reversible implementation in progress. **M4/Form/M5/Runtime/M6 are NOT complete.**  
**Authority:** `AGENTS.md`, `docs/DECISION_REGISTER.md`, `docs/IMPLEMENTATION_HANDOFF.md` and reviewed room evidence. This file is an engineering checkpoint, **not a new PRD**.

## CURRENT M2 V3 connected blockout revision — supersedes older checkpoint details

**Latest Product Owner directive: DEC-023.** The *old physical stair* and retired HQ spatial prototype must not be used. Runtime source now uses a single canonical 200-object **`stair-v3-connected-blockout.json`** with 37 collision-bearing structure/tread objects, replaced rather than overlaid. Bookstore V3 20 fixture anchors have mirrored X to correct entrance-view LEFT cashier/reading and RIGHT hidden door (world X=-4.55); shelf slides **+2.15m** with updated state/collider threshold. New U-return stair lands at HQ V2 **X=-2.45**, then uses an open rear crossover to the existing central HQ spine. Server X>0 remains player-RIGHT in HQ; all 16 zones, 29 HQ fixture placements, 188 microdetails and the original image remain intact.

**Active browser/Blender geometry parity:** `src/world/layout.ts` renders and collides the current geometry, and `scripts/export-connected-blockout.mts` exports it for `scripts/blender/m2_two_rooms_blockout.py` (which no longer reads historical M2 room packets). Direct standalone old M4 composer native render has been deliberately retired. The full updated runbook is `production/M2_DUAL_ROOM_BLOCKOUT_REVIEW.md`. Unit, Rapier and desktop/mobile E2E test source adapted; workflow inputs updated.

**Verification boundary:** Source patches/branch commits and static coordinate+protected-clearance inspection only. Native `.blend`/`.glb`, Playwright browser results, CI pass, GPU performance, rail/body/headroom and owner V3 blockout signoff **not yet evidenced in this session**. Form/Runtime and final production remain **PENDING**. Do not deploy Vercel, purchase models, or merge `main`.

## Latest M2 paired-room blockout implementation — 2026-10-20

**This newer entry supersedes old PROPOSED labels for approved M2 layout and dressing:** `DEC-020` approves all HQ V2 16 zones / 29 anchors / 188 detailing design groups including glazed server partition and 1.30m west door; `DEC-021` approves Bookstore V3 arrangement / 20 anchors / 50 dressing design groups. M2 A–D is already owner-approved.

**New actual source commits:** `src/world/layout.ts` imports the locked V3/V2 JSON and replaces the old browser furniture/collider envelopes. `src/world/World.tsx` and `src/world/art-pass-plan.ts` relocate book, workstation and six rack proxy visuals. The static glass server enclosure has a genuine 1.30m clear portal and visually folded-open noncolliding door leaf for blockout walking tests. Nothing replaces the single-world physical stair and secret-shelf state machine.

**New Blender authoring pipeline:** `scripts/blender/m2_two_rooms_blockout.py` reuses the approved architecture/Boolean script, removes old furniture proxies, creates the 20+28 blockout geometries and glazed server perimeter and can output editable `.blend`, optional GLB/review cameras. See `production/M2_DUAL_ROOM_BLOCKOUT_REVIEW.md`. Blender 4.5.9 exists in Work per Product Owner, but **no Blender invocation, generated native file, screenshot, npm typecheck or browser E2E occurred in this chat**, so this is **source blockout implementation**, not an executed Form/Runtime PASS.

**Next:** execute Work headless authoring, review the actual .blend/GLB, run npm/test/browser on desktop/mobile, check door/rack geometry/clearances and reverse route, then get a separate **blockout acceptance** before full-detail meshes/PBR production. M4 high-fidelity art, Form, Runtime and M6 remain PENDING. No Vercel check, purchases or merge.

## Latest Work continuity

The conversation's latest Work session was not directly readable through the available session interface. The authenticated GitHub branch was inspected instead. The last verified pre-work branch commit included touch controls and mobile browser evidence in `production/MOBILE_CONTROLS.md`. This checkpoint extends that branch without merging or rewriting `main`.

## Implemented in this pass

| Scope | Changed files | What was actually done |
|---|---|---|
| Visual pass candidate | `src/world/art-pass-plan.ts` | Deterministic, architecture-aligned visual dressing with quality-specific instance limits |
| Rendering | `src/world/ArtDirectionPass.tsx`, `src/world/World.tsx` | Six material families, static instancing, geometry/material disposal, no extra colliders, retained existing single Canvas |
| Unit test coverage | `tests/art-pass-plan.test.ts` | Quality ordering, instance ceilings, finite transforms, deterministic output, existing layout unchanged |
| Future M4 assets admission | `src/game/asset-admission.ts` | Explicit policy for repository-local GLB, valid hash, rights/provenance, gate approvals, model/material/collision/rig evidence |
| Asset policy tests | `tests/asset-admission.test.ts` | Reject pending Function/Form/reference approvals, remote/traversal paths, unknown rights, missing rig evidence |
| Provenance | `ASSET_PROVENANCE.json` | Discloses procedural visual-only scope; no paid/third-party assets introduced |

The new visual geometry is **decorative only**, must not change the canonical structural mesh or physical route, and is not a replacement for Blender-authored final architecture. Existing original DedDrop logo, collisions, secret shelf authority and touch controls were not edited. The new code does not load an external model.

### Verification honesty

- **Done:** GitHub source inspection, file creation/update, branch commits and content re-fetch.
- **Not run in this execution environment:** `npm ci`, `npm run typecheck`, `npm run lint`, `npm test`, `npm run build`, browser E2E or target-device FPS. The environment had no access to clone the private repository, and the connected GitHub tool has no dispatch workflow action. The new tests exist but **PASS is unverified**.
- **Previous evidence:** The existing `production/MOBILE_CONTROLS.md` and `production/ENGINEERING_REPORT.md` record earlier browser tests. Those results do not prove the changes in this checkpoint pass.
- **3D authoring environment:** Product Owner confirms **Blender 4.5.9 LTS is connected and operational headlessly in the separate ChatGPT Work session**. This chat's local execution runtime does not expose that Work filesystem or Blender process. Therefore the prior checkpoint's tooling limitation applies only to the local runtime used for that pass, **not to the Work environment**. No `.blend`/GLB/Blender validation results from that Work session were inspected during this pass, and none are claimed here. Do not reinstall Blender in Work; first inspect the existing executable/path and previously generated outputs.
- **Plugin skills read:** Build 3D Game Rooms (gameplay-room/function→form→runtime), Game Development Studio (asset production/vendoring/performance), Contour3D (editable Blender geometry).
- **Vercel:** Not inspected, modified or deployed in this pass.

## Production milestones and hard acceptance gates

| Milestone | Work remaining | State |
|---|---|---|
| **M4 · Authored environment and character** | Explicitly review and approve dimensioned bookstore/HQ/stair/openings and prop contact sheets. Produce real editable `.blend`, Boolean apertures, source/UV/PBR/rig/animations, authored GLB and four corner plus ceiling review renders. Validate geometry, license and Form approval before calling assets final. | **BLOCKED by pending Function/asset-reference approvals and missing Blender workflow** |
| **M5 · Runtime fidelity and optimization** | After approved assets exist: asset LOD/streaming, texture tiers/bakes, shared lighting, animation retargeting, presentation polish and hardware-specific optimization. Keep route/colliders authoritative and mobile controls functional. | **PENDING M4 assets** |
| **M6 · QA and release gate** | Re-run lint/type-check/unit/build, desktop and genuine mobile E2E full physical round trip, original full-logo hash, screenshots/review, browser errors, FPS percentiles on representative GPUs, rights audit, human Runtime approval. | **PENDING QA and explicit approvals** |
| Merge to `main` / public production | Reviewable PR, explicit owner merge permission and separate approved release. | **NOT AUTHORIZED by this checkpoint** |

The geometry proposal (`Y=-5.20 m` HQ, `4.40 m` clear height, 30 risers, shelving motion) remains PROPOSED. A previous prototype traversal or a decorative render cannot silently ratify it. Existing room validators return `PENDING`; do not change flags to green to suppress blockers.

## Next engineering action

Run the tracked GitHub validation workflow on `feat/engine-foundation` with the proper GitHub credentials or in a full Work development environment, fix actual test/build failures, and capture updated browser/GPU evidence. Then review physical plans and exact character/prop references to pass Function, author the M4 Blender/GLB source, and proceed to Form/Runtime validation. Do not submit paid Meshy/Tripo/Leonardo jobs without per-task pricing, approved reference and explicit spend ceiling.

## Re-executed M4 preparatory authoring (2026-10-20)

The Product Owner requested a new M4 execution and confirmed Blender 4.5.9 LTS already runs headlessly in the *separate Work session*. The available ChatGPT execution runtime cannot access that Work process or checkout.

**Committed new M4 implementation:** `scripts/blender/m4_blender_review.py` is a reproducible headless Blender authored *review-candidate* tool (native editable `.blend`, three reconstructed walls with five evaluated `EXACT` Boolean openings, original full-frame logo with SHA-256 protection, six review cameras). Source-level Python contract tests are in `tests/python/test_m4_blender_geometry.py`. See `production/M4_HEADLESS_RUNBOOK.md`.

**Actually checked:** the repository's three original room manifests agree on geometry source SHA; 84 unique boxes and five unique apertures; each scheduled aperture fits its reconstructed parent wall. Computed receipt: `production/evidence/m4-source-preflight.json`.

**Not checked:** no actual Blender process or generated native scene/render was executed or inspected in this environment; no Form/Function approval; no finished realistic character/animation package; no GLB authoring or browser regression from this revision. Do not label M4 complete. A user report of Blender readiness is *environment availability*, not a successful modeling/render result.

**Immediate Work command:** run the Python preflight and actual existing headless Blender 4.5.9 command documented in `production/M4_HEADLESS_RUNBOOK.md`, review generated files, then record real results and remaining gate decisions.

## M2 technical review packet (2026-10-20)

See `production/M2_FUNCTION_GATE_REVIEW.md`. Source-linked M2 checks now cover all
104 runtime geometry objects (84 structural box surfaces and 20 furniture
instances), 5 apertures, 30 proposed stair risers, 754 capsule-route samples,
a measured minimum horizontal margin of approximately 0.49 m and minimum
sampled route headroom of approximately 3.20 m. The implementation/evidence
packet is ready for Product Owner review but **Function Gate is still PENDING**:
the owner must explicitly ratify proposed room numbers, 1.60 m secret-opening
exception, physical stair/shelf behavior, and the candidate prop/reference
family before M4 authored geometry can be called production-final. GitHub
Actions startup failures mean no new CI tests are claimed passed.


## Explicit Product Owner M2 A–D approval supersedes earlier pending notes (2026-10-20)

User message **“Setujui M2 A-D”** ratified the dimensional bookstore/HQ baseline, U-return stair and traversal geometry, all five openings and V1 shelf sliding interaction, and the procedural prop sheets **for Function blockout/authoring only**. Source record: `production/evidence/m2-owner-approval.json` and `docs/DECISION_REGISTER.md`.

All three room `milestone-reviews.json` now record `function.status="approved"` by the Product Owner; `final-report.json` records `gates.function=true`, while Form/Runtime stay false. `openings.json` approvals and `props.json` reference approvals are scoped to M2; they do not approve final art, third-party model licenses or Meshy spend. The stock upstream Function validator's old `function-validator.txt` failures remain historical non-PASS; the procedural zero-credit workflow is intentionally not falsified to satisfy its provider assumptions.

`scripts/m2-function-audit.mjs` and preflight evidence now require owner-approved M2 fields, but no new CI run has been proven successful. M4 Blender candidate authoring can advance against this baseline; final Form/Runtime approval and public release remain blocked.
