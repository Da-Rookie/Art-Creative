# ART CREATIVE — IMPLEMENTATION HANDOFF
## DedDrop Production Engineering · V1.0

## CURRENT M4 WORK ENTRYPOINT — DEC-024 (2026-10-20)

> **Current local IDE override (31 Dec 2026):** Open the project folder directly in an IDE. Use local files as the only working context. Do not access hosted repositories, remotes, branches, PRs, or synchronize. All branch/remote instructions retained below are historical records only. Read `LOCAL_WORKSPACE.md` first.\n\n**STOP: Older foundation and new-branch instructions below are HISTORICAL V1 handoff, not the current executable source of truth.** The Product Owner has accepted the current connected Bookstore V3 → Stair V3 → HQ V2 M2 blockout after mobile forward/reverse walkthrough and safety/visual fixes. This authorizes M4 Blender asset authoring, not Form PASS or final Runtime certification.

Current authority, in order: `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json` → `production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md` → `docs/DECISION_REGISTER.md` DEC-020..024 → LIVE `src/world/layout.ts` → active Bookstore V3 / Stair V3 / HQ V2 manifests. Use the local project folder as the workspace; do not require a hosted repository or branch. Do not rebuild the accepted greybox.

Mandatory current source gate: `node scripts/verify-m4-source-authority.mjs`. For Blender, export the LIVE browser geometry with `node --import tsx scripts/export-connected-blockout.mts`, preflight the active `scripts/blender/m2_two_rooms_blockout.py` driver and call it through Blender headless as specified in the M4 Work handoff.

Old `production/rooms/*/room-layout.json`, `production/M4_HEADLESS_RUNBOOK.md`, and standalone `scripts/blender/m4_blender_review.py` CLI describe retired geometry and **MUST NOT** generate new `.blend` rooms. The last script still supplies a helper library for the CURRENT V3 wrapper only. Original logo and accepted collision-tested route are locked. No provider spending, main merge or deployment without explicit approval.

---


| Field | Value |
|---|---|
| File | `docs/IMPLEMENTATION_HANDOFF.md` |
| Purpose | Transfer documented project context into executable, reviewable Work milestones |
| State | **Execution brief** — implementation authorized only when explicitly requested through the Work prompt; production gates remain pending |
| Created | 2026-10-20 |
| Working context | Standalone local IDE workspace |
| Baseline | Documentation V1.1 on `main` |
| Agent policy | [`../AGENTS.md`](../AGENTS.md) |
| Product decisions | [`DECISION_REGISTER.md`](./DECISION_REGISTER.md) |
| Source of truth | [`README.md`](./README.md) |

 > **How to use:** This is a handoff for an agent working directly in the opened local project folder with available development and 3D authoring tools. The goal is code, assets, playable scenes and measured QA, **not** another planning-only document. Do not misrepresent development scaffolds as finished AAA art. A completed handoff is not a release approval.

---

## 1. State on handoff: known facts and nonclaims

**Repository contains:** the V1.1 documentation package, proposed world blockout JSON and the original DedDrop logo JPEG. At handoff drafting, no full runnable browser application, authoritative Blender room mesh or production player rig had been demonstrated.

**Product:** Art Creative — DedDrop, a single-player third-person 3D website. The character approaches a bookstore from a bounded street, enters a warm vintage shop, reveals a concealed bookshelf opening, descends a real U-return staircase, discovers a spacious high-ceilinged industrial cyberpunk HQ **directly under the store**, and can return on foot.

**Must preserve:** original DedDrop art, character direction, world connectivity, physical collision and reverse traversal.

**Drafts not equivalent to approval:** `SCOPE.md`, `PRD.md`, `BLUEPRINT.md` were reconstructed, not verbatim recovered originals. World scale, stair dimensions, book trigger and closing behavior are still proposed. Do not silently ratify anything just because a Markdown file exists.

