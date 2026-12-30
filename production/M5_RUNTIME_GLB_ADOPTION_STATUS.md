> **Historical checkpoint notice — 31 Dec 2026:** Branch names, commit identifiers, CI runs and hosted-service references in this file describe earlier recorded validation attempts. Preserve them as evidence; do not treat them as current IDE instructions or retrieve a remote version. Current work must follow `LOCAL_WORKSPACE.md` and the local files.\n\n# M5 Runtime GLB Adoption — Review Checkpoint

## Runtime review follow-up — 21 Dec 2026

This follow-up keeps the existing M5 review candidate reversible and does not mark Form or Runtime complete.

### Source updates pushed after the initial review

- `src/world/World.tsx`: the temporary `ArtDirectionPass` is no longer mounted over the reviewed GLB scene. The GLB tier set remains the visual source; the connected layout remains the collision source.
- `src/world/World.tsx`: reduced the broad cyan/magenta HQ light wash to localized warm-neutral and desaturated-cyan practical accents; reduced the ceiling-strip emissive intensity. The original DedDrop JPEG and its rendering path were not changed.
- `tests/runtime-scene-wiring.test.ts`: added source-wiring regression checks for GLB presence, no temporary overlay mount, direct Rapier collider placement, moving shelf visual/collider pairing, and localized HQ lighting.

### Verification boundary for this follow-up

- **Source inspected:** latest feature-branch `World.tsx`, `RuntimeGlbAssets.tsx`, `SecretShelf.tsx`, `layout.ts`, GLB manifest and relevant gameplay tests.
- **Existing preview evidence:** Vercel deployment for commit `437efdb` was observed as **READY** before this follow-up. That build does not include the later commits listed below.
- **NOT RUN in this execution:** `npm run typecheck`, `npm run lint`, `npm test`, production build, browser/WebGL visual review, and device profiling. The new regression tests are committed but have not been executed here.
- **PENDING:** verify the latest commit in a fresh preview/browser session; owner review of Bookstore/facade alignment, floor contact, stairs, moving shelf, HQ arrival and logo; final Form/Runtime gates.

### Follow-up commits

- `437efdb` — remove temporary art-direction overlay.
- `d3cbe84` — localize HQ practical lighting.
- `6e54e15` — add runtime scene-wiring regression test.
- `2d31158` — correct runtime asset-path assertions in the regression test.

No binary GLB or logo asset was modified. No `main` merge or production release was performed.


## Build integrity + Bookstore floor regression follow-up — 21 Dec 2026

### Implemented
- Added `scripts/verify-runtime-assets.mjs` and wired it into `npm run build` before TypeScript/Vite. It checks the 15 manifest entries, all 15 runtime URLs, expected asset ID/tier coverage, file sizes, and SHA-256 hashes.
- Added runtime regression assertions in `tests/runtime-scene-wiring.test.ts` for the Bookstore `shop.floor` collision contract and spawn elevation, plus every GLB tier's manifest URL, byte size, and SHA-256 hash.
- Kept the connected V3/V2 layout as collision authority. No geometry, player spawn, shelf motion, original logo, or binary GLB was changed in this follow-up.

### Build evidence
- **PASS — Vercel preview READY:** commit `c83477225fe7a0573baa30a1c9e6fb615fa73623`.
- **PASS — original brand:** canonical JPEG SHA-256 matches the locked value.
- **PASS — runtime GLB integrity:** build log confirms `15 files, all sizes and SHA-256 hashes match`.
- **PASS — TypeScript + Vite production build:** Vite 8.3.4 transformed 591 modules and completed the production build.
- **WARNING:** physics chunk remains approximately 2.24 MB uncompressed (842 KB gzip); no device performance claim is made.

### Automated test boundary
- GitHub Actions was changed to run on pushes to `feat/engine-foundation` as well as manual dispatch.
- The push did trigger the workflow, but GitHub reported `startup_failure` and created no jobs. This is a runner/workflow-startup blocker; it is not evidence that the test suite passed or failed.
- **NOT RUN:** `npm test`, `npm run lint`, Playwright E2E, browser/WebGL walkthrough, device profiling, and actual end-to-end traversal in this execution.
- The new regression test is committed but remains **unexecuted** until GitHub Actions can create a job or a full development runner is available.

### Current preview and gates
- Preview: https://deddrop-eeaslj0er-darookies-projects.vercel.app
- Latest branch commit: `c83477225fe7a0573baa30a1c9e6fb615fa73623`.
- Pending owner runtime review: Bookstore floor contact, facade/GLB alignment, shelf motion and passage clearance, stair transitions, HQ arrival, and unchanged logo framing.
- Function blockout acceptance remains the project baseline. Form Gate, final Runtime Gate, target-device performance, and production release remain **PENDING**.
- No merge to `main` and no production deployment were performed.


---

**Branch:** `feat/engine-foundation`  
**Scope:** activate the existing M4 GLB tiers as the visual source for the connected runtime, for Product Owner visual review.  
**Owner direction:** all GLB cross-checks and asset reviews are treated as approved for this runtime review pass. This does not claim independent browser/WebGL verification.

