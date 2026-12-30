# DedDrop — implementation and review record

Date: 2026-10-20. Branch: `feat/engine-foundation`.
Baseline main: `6f91a6582ccf43f99323466db26bc3c863f3bb05`.
First implementation commit: `1c1d0fcc473e91fb0b97b92a5604e35adada58af`.

**This is a playable engineering prototype, not production-final art or gate approval.**
All V1.1 source documents, AGENTS.md and original logo remain byte-identical.
No merge, public deployment, paid asset purchase or generation credits were used.

## Implementation status

| Milestone | Implemented evidence | Status |
|---|---|---|
| M0 | Pinned compatible stack, lockfile, feature branch, build/lint/tests, loading/error UI | Engineering implemented and tested |
| M1 | Shared fixed-step Rapier capsule controller, walk/run/turn, camera orbit/zoom/sphere sweep, focus pause, recovery, skinned animation proxy | Engineering implemented; final rig remains pending |
| M2 | Three room packages, measured plans/ceilings/elevations/sections, opening masks and manifests | Function Gate PENDING owner review and final references |
| M3 | Continuous street/shop/shelf/U-stair/HQ geometry, reversible physical route, deterministic shelf and original logo | Playable validation candidate; numerical design remains PROPOSED |
| M4 | No final asset authoring performed | BLOCKED by relevant Function approvals and approved character/prop references |
| M5 | Basic quality presets, instanced books and warm/cool lighting prototype | Final asset integration, LOD/streaming/PBR/audio and device optimization pending |
| M6 | Automated local browser evidence, source/build checks and manual CI definition | Runtime Gate, merge and deployment approvals PENDING |

## What to review

Open [spatial review](review.html) with its adjacent files intact. It includes the actual
mesh-derived bookstore/HQ plans, reflected ceiling plans, stair sections, wall elevations,
opening schedule and traced masks. [Geometry checks](evidence/geometry-checks.json) report:

- Bookstore floor: 216 m²; HQ floor: 418 m². Entire bookstore footprint is contained above HQ.
- HQ proposed floor Y=-5.2 m, clear height 4.4 m; real U-return staircase with 30 risers.
- Five actual empty wall apertures; prototype box partitions, not a final Blender Boolean mesh.
- Minimum sampled tread/landing-centre overhead clearance: 3.2 m. This is not an exhaustive swept-volume, architectural-code or structural certification.
- Shelf slide X=-2.15 m and stay-open behavior remain PROPOSED. Passage clearing is confirmed against its physics collider.

Use [HQ arrival capture](evidence/runtime/06a-hq-arrival.png),
[open shelf](evidence/runtime/03-passage-open.png),
[turning landing](evidence/runtime/05-turn-landing.png) and
[return to street](evidence/runtime/07-return-street.png) alongside the measured plans.
The humanoid, furniture and shells are plainly visible engineering proxies.
The logo is the original 1536×858 JPEG, full frame and aspect ratio, with no image processing.
SHA-256: `b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f`.

## Defects found and corrected

- The initial logo frame occluded the texture plane. The backing/frame was moved behind the original image; actual arrival and near-view screenshots now show the complete art.
- The initial command-table placement narrowed the central return lane. Its candidate X centre changed from -1.7 to -2.6 m; regression physics tests cover centre and ±0.35 m routes.
- Re-entrant JavaScript Rapier query filters caused borrowed-WASM errors during teardown. Native query flags and collider/body exclusions replaced them. Tests now release controllers/worlds without swallowing errors.
- The obsolete soft-shadow constant was replaced with the supported PCF shadow mode.
- A browser test timed out because it released/repressed keys every short pulse and logged an assertion for every collider each sample. It now retains real key states between samples and asserts the full intersection set once. Actual route, physics and clearance assertions remain in place; no teleport/test control API was added.

## Tool and environment limits

Blender was not available locally; no `.blend`, final GLB, baked PBR, UV/LOD or production
character claim is made. All procedural geometry is original project work; see
[asset provenance](../ASSET_PROVENANCE.json).