**Production status at entry:** Function Gate **PENDING**; Form Gate **PENDING**; Runtime Gate **PENDING**; paid asset budget **UNAPPROVED**; commercial art rights **OPEN**; no measured application benchmarks.

---

## 2. Required intake / first execution sequence

1. Inspect the opened local folder, file tree and `package.json` if present. Do not assume source code exists.
2. Read `AGENTS.md`, `docs/README.md`, `docs/DECISION_REGISTER.md`, `docs/DOCUMENTATION_AUDIT.md`, then all domain documentation and `docs/WORLD_BLOCKOUT_PROPOSAL.json`.
3. Build a concise requirement-to-system/acceptance trace: **locked / proposed / open**, P0/P1/P2, test method and gating dependency.
4. Preserve the local working state before editing; do not create or synchronize remote branches.
5. Check local development capabilities: Node tooling, compatible dependency versions, browser runner, Blender availability, Build 3D Game Rooms skill and its validators, asset-export tools. **Report only tools actually available**.
6. Begin reversible foundation engineering now: application scaffold, 3D Canvas, physics world, character/camera proxy, controllable movement, collision-debug mode, loading/error handling and basic tests. Record setup/build commands.
7. In parallel, construct the **Function Gate evidence package**, geometry-backed floor plans and the 3D blockout to test the proposed basement and U-return stair.
8. Request targeted approval **only at a true pending gate**. Continue tasks not blocked by that gate.
9. Iterate into the first fully traversable vertical slice; progressively replace greybox with approved authored assets and polish.
10. Perform Form/Runtime gate review, measured benchmarks, license audit, then seek **explicit deployment approval**.

If the original repo differs from this description, trust verified HEAD and report the delta.

---

## 3. Product P0 — the non-negotiable playable vertical slice

| Journey step | Required working behavior | Not acceptable as final proof |
|---|---|---|
| 1 · Street | Spawn in bounded European-style street with legible vintage storefront | A static hero background |
| 2 · Bookshop | Physically pass through storefront opening and navigate meaningful shelves/furniture | Clicking a page link to “enter” |
| 3 · Discovery | Notice concealed book/shelf with accessible context prompt | Invisible click hotspot without clue |
| 4 · Secret mechanism | Accepted interaction visibly and physically opens a **real architectural aperture** | Swapping to a different 3D scene |
| 5 · Stairwell | Walk down U-return stairs with safe walls, railings, headroom, camera collision | Teleport, fall-through or fake slope portal |
| 6 · DedDrop HQ | Explore under-store HQ with a visible original image and identifiable command/server/workstation zones | 2D image set or distant inaccessible shell |
| 7 · Return | Walk all the way back to the street; no softlock | Reset button as the only return mechanism |
| 8 · Quality | Low/Medium/High presets, correct source logo, responsive UI, no fatal runtime errors | Screenshot-only or build-only acceptance |

P1: optional terminal interactions, audio-rich ambience, cinematic reveal, additional animation. P2: expanded story, mobile joystick, customization. Defer unapproved scope expansion.

---

**Numerical baselines are PROPOSED, not approved production geometry.**

## 4. Engineering contracts — what to build

### Core stack

**React + Vite + TypeScript**, **Three.js + React Three Fiber + Drei**, **Rapier** (`@react-three/rapier`), **Zustand**, Blender-authored GLB/glTF, PBR materials, LOD, texture compression and zone-level loading. Start with a maintainable single-page browser experience; no backend/account requirement for P0.

**Verify actual compatible package versions and choose a single package manager before initialization.** Record versions/lockfile and validate install/build in the agent environment.

### Runtime boundaries

