# DedDrop — Complete Asset Audit & Owner Preview Review

**Audit date:** 21 December 2026  
**Repository branch:** `feat/engine-foundation`  
**Audit candidate:** `4158c2d5c5a76b7bd0b25fb30a96ddfe84da8590cfd67687b61b121b79d14b14`  
**Owner preview review:** PASS — 15/15 runtime GLB tiers, 50/50 Bookstore dressing groups, 188/188 HQ microdetail groups reconciled.  
**Formal Form / Runtime gates:** remain separate and pending.

## Executive finding

The screenshot problem was not solved by forcing GLB High quality because **the GLBs were being used as if they were complete building shells**. They are not all complete architectural packages.

The M4 authoring script explicitly hides the accepted envelope reference objects before exporting the detail GLBs (`hide_render=True`, `hide_set(True)`, “Exact accepted envelope reference, excluded from detail GLB”). The M5 runtime then rendered the detail GLBs but used the connected floor/wall/ceiling layout only as invisible Rapier colliders. As a result, Bookstore and Stair detail props were visible while their structural substrate was not.

### Runtime structural repair

The runtime now renders a visible shell from the *same approved connected layout geometry*:

- **Street + Bookstore:** visible floor, plaster side/rear walls, front wall segments around the approved openings, glass panes, ceiling, parquet/PBR surfaces, skirting and secret-shelf reveal.
- **Stair V3:** visible concrete landing floors, shaft walls and ceiling from the actual 208-part Stair V3 blockout. Stair treads and handrails remain the existing M4 detail GLB.
- **HQ V2:** existing High HQ GLB contains the concrete shell; no second shell is overlaid, avoiding duplicate surfaces and z-fighting.
- **Physics:** Rapier colliders, player path, shelf travel, 5 approved openings, spawn and the original logo were not changed.

Implementation: `src/world/StructuralShell.tsx` and `src/world/structural-shell.ts`, mounted from `src/world/World.tsx`. It uses the source layout for dimensions and locally authored PBR maps; it does not create an alternate floorplan.

## 1. Runtime GLB inventory — all 15 files

All 15 files are mapped by the manifest and have matching byte sizes and SHA-256 values in the Vercel production build evidence. Every tier is marked `PASS_FOR_OWNER_REVIEW` for inspection.

| Family | Tier | Size | Triangles | Material meshes | Micro-objects omitted | SHA-256 |
|---|---:|---:|---:|---:|---:|---|
| hq | HIGH | 9.19 MB | 627,418 | 32 | 0 | `82d24c47e3242201…` |
| hq | MEDIUM | 7.30 MB | 264,578 | 32 | 0 | `08d9e58b0973d138…` |
| hq | LOW | 6.46 MB | 124,750 | 32 | 1073 | `54e9bb932a275392…` |
| bookstore | HIGH | 7.56 MB | 1,226,158 | 23 | 0 | `a631a9b70f10e67f…` |
| bookstore | MEDIUM | 3.00 MB | 349,486 | 23 | 0 | `6e52bd97b04d19eb…` |
| bookstore | LOW | 1.47 MB | 134,066 | 23 | 124 | `b8088cfd9033aabf…` |
| stairs | HIGH | 0.06 MB | 9,236 | 4 | 0 | `75c36d19e10bbd58…` |
| stairs | MEDIUM | 0.05 MB | 7,652 | 4 | 0 | `49b06bf17ec74f0c…` |
| stairs | LOW | 0.00 MB | 132 | 2 | 448 | `61804520f6a56300…` |
| facade | HIGH | 0.05 MB | 8,080 | 2 | 0 | `2704baa7d6913295…` |
| facade | MEDIUM | 0.02 MB | 2,784 | 2 | 0 | `2df601a91b80f688…` |
| facade | LOW | 0.01 MB | 1,520 | 2 | 0 | `25289d20e5c78649…` |
| shelf | HIGH | 1.30 MB | 80,662 | 14 | 0 | `055d487166cbde0d…` |
| shelf | MEDIUM | 0.90 MB | 21,334 | 14 | 0 | `6b0e8c07d6771fd0…` |
| shelf | LOW | 0.81 MB | 8,150 | 14 | 0 | `e744d00335597ac1…` |

