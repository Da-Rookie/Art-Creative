# M5 Runtime GLB Adoption — Review Checkpoint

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