- **Engine lifecycle:** one continuous Canvas and physics world; frame loop controlled and inspectable.
- **Input:** normalize WASD, Shift, E, orbit, zoom, Esc; no repeated E keydown.
- **Character:** third-person humanoid controller, collider, grounded locomotion, running, turns, stop/reverse, animation adapter. A **clearly labeled rigged proxy** can be used for early controller testing, not shipped as final art.
- **Camera:** orbit/follow, smooth damp, occlusion-aware tightening in stair/corridors and safe restore from cinematic.
- **World:** geometry/scene data, colliders, opening schedule and asset readiness owned separately from presentation.
- **Interaction:** candidate focus/range/LOS, typed commands and guards, deterministic shelf state, event de-duplication and UI feedback.
- **Door:** normalized authoritative progress drives visual shelf movement and its blocking collider. No timer-based visual/physics divergence; no premature walk-through.
- **Streaming:** essential surfaces/collision must be ready before enabling passage; no unloading physics floor under avatar.
- **Rendering:** grounded materials, baked/practical lighting baseline, constrained post-processing and quality presets.
- **UI/accessibility:** 3D + accessible HTML overlay, loading, error/retry, pause/reset, reduced motion.
- **Debug/test:** deterministic test hooks and physics overlays in development; isolate from production builds.

### Baseline world coordinate **PROPOSALS — NOT FINAL**

| Area | Proposed X | Proposed Z | Floor |
|---|---|---|---|
| Street | `[-9,9]` | `[-9,0]` | `Y=0` |
| Bookshop | `[-6,6]` | `[0,18]` | `Y=0` |
| Rear vestibule | `[2,5.5]` | `[18,20]` | `Y=0` |
| Stair core | `[1.45,5.55]` | `[18,25.7]` | `0 → -5.2` |
| HQ directly below shop | `[-11,11]` | `[-1,18]` | `Y=-5.2` |

HQ clearance proposed `4.4m`, underside `Y=-0.8`; U-return proposed 2 flights × 15 risers. **These are approximate validation inputs** from `WORLD_BLOCKOUT_PROPOSAL.json`. Geometrically check floor slab thickness, upper/lower landing footprints, actual stair span, headroom and continuous traverse. **Do not blindly hard-code these as approved production geometry.**

---

## 5. Immutable logo / art provenance test

Canonical repository path:

`public/assets/brand/deddrop/deddrop-logo-original.jpeg`

Expected SHA-256:

`b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f`

Use the complete source JPEG unmodified, preserving its original aspect. The logo must be passively visible in the HQ P0 reveal; an optional lore UI is P1.

At intake and in build QA, check the **raw local JPEG bytes** against the expected hash. Mapping as a texture does not permit creating a modified substitute. Do not alter the original image or present an AI recreation as the official logo. Verify license/provenance before a public/commercial release.

---

## 6. Milestone implementation plan

### M0 — Local intake and quality foundation

**Work allowed immediately with handoff authorization.**

Deliver:
- Verified repository baseline and list of pending approvals.
- Local working copy with a recoverable baseline.
- Dependency compatibility note, package manager, committed lockfile.
- Running React/Vite/TS + R3F + Rapier application.
- Commands that actually work: lint, typecheck, build, smoke/unit test.
- A simple accessible loading/fallback UI.
- Small, reviewable commit(s).

**Exit:** app boots and builds; no accidental production deploy; unapproved scope remains marked pending.

### M1 — Third-person locomotion and test geometry

**Allowed for reversible prototype work.**

Deliver:
- Rapier character controller, collision capsule, grounded walk/run/turn and safe reset.
- Follow/orbit/zoom camera with occlusion test geometry.
- Movement and camera tests in narrow hall and stair proxies.
- Input de-duplication, pause/focus-loss recovery.
- Explanatory overlay labeling proxy assets as **prototype**.

**Exit:** recorded running browser capture shows real movement and collision; tests don't merely inspect source files.

### M2 — Function Gate / dimensional spatial validation

**Approval gate before costly, final world/hero 3D asset production.**