### Family-level asset assessment

**Bookstore — 23 material meshes, 1,226,158 High triangles.** The GLB contains the bookshop dressing/detail layer, but its material inventory has no concrete/plaster shell material. It is now paired with the layout-backed floor, walls, glazing and ceiling.

**Staircase — 4 material meshes, 9,236 High triangles.** It contains the stair detail layer only. The complete 208-part Stair V3 source includes 3 landing/floor boxes, 8 concrete walls, 1 ceiling, 28 stair elements, 76 railing elements and other detailing. The visible runtime shell now restores the walls, floors and ceiling without replacing the approved stair treads/rails.

**HQ — 32 material meshes, 627,418 High triangles.** This package contains the concrete shell plus interior detailing. It is not overlaid with another structural shell. Low tier excludes 1,073 micro-objects; Medium and High receipts report zero omitted objects.

**Facade — 2 material meshes, 8,080 High triangles.** Exterior facade detail/trim layer. It remains paired with the existing entry/window opening geometry.

**Secret Shelf — 14 material meshes, 80,662 High triangles.** Movable shelf visual; the existing kinematic Rapier body, interaction state machine and +2.15m travel remain authoritative.

All LOD files use Draco compression (level 6, position 16-bit). Low remains available for performance comparison, but the owner preview override selects High for all environment assets—including the moving shelf—without forcing High DPR/shadow settings.

## 2. Bookstore V3 — 50 dressing groups reconciled

The original Bookstore design manifest incorrectly still marked all 50 dressing groups `NOT_STARTED`. Cross-checking every BD-001…BD-050 ID against the actual M4 native authoring receipt found:

| Authoring state | Count |
|---|---:|
| MODELED_REVIEW_CANDIDATE | 49 |
| MATERIAL_REVIEW_CANDIDATE | 1 |
| **Total matched** | **50** |

The Bookstore manifest is now reconciled to those authoring receipts, and all 50 groups have `PASS_FOR_OWNER_REVIEW`. The one material-review candidate remains identified as such. The status does not claim final Form approval or live runtime traversal.

## 3. HQ V2 — 188 microdetail groups reconciled

All 188 HQ-D-001…HQ-D-188 IDs were matched one-to-one with native Blender authoring receipt records and the 16-zone coverage matrix:

| Native authoring status | Count | Meaning |
|---|---:|---|
| MODELED_REVIEW_CANDIDATE | 177 | Native Blender objects exist |
| ASSEMBLY_AND_MATERIAL_REVIEW_CANDIDATE | 4 | Authored assembly/material review state retained |
| IMMUTABLE_SOURCE_PRESENT | 1 | Original source art is present and protected |
| RESERVED_CONSTRAINT | 5 | Intentional non-mesh/reserved requirement |
| RUNTIME_CAMERA_REVIEW_PENDING | 1 | Preview review recorded; camera acceptance remains separate |
| **Total** | **188** | **All matched to source** |

All 188 groups now have `PASS_FOR_OWNER_REVIEW`. Five reserved constraints remain marked as non-mesh by design; the runtime-camera constraint remains identifiable. The stale design-stage `mesh:false` values were reconciled to actual authoring object presence.

HQ-02 and HQ-16 intentionally have zero free-standing microdetail groups; they are circulation/arrival buffers, not missing asset zones.

## 4. PBR and image assets

The authoring source contains **24 original PBR maps** (base colour, normal, roughness sets) plus one fictional-book atlas. These are local project-generated maps; `material_tiles.py` documents deterministic original generation (seed 23424), not downloaded third-party image textures.

