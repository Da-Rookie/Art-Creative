# DedDrop engineering prototype

> **Historical engineering snapshot (2026-10-20).** This file records an earlier baseline and is retained as provenance. For current operation, local IDE rules and current status, follow `LOCAL_WORKSPACE.md`, `PROJECT_STATUS.md`, and `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json`. Older statements here about branches, missing GLB tiers, Blender availability, and pending M2 owner approval must not override newer dated evidence or active manifests.

Status: **M0/M1 implementation + M2 evidence + M3 validation candidate**, 2026-10-20.
Product Owner: Eko Prasetyo Pratomo. Function, Form and Runtime approvals remain pending.
The V1.1 source documents and original logo are unchanged. This is not final art or a release.

## Run

Node 22.12+ (tested 24.19.0), npm 11.9.0:

```sh
npm ci
npm run dev
npm run typecheck
npm run lint
npm test
npm run build
npm run preview
```

Open the local URL printed by Vite. WASD moves relative to the camera; Shift runs,
drag orbits, wheel zooms, E operates the unusual book, Escape pauses.
The menu recovery action returns to the street; normal traversal never uses recovery.
The shelf stays open for this **proposed** mechanism variant.

Mobile: left joystick moves, right swipe orbits, Run toggles sprint, Inspect book
interacts, +/− zoom, and Pause opens settings. Touch controls auto-enable on touch-capable
devices with Low graphics; the menu also provides a manual toggle. Landscape is recommended.
See [mobile controls and evidence](production/MOBILE_CONTROLS.md).

Browser validation:

```sh
npx playwright install chromium
npm run test:e2e
npm run build
npm run test:production
```

If an existing compatible Chromium is available, set `BROWSER_EXECUTABLE_PATH`
to its executable. Tests launch their own localhost Vite process. No hosting
credentials, backend, account, or paid services are required.

## Module ownership

- `src/world/layout.ts`: proposed physical geometry, apertures, stair and route; shared by render, colliders, tests and evidence export.
- `src/game/movement.ts`: fixed-step Rapier character controller; used directly in browser and integration tests.
- `src/game/mechanism.ts`: guarded, idempotent shelf state; physical clearance confirms OPEN.
- `src/world/SecretShelf.tsx`: physics-tick adapter; visual shelf inherits the same kinematic body.
- `src/game/Camera.tsx`: player-relative orbit/zoom and spherical collision sweep.
- `src/game/OperativeProxy.tsx`: original skinned skeleton and procedural gait **proxy**, not final Operative.
- `src/game/runtime.ts`: semantic Zustand UI state separated from transient simulation data.
- `src/app/`: loading, error, pause, recovery, quality and accessible HTML controls.
- `production/`: geometry-derived review package; explicitly pending approvals.

## Verified baseline and decisions

Baseline main: `6f91a6582ccf43f99323466db26bc3c863f3bb05`.
Feature branch: `feat/engine-foundation`. The checkout was reconstructed through
the authenticated GitHub connector after shell Git authentication failed;
all original blobs, root tree and commit hashes were verified exactly.

Dependencies were checked using current npm peer metadata and official R3F/Rapier/Vite
documentation. React 19, Fiber 9 and Rapier 2 were selected as compatible majors;
exact versions are in package.json and package-lock.json. No forced peer overrides.

Locked: unchanged original logo, one continuous world, under-bookstore HQ, third-person
exploration and physical return. Proposed: all dimensions, 30 risers, slide direction,
stay-open behavior, controller/camera numbers and graphics targets. No proposal is ratified
by passing a test. No paid asset generation, merge or public deployment is authorized.

## Evidence reproduction

```sh
node --import tsx scripts/evidence-export.ts
python scripts/evidence-build.py --skill-root /path/to/build-3d-game-rooms
```