Produce:
- `room-brief.json`, `props.json`, `room-layout.json`, `openings.json`, `milestone-reviews.json` or equivalent valid skill package for each gameplay area.
- Actual geometrically consistent plans: bookshop lower plan, HQ basement plan, reflected-ceiling plan, wall elevations and U-stair longitudinal/transverse sections.
- Structural wall/ceiling/substrate with measured openings and Boolean cutting masks.
- Camera/character path, primary sight lines, collision/clearance checks and valid return route.
- Verified footprint position directly beneath bookstore.
- Record numerical changes if the 5.2m drop/30-riser concepts fail engineering tests.
- Run relevant **Build 3D Game Rooms** Function validator **if available**; if unavailable, document exact absence and use transparent equivalent checks rather than claiming skill compliance.

**Exit:** Product Owner explicitly approves the real evidence; until then, do not call final structural design production-ready.

### M3 — Full greybox traversable vertical slice

**Can be developed in parallel with M2 for validation; must remain clearly PROTOTYPE until Function approval.**

Deliver:
- Street storefront and traversable bookstore shell.
- Real hidden shelf aperture, deterministic interaction, animated blocker synchronized with collider.
- Real physical U-return staircase with calibrated capsule and camera clearance.
- Connected HQ greybox **directly beneath** bookshop.
- Two-way complete journey and no reload/teleport.
- P0 original unchanged logo visible at meaningful HQ arrival.

**Exit:** reproducible browser walkthrough including return; collision QA and failure recovery. Function approval required before graduating this geometry to final production.

### M4 — Form-approved asset production

**Must await relevant Function approvals for affected assets/rooms.**

Deliver:
- Approved original character visual concept/turnaround, skeleton and animation source/license.
- Authored and verified Blender structural meshes (continuous walls/floors/ceilings, exact Boolean openings).
- Bookshop detailed fixtures, cohesive modular props, full HQ systems/workstations/server zone.
- Realistic PBR/lightmap/UV and GLB exports with source provenance.
- Functional secret shelf model and rigged avatar.
- Four corner + three ceiling validation views and semantic contact/collision checks.
- Low/Medium/High asset tier and budget profile.

**Exit:** actual Form Gate evidence and Product Owner approval. No credit-spend automation.

### M5 — Interactive integration, polish and performance

**After assets/evidence are approved where required.**

Deliver:
- Replaced prototype visuals without breaking scene geometry/colliders.
- Stable animations (idle/walk/run/turn/stairs), interaction cues, optional cinematic HQ reveal.
- Lighting transition warm bookstore → industrial stair → cyan/magenta HQ.
- Environmental sound, mute and reduced-motion options.
- Asset prefetching/LOD/instancing/texture compression.
- Automated tests + screenshots, measured resource profiles for target hardware.

**Exit:** P0 gameplay and visual quality validated; no fatal broken transitions and documented remaining P1/P2 items.

### M6 — Runtime approval, release readiness and deployment handoff

**Do not deploy publicly until explicitly approved.**

Deliver:
- Actual browser QA recordings/screenshots from target viewports and tested devices.
- End-to-end forward + reverse movement; book trigger idempotency; shelf/collider sync.
- Real frame time/FPS data per tested hardware; loading times and any limitations.
- License/attribution/provenance review (especially logo, third-party meshes, animation packs, textures/fonts).
- Security/secret/dependency checks; production build.
- Owner-facing handoff: local file change summary, preview (if authorized), runbook, known issues and release checklist.

**Exit:** explicit Runtime Gate sign-off, merge/deploy approvals and reproducible release instructions.

---

## 7. Checkpoint / blockers ledger

| ID | Type | Current state | Unblocker |
|---|---|---|---|
| HB-01 | Foundational reconstructed Scope/PRD/Blueprint text | **Pending ratification** | Product Owner review of revised source texts |
| HB-02 | Approved dimensional world plans / actual opening/stair geometry | **Pending Function Gate** | Measured plans, masks, collider/camera review, explicit sign-off |
| HB-03 | Exact book/slide/stay-open mechanic | **Proposed only** | Product Owner selects behavior after mechanic preview |
| HB-04 | Final character look/rig and animation sourcing | **Proposed only** | Visual concepts, rights check and approval |
| HB-05 | Meshy/paid asset credits | **Not authorized** | Per-task reference, price and cost approval |
| HB-06 | Commercial/public use rights to logo/assets | **Open** | Rights/provenance confirmation |
| HB-07 | Performance target hardware and budget | **Unbenchmarked** | Representative browser hardware captures |
| HB-08 | Public production deployment | **Not authorized by handoff** | Explicit approval after Runtime Gate |