| File | Size | Git blob |
|---|---:|---|
| concrete-base.png | 121.5 KB | `d7494195b8…` |
| concrete-normal.png | 294.0 KB | `c816610f6e…` |
| concrete-rough.png | 93.8 KB | `75585c902e…` |
| concrete-v2-base.png | 301.3 KB | `95bb577997…` |
| concrete-v2-normal.png | 1487.2 KB | `c3b23fc28c…` |
| concrete-v2-rough.png | 272.4 KB | `15a0065447…` |
| fabric-base.png | 7.1 KB | `72b5332d9a…` |
| fabric-normal.png | 2.2 KB | `bd2f2ab491…` |
| fabric-rough.png | 1.1 KB | `27154adc26…` |
| fictional-book-atlas.png | 314.5 KB | `d5db42727e…` |
| oak-base.png | 131.1 KB | `7d636c39ef…` |
| oak-normal.png | 305.1 KB | `37689443e8…` |
| oak-rough.png | 94.1 KB | `7ec563b5b4…` |
| oak-v2-base.png | 91.8 KB | `8c26613451…` |
| oak-v2-normal.png | 177.1 KB | `b299a05fee…` |
| oak-v2-rough.png | 58.5 KB | `8a01f0a079…` |
| parquet-base.png | 131.3 KB | `46405411cb…` |
| parquet-normal.png | 311.8 KB | `d550ff1f95…` |
| parquet-rough.png | 94.2 KB | `4d02792491…` |
| plaster-base.png | 127.0 KB | `bc31f46ee8…` |
| plaster-normal.png | 293.5 KB | `84dbd9f043…` |
| plaster-rough.png | 93.4 KB | `32f6a05d3f…` |
| plaster-v2-base.png | 285.8 KB | `52f4620e8e…` |
| plaster-v2-normal.png | 1479.1 KB | `4e4ec7a00d…` |
| plaster-v2-rough.png | 268.7 KB | `d8019fe0c5…` |

The visible structural shell currently consumes the concrete-v2, plaster-v2, parquet and oak-v2 PBR sets.

**Immutable logo:** `public/assets/brand/deddrop/deddrop-logo-original.jpeg` — SHA-256 `b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f`. Its original pixels and rendering path are unchanged.

## 5. Native Blender candidate and visual evidence

- Editable refined source: `production/generated/m4-production/deddrop-M4-high-fidelity-review-refined-20261117.blend`.
- Native SHA-256: `4158c2d5c5a76b7bd0b25fb30a96ddfe84da8590cfd67687b61b121b79d14b14`.
- Recorded Blender version: 4.5.14 LTS.
- Owner review gallery includes storefront, Bookstore corners/ceiling/cashier/reading, stair lower/upper landing, HQ arrival, rack and command close-ups, and HQ-01…HQ-16 zone renders.
- There are 43 PNG render files under the review render tree, including the 36 primary base views and additional exterior/refinement evidence.

The static visual QA records the HQ arrival, logo, command and reading views as readable; it also notes repeated rack treatment and a dark upper stair landing for artistic review. Static renders are not equivalent to in-game traversal.

## 6. Review status and remaining certification boundary

**Passed for owner preview**
- 15/15 GLB assets: manifest paths, byte sizes and SHA-256 receipts reconciled.
- 50/50 Bookstore dressing groups: native authoring receipt reconciled.
- 188/188 HQ microdetail groups: native authoring receipt and 16-zone matrix reconciled.
- Visible Bookstore/Street/Stair shell restored from accepted layout geometry.
- HQ shell not duplicated; Rapier collision source remains separate.
- Original logo integrity preserved.

**Not claimed as completed**
- Individual artistic sign-off for every close-up object.
- Final M4 Form Gate certification.
- Live player traversal of the refined Blender candidate in WebGL/Rapier on mobile and desktop.
- Runtime performance certification on the owner’s target device.
- Production release or merge to `main`.

The preview review override is a reversible owner-inspection status. It does not convert unexecuted tests or formal approvals into historical PASS results.

## 7. Source-of-truth files