## Implemented

- Exposed all 15 existing GLB files under `public/assets/deddrop/runtime/` by reusing the exact Git blobs from the M4 review folder; no binary was regenerated or modified.
- Added `manifest.json` with each asset's source path, byte size, SHA-256, triangle count, mesh count, and compression metadata.
- Added `RuntimeGlbAssets.tsx`, selecting one Low/Medium/High tier for each environment asset using the existing graphics-quality setting.
- Updated `World.tsx` so Bookstore, facade, stairs, and HQ visual geometry comes from GLB. Existing connected V3/V2 Rapier collider boxes remain separate and unchanged.
- Updated `SecretShelf.tsx` to display the shelf GLB under the existing kinematic rigid body while retaining its existing collider and interaction state machine.
- Updated the menu/HUD wording to identify this as a GLB asset review build.

## Asset inventory

| Asset | Low | Medium | High |
|---|---:|---:|---:|
| Bookstore | 134,066 tris | 349,486 tris | 1,226,158 tris |
| Facade | 1,520 tris | 2,784 tris | 8,080 tris |
| HQ | 124,750 tris | 264,578 tris | 627,418 tris |
| Secret Shelf | 8,150 tris | 21,334 tris | 80,662 tris |
| Stairs | 132 tris | 7,652 tris | 9,236 tris |

The exact SHA-256 and file-size values are recorded in `public/assets/deddrop/runtime/manifest.json`.

## Preserved

- `src/world/layout.ts` remains the spatial and collider authority.
- Rapier collider definitions and the shelf's movement/interaction state machine were not replaced.
- The canonical original DedDrop logo path and rendering are preserved.
- No changes were made to GitHub `main`; no merge or production deployment was performed.

## Verification status

- **PASS:** 15 runtime GLB paths exist in the feature branch.
- **PASS:** all 15 public runtime paths reference the exact same Git blobs as their M4 review-source counterparts.
- **PASS:** source wiring and manifest are committed.
- **NOT RUN:** TypeScript, lint, unit tests, production build, real browser loading, WebGL visual inspection, and device performance tests. The repository validation workflow is configured for manual dispatch, and no browser session was available in this execution.
- **PENDING:** Product Owner visual review of the actual loaded scene; final Runtime Gate and device profiling.

## Important review notes

The GLBs are loaded as visual geometry in the connected world coordinate frame. The original blockout visuals are no longer rendered by `World.tsx`, but their Rapier collision volumes remain. The Secret Shelf GLB is translated into the existing moving body's local frame.

The first browser review should pay particular attention to coordinate alignment, storefront/facade fit, stair-to-landing transitions, shelf movement and clearance, HQ arrival, logo placement, and any visual overlap with the retained collision layout. Any mismatch should be corrected before Runtime Gate approval.


## Owner-directed full-detail review override — 21 Dec 2026

**Preview override status: PASS (owner-authorized for inspection only).**

- Added `fullDetailReview` to the runtime session with a default of `true`.
- The world now resolves the asset tier to `high` while this override is enabled. This applies to Bookstore, facade, stairs, HQ, and the shelf component because the same resolved asset tier is passed through the runtime quality selection.
- The graphics preset is deliberately independent: Low still controls DPR and shadows on touch devices. The override does not force High shadow maps or raise the graphics preset.
- Added a menu checkbox, **Full-detail asset review**, so the owner can disable the override and compare the normal Low/Medium/High LOD selection.
- Added source-wiring regression coverage for the default override, menu control, and independent graphics preset.
- No GLB binary, source Blender scene, collider, player route, shelf travel, or original logo was changed.

**Gate boundary:** this PASS is only the owner-authorized *preview override*. It is not a formal M4 Form Gate approval or M5 Runtime Gate approval. The existing Form evidence matrix remains authoritative and still records incomplete Bookstore per-group closeups, incomplete individual HQ microdetail review, missing WebGL/live-route verification, and pending human artistic acceptance. These checks have not been converted to PASS. Runtime/device profiling and live browser route verification remain pending.

**Verification in this execution:** source files and manifest wiring were re-read after the commits. Automated typecheck, lint, Vitest, production build, authenticated browser/WebGL inspection, and device profiling were not executed in the available workspace. The next deployment must be checked against the exact feature-branch commit before relying on the preview.


## Verification update after preview build — 21 Dec 2026

This section supersedes the earlier “NOT RUN” statement above for the build checks only.

- **PASS — Vercel Preview READY:** deployment `dpl_5jLjUUVpRS323SHHrSQFHsyqdNjf`, commit `c3290bcfded5527a2c50b208d98e1a70d64a18e6`.
- **PASS — `npm run build`:** Vercel ran brand verification, runtime GLB verification, `tsc --noEmit`, and Vite production build. Vite transformed 591 modules and finished successfully.
- **PASS — brand integrity:** original DedDrop JPEG SHA-256 matched the locked value.
- **PASS — runtime asset integrity:** all 15 GLB files matched manifest byte sizes and SHA-256 hashes.
- **WARNING — bundle size:** physics chunk is 2,236.62 kB minified (842.32 kB gzip); existing Vite 500 kB chunk warning remains.
- **NOT RUN:** Vitest, ESLint, Playwright/E2E, device profiling, and interactive gameplay review.
- **GitHub Actions:** run `50828315963` ended in `startup_failure` before any job started; this is not a test result.
- **Browser access boundary:** the Preview URL returned HTTP 302 to Vercel SSO from the available browser session. The deployment is READY, but authenticated WebGL gameplay was not inspected here.