The Python evidence builder requires Pillow, plus NumPy/OpenCV for the upstream
opening-mask tracer. It projects the actual box mesh corners; it does not invent room
rectangles as a substitute for the model. Review `production/review.html` and
`production/evidence/geometry-checks.json`. A skill root can be omitted to regenerate
local projections, but that is not a new skill-validator run.

The unmodified upstream Function validator rejects pending approvals. It also mandates
Meshy pricing/credit fields for the procedural-only candidate; the package records this
limitation rather than inventing a price or approved spend. Zero credits were used.

## Deliberate production limitations

- Box-partition shells have genuine empty apertures but are not approved Blender Boolean
  production meshes. No local Blender executable was available at intake.
- Character/furniture are clearly marked engineering proxies. No final PBR maps, baked
  lighting, animation retargeting, GLB tiers or production asset streaming are claimed.
- Critical structural geometry stays resident. The shell/physics bundle loads lazily as a
  unit; production zone streaming must follow approved asset authoring.
- Low/Medium/High currently adjust DPR and shadows only, preserving every collider.
- Software-rendered headless browser timings are environment evidence, not target-device FPS.
- Core P0 has no required audio; environmental audio and cinematic cues remain P1.
- Supplied art publication rights and final character design still require owner review.

## Before M4 / release

Review the measured layout, stair/headroom, shelf sweep, camera route and prop references.
Record explicit Function approval before detailed production authoring. Then review
Blender source, rig, PBR/GLB assets and Form evidence; validate representative hardware
and Runtime evidence. Merge and public deployment require separate explicit approval.

## Current verification record

See [production/ENGINEERING_REPORT.md](production/ENGINEERING_REPORT.md) for observed
results, measured timings, defects corrected and pending approvals. A manual GitHub
Actions workflow is included; it has not been dispatched or billed by this work.
No hosted preview was published. The tested preview is local (`npm run preview`).

## Subsequent visual-pass and M4–M6 engineering checkpoint (2026-10-20)

A reversible, **non-physical** instanced environment detail pass and a strict future
authored-GLB evidence/admission policy have now been committed to this feature branch.
This does not mean M4, Form, M5, Runtime or M6 has passed. The complete change list,
gate blockers and unrun validation commands are documented in
[production/M4_M6_EXECUTION.md](production/M4_M6_EXECUTION.md). These changes do not
modify the original logo, authoritative world geometry, gameplay physics or input.

## M2 Function evidence completion checkpoint (2026-10-20)

M2 has a new, deterministic, source-linked spatial audit and Product Owner decision packet:
[production/M2_FUNCTION_GATE_REVIEW.md](production/M2_FUNCTION_GATE_REVIEW.md).
Observed checks use all 104 runtime boxes, 5 scheduled apertures, 30 stair risers
and 754 route samples; the recorded minimum horizontal clearance margin is 0.49 m
and minimum sampled route headroom is 3.20 m. Measurements are **static
engineering evidence, not human gate approval**. Source and reproducible checks:
`scripts/m2-function-audit.mjs` and
`production/evidence/m2-independent-function-preflight.json`.

The Build 3D Game Rooms Function validator still requires owner approvals and its
Meshy-specific positive credit configuration. This procedural asset pipeline has no
approved paid Meshy budget and will not fabricate one. Function Gate remains PENDING.
GitHub Actions attempts stopped at `startup_failure` before tests ran; the new
QA commands remain unverified on GitHub runner.


## M2 Function approval recorded — 2026-10-20

Product Owner explicitly wrote **“Setujui M2 A-D”** and the repository now records M2 Function owner approval for bookshop, passage and HQ. See `production/evidence/m2-owner-approval.json` and `production/M2_FUNCTION_GATE_REVIEW.md`. This supersedes the historical statements above calling M2 *owner approval pending*. The old upstream Build 3D Game Rooms Function validator **did not pass** due to its mandatory Meshy-only paid/provider schema and has not been rerun; this provider exception is preserved. Form, Runtime, external spending, public release and merge to `main` still require separate approval.