- Runtime GLB inventory: `public/assets/deddrop/runtime/manifest.json`
- Native GLB export receipts: `production/generated/m4-production/review/glb-receipt.json`
- Bookstore dressing manifest: `production/rooms/bookshop/design/bookstore-v3-dressing-manifest.json`
- HQ microdetail manifest: `production/rooms/deddrop-hq/design/hq-v2-microdetail-manifest.json`
- Owner coverage matrix: `production/generated/m4-production/review/owner-review-20261117/coverage-matrix.json`
- Formal Form evidence matrix: `production/generated/m4-production/review/owner-review-20261117/form-gate-evidence-matrix.json`

**This report records the current feature-branch audit and preview implementation. It is not a production certificate.**


## Latest Vercel build verification

The structural shell implementation was built in Vercel Preview deployment `dpl_36W4m1CJ7oXRwM5pWzDkPCCLcCZR` (READY), commit `50e213930b4212444f7a7f4430d69306e73c384a`. TypeScript and Vite succeeded; Vite transformed 605 modules and bundled 12 shell PBR maps. All 15 runtime GLB size/hash checks and the original-logo hash passed. The physics chunk remains 2,236.62 kB minified / 842.32 kB gzip. GitHub Actions run `50833662365` ended at `startup_failure` before job creation, so it has no test result. The authenticated live WebGL scene remains unverified because the available browser session is redirected to Vercel SSO.


## Complete repository asset inventory

The companion machine-readable file `asset-audit.json` now includes every discovered 3D model, native Blender scene, authored texture, M4 review render, and source/evidence/plan/mask image in the current feature-branch tree. File sizes and Git blob IDs are included for non-GLB files; runtime and review-source GLBs additionally include verified SHA-256, bytes, tier and triangle counts.

| Asset category | Count | Notes |
|---|---:|---|
| GLB files in repository | 31 | 15 runtime LOD files + 15 M4 review-source tiers + 1 M2 connected-blockout review GLB |
| Runtime GLB tiers | 15 | 5 asset families × Low/Medium/High |
| Native Blender scenes | 6 | M2 connected blockout, 3 M4 checkpoints/review variants, recovery checkpoint |
| PBR maps + fictional book atlas | 25 | 24 PBR maps + 1 original fictional-book atlas |
| M4 review renders | 43 | Storefront, Bookstore, Stair, 16 HQ zone details, HQ hero, racks, command, ceiling and refinements |
| Evidence / plans / masks / source reference images | 66 | Mobile/runtime captures, room anchor references, opening masks, floor/ceiling plans, sections and immutable brand image |

### Native Blender files

| Role | Repository path | Size |
|---|---|---:|
| Connected M2 source | `production/generated/m2-pair/deddrop-M2-V3-CONNECTED-BLOCKOUT.blend` | 2.31 MB |
| Historical checkpoint | `production/generated/m4-production/checkpoints/4894bca-original.blend` | 12.37 MB |
| Command checkpoint | `production/generated/m4-production/checkpoints/ab97b2c-command.blend` | 12.04 MB |
| Active refined M4 review candidate | `production/generated/m4-production/deddrop-M4-high-fidelity-review-refined-20261117.blend` | 10.88 MB |
| Earlier M4 review candidate | `production/generated/m4-production/deddrop-M4-high-fidelity-review.blend` | 12.51 MB |
| Recovery checkpoint | `production/generated/m4-production/recovery/a12af55-native.blend` | 10.86 MB |

### Authored texture and atlas files

`asset-audit.json` lists all 25 files, their exact repository paths, byte sizes and Git blob IDs. They include concrete, concrete-v2, oak, oak-v2, parquet, plaster, plaster-v2, fabric maps and `fictional-book-atlas.png`. The runtime shell consumes the concrete-v2, plaster-v2, parquet and oak-v2 PBR sets.

### Review images and supporting references

The audit JSON enumerates every one of the 43 M4 PNG review renders and all 66 evidence, room-reference, opening-mask, floorplan/ceiling-plan/section and original-brand images. This avoids collapsing multiple camera views or source masks into an untraceable count.

**Inventory scope:** this is the complete visual/model asset inventory discovered in the current Git feature-branch tree for DedDrop production/evidence, M2/M4 generation, runtime and review. It does not imply every historical checkpoint is a production asset or that every reference image is mounted in the game runtime.