**Not blockers to M0/M1:** incomplete art approvals, exact basement geometry, character final look, Meshy availability or deployment domain. Build reversible software/greybox groundwork and tests while those wait.

---

## 8. Engineering quality gates and verification

Every module or slice must have testable acceptance, not self-attested compliance.

**Minimum checks when applicable:**
- Install and dependency resolution recorded.
- `typecheck`, `lint`, unit and production `build` pass.
- Player controller physics verified in browser and representative scene.
- Full-world traversal on actual geometry once built.
- Hidden-shelf command accepted once, no stuck `opening` state.
- Collider and visual movement driven by same world state; no invisible blocker.
- Camera cannot pass through shelf, structural walls or stair landings.
- Return path from HQ to street is navigable without reset.
- Canonical JPEG raw file SHA check; on-screen image maintains aspect ratio.
- No runtime console errors, unwarranted full Canvas remount or missing collision when zones stream.
- Accessibility: readable E prompt, keyboard menu/pause, no unskippable strobe.
- No assertions of 60fps without measured hardware/frame-time evidence.

**Review evidence format:** screenshot or short video, test command/summary, device/browser, commit SHA, issues discovered, and clear gate status.

---

## 9. Local file changes and protected assets

- Work directly in the opened project folder. Do not access hosted repositories, remotes, branches, or PRs.
- Make small logical file changes and preserve a recoverable local baseline.
- Preserve original `docs/` decisions and include explicit rationale for technical corrections.
- Do **not** alter the original logo JPEG, including recompression or re-export.
- Keep asset binaries, test evidence and builds organized; do not include secrets, large generated caches or `node_modules`.
- Local Git is optional and must not be used for synchronization. Do not reset, clean, rewrite history or discard local changes.

---

## 10. Required Work progress report template

At each material milestone report:

| Topic | Required entry |
|---|---|
| Current stage | M0–M6 |
| Local file state | Paths changed and local change summary |
| Working features | Verified in real browser vs proxy |
| Files/modules | Actual files changed |
| Test evidence | Commands, outcomes and screen captures |
| Function/Form/Runtime gates | `PENDING`, `BLOCKED` or `PASSED` with **approval reference** |
| Design blockers | Exact actionable question, proposed recommendation |
| Performance | Actual devices and measurements or `not measured yet` |
| Licensing/cost | Actual third-party usage or pending approval |
| Next step | Concrete executable engineering task |

Do not spend the whole run repeating prior planning, requesting generic permission to code, or claiming a ready-to-ship app from initial scaffolding.

---

## 11. First Work delivery expected

**In the first substantive execution pass**, aim to:
1. Show a valid local workspace/decision intake.
2. Establish a safe local working baseline.
3. Make a runnable, tested TypeScript/R3F/Rapier foundation.
4. Demonstrate the controllable third-person physics proxy and camera, or explicitly report the environment blocker preventing a browser demo.
5. Begin a **true** dimensioned Function-Gate layout/camera/physics clearance package.
6. Record changed local paths plus test outcomes.
7. Request only the **precise outstanding Function/visual/spend approval** needed for the next gated step.

**Do not treat this first pass as permission to deploy publicly.** Continue milestone execution after review.

---

## 12. Success definition

This project succeeds when a visitor can open the production-ready browser app, **control a believable hooded Operative**, physically explore a cohesive bookstore, trigger a secret mechanically plausible bookshelf, descend connected stairs to a detailed DedDrop HQ **directly beneath the store**, see the **unaltered original logo**, and walk back outside—while visuals, physics, camera, interaction, audio, loading, accessibility and measured performance are credible for the documented target devices.

**End — Implementation Handoff v1.0**