The Build 3D Game Rooms skill's unmodified create/trace/validate scripts were run.
[Tool hashes](evidence/skill-tool-provenance.json) and each room's `function-validator.txt`
record actual execution. All three Function validators return failure while approval
fields are pending. They additionally require Meshy pricing/positive credit fields for
this procedural-only candidate. Those fields were not fabricated to force a pass.

Standard Playwright browser downloads returned invalid archives. Chromium 133.0.6943.0
from `@sparticuz/chromium@133.0.0` was extracted outside the repository, without archive
ownership changes, after the package's automatic extraction hit `chown EINVAL`.
The real browser ran with ANGLE/SwiftShader software rendering. This is not target GPU
performance validation. The runbook supports a normal Playwright browser installation.

Vite still reports large Three/Rapier chunks: Three 736.66 kB raw / 186.74 kB gzip;
physics 2236.62 kB raw / 842.32 kB gzip. The shell loads the game bundle lazily;
critical safety geometry stays resident. This does not replace production zone streaming.
Upstream Three Clock/Rapier initialization deprecation warnings remain; they are not
fatal browser errors. No external asset or font service is required at runtime.

A manual GitHub Actions workflow is included but has not been dispatched. No hosted
preview was published; the verified build is available via `npm ci`, `npm run build`,
`npm run preview` after checking out this branch. The initial milestone delivered desktop keyboard/mouse controls. The subsequent
[mobile controls update](MOBILE_CONTROLS.md) adds touch gameplay for owner review.

## Decisions needed before final authoring

1. Review and explicitly approve or revise the proposed dimensioned bookstore/HQ layout,
   shaft/stairs, openings, shelf slide/stay-open mechanism, clearance and prop envelopes.
2. Review final isolated prop references and original Operative concept/turnaround. The
   current proxy is not a request to approve a finished character design.
3. Function completion needs those approvals; final Blender/GLB assets then require Form
   evidence and approval. Final hardware benchmarks and Runtime approval follow asset integration.
4. Confirm publication rights for supplied art before public release; paid services,
   main merge and public deployment each require the applicable separate authorization.

AGENTS.md and IMPLEMENTATION_HANDOFF.md require these approvals before M4/final authoring.
The engineering work above proceeds without silently approving any design decision.

## Observed verification results

- `npm run lint`: PASS after source and test tooling changes.
- `npm test`: 15/15 PASS (7 mechanism, 8 real Rapier geometry/brand tests).
- `npm run build`: PASS, including TypeScript and immutable-logo checksum.
- `npm run test:e2e`: 3/3 PASS in approximately 2 minutes; full keyboard street → HQ → street, real orbit input on landing, camera position checks against static colliders, shelf pause/idempotency/synchronization, quality changes, focus loss, recovery and missing-asset failure UI.
- Full route: one persistent Canvas, zero recovery/respawn calls, one accepted shelf interaction, zero normal-journey browser errors.
- `npm run test:production`: PASS against built `dist`, no debug hook, one Canvas, no browser errors. This smoke test checks boot/UI; full displacement is measured by the separate instrumented development-build route.
- `npm audit --omit=dev`: zero reported production dependency vulnerabilities at execution time; not a security certification.
- Protected-file diff against baseline: empty.

Raw evidence: [journey and frame samples](evidence/runtime/journey.json), [browser test summary](evidence/runtime/browser-tests.json), [production smoke](evidence/runtime/production-smoke.json), [dependency audit](evidence/runtime/dependency-audit.json).

### Software-rendered timing sample

Chromium 133.0.6943.0, ANGLE Vulkan SwiftShader Subzero; stationary HQ, 1440×900 CSS viewport, six-second RAF window per mode after 0.5-second settling. First partial interval excluded from statistics. These are short software-rendering measurements, not representative-device benchmarks or passed 30/60 FPS targets. HUD render counters are rolling and are not used to compute the per-mode frame statistics below.

| Preset | Mean FPS | p50 frame ms | p95 frame ms | Samples |
|---|---:|---:|---:|---:|
| low | 5.56 | 166.50 | 316.60 | 33 |
| medium | 5.39 | 216.60 | 249.90 | 30 |
| high | 2.59 | 400.00 | 1116.70 | 15 |

The prototype does **not** meet a demonstrated production FPS budget. Real GPU/device profiling, camera sweep coverage and final asset optimization remain required before Runtime approval.