The preview is ready for owner inspection at:
`https://deddrop-git-feat-engine-foundation-darookies-projects.vercel.app`


## Structural shell restoration + complete asset audit — 21 Dec 2026

### Root cause established from source and GLB contents
- The M4 Blender authoring script deliberately hides accepted M2 envelope reference meshes before exporting detail GLBs (`hide_render=True`, `hide_set(True)`, “Exact accepted envelope reference, excluded from detail GLB”).
- The previous M5 runtime mounted the detail GLBs but only mounted the accepted layout boxes as invisible Rapier colliders. It did not render the structural substrate.
- GLB inspection confirms the Bookstore High scene has 23 material meshes, but no plaster/concrete structural material set. Stair High has 4 material meshes and no concrete shaft enclosure. Therefore, High LOD alone could not close these areas.
- HQ High contains a concrete material shell and is intentionally excluded from the new visible shell to avoid double surfaces.

### Implemented in runtime
- Added `src/world/structural-shell.ts`: derives visible structural floor/wall/ceiling boxes from the same connected runtime layout and Stair V3 blocks.
- Added `src/world/StructuralShell.tsx`: renders PBR textured structure for Street, Bookstore and Stair V3 using original local concrete-v2, plaster-v2, parquet and oak-v2 maps; world-sized UVs avoid long wall/floor texture stretching. Added Bookstore wall skirting/crown trim and a timber reveal around the secret shelf opening.
- Mounted `<StructuralShell />` before runtime detail GLBs in `src/world/World.tsx`.
- Rapier colliders remain independent and unchanged. The structural opening geometry comes from the same segmented wall cells, preserving the front entrance, windows and secret rear doorway.
- HQ shell is not duplicated. Original logo source and display are unchanged.
- Added test coverage in `tests/runtime-scene-wiring.test.ts` for visible shell wiring, PBR maps, Bookstore floor/ceiling and Stair shaft enclosure.

### Asset and design-manifest reconciliation
- Audited all **15 runtime GLB tiers** (five families × Low/Medium/High) against runtime manifest and GLB export receipts.
- Audited **25 image assets** under `production/authoring/m4/textures/`: 24 original PBR maps plus the fictional-book atlas.
- Reconciled all **50 Bookstore dressing groups** with the M4 native authoring receipt: 49 MODELED_REVIEW_CANDIDATE, 1 MATERIAL_REVIEW_CANDIDATE. The outdated all-NOT_STARTED Bookstore manifest fields are corrected to reflect the receipt.
- Reconciled all **188 HQ microdetail groups** with native authoring receipt: 177 modeled, 4 assembly/material review, 1 immutable source, 5 reserved constraints, 1 runtime-camera review candidate. The stale design-stage mesh flags are reconciled with actual native object presence.
- Added `production/generated/m4-production/review/owner-review-20261221/ASSET_AUDIT.md` and `asset-audit.json` with the full 15-GLB inventory, hashes, sizes, triangle counts, texture file list, group reconciliation and structural findings.
- All present GLB assets and design groups have owner-preview review status. This does not turn reserved constraints into mesh assets or certify missing live Runtime evidence.

### Verification boundary
- Existing latest READY Preview from before the shell restoration must not be treated as containing this shell code.
- **Pending in this update:** Vercel build for the structural-shell commit, browser/WebGL/mobile traversal, device performance profile, unit-test execution and final owner Form/Runtime acceptance.
- Full-detail review override remains ON by default and applies to the world GLBs and moving shelf.


### Vercel verification for structural shell commit — 21 Dec 2026

- **PASS — Preview READY:** deployment `dpl_36W4m1CJ7oXRwM5pWzDkPCCLcCZR`, commit `50e213930b4212444f7a7f4430d69306e73c384a`.
- **PASS — TypeScript:** `tsc --noEmit` completed; the production build proceeded to Vite bundling.
- **PASS — brand integrity:** the original DedDrop JPEG byte hash matched the locked value.
- **PASS — runtime GLB integrity:** all 15 files matched manifest byte sizes and SHA-256 hashes.
- **PASS — Vite production build:** 605 modules transformed; the structural shell and 12 PBR map assets were bundled; build completed successfully.
- **WARNING — bundle size:** physics chunk remains 2,236.62 kB minified / 842.32 kB gzip, above Vite's 500 kB warning threshold.
- **GitHub Actions:** run `50833662365` ended as `startup_failure` before a job was created. This is not a test-suite result.
- **Live browser boundary:** the available browser session redirects the private Preview URL to Vercel SSO. Live WebGL appearance and device traversal have not been inspected here.

Preview alias: `https://deddrop-git-feat-engine-foundation-darookies-projects.vercel.app`
