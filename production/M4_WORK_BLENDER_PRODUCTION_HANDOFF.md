# DedDrop M4 — Blender / ChatGPT Work production handoff (20 Oct 2026)

**Owner decision:** The latest M2 connected blockout has been walked through on mobile and accepted as visually/navigationally safe by the Product Owner. Authorization: advance to **M4 asset production using actual Blender**. This does NOT automatically pass Form or final Runtime gates, certify physics/performance metrics, or approve unlicensed/paid services.

**Repository:** https://github.com/Da-Rookie/Art-Creative
**Current transition override — 31 Dec 2026:** repository recovery and cleanup are performed on temporary branch `codex`. For the current assistant's work, start with `git fetch origin && git switch codex && git pull --ff-only`; do not switch to `feat/engine-foundation`. After the owner-reviewed PR is integrated, the next agent must start from `main`. The historical commands and branch labels later in this document are retained as historical context, not current checkout instructions. No merge to `main` or deployment is implied by this document.

## HARD START — Source authority gate prevents old Blender layout regressions

Read `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json` before doing any M4 Blender work. The machine-readable file is the CURRENT mapping of active Bookstore V3, 208-part Stair V3, HQ V2 and their original owner-accepted fixes. Run `node scripts/verify-m4-source-authority.mjs` before any native import/render and stop on mismatches. It is a **static-source audit**, not an M4 Form Gate PASS.

The native driver `scripts/blender/m2_two_rooms_blockout.py` regenerates geometry from live runtime source exported by `scripts/export-connected-blockout.mts`. It may reuse `build_blender` from `scripts/blender/m4_blender_review.py` **as a helper function**; that does NOT authorize running the legacy standalone CLI, which is forbidden and still points to old room-layout packets. The old direct native invocation remains disabled.

Do not model from old `production/rooms/{bookshop,passage,deddrop-hq}/room-layout.json`, even when a historical floorplan seems aesthetically preferable. Build high-fidelity HQ and bookstore models on ACTUAL V3 geometry, and preserve all accepted player collision volumes and portals. Source green lights do not certify topology, mobile render, FPS, or owner Form/Runtime approval.

## Critical first reads

1. AGENTS.md and docs/DECISION_REGISTER.md, particularly decisions DEC-020 through DEC-024 (current owner acceptance supersedes historic pending labels).
2. production/M2_DUAL_ROOM_BLOCKOUT_REVIEW.md and production/evidence/stair-roof-and-facade-corners-static-audit.json.
3. Active runtime source: src/world/layout.ts, src/world/World.tsx, src/world/SecretShelf.tsx, src/game/mechanism.ts, src/game/runtime.ts.
4. Canonical spatial models: production/rooms/bookshop/design/bookstore-v3-layout-proposal.json; production/rooms/passage/design/stair-v3-connected-blockout.json; production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json.
5. Art and details: production/rooms/bookshop/design/BOOKSTORE_V3_INTERIOR_DRESSING_BIBLE_V1.md (50 dressing families); production/rooms/deddrop-hq/design/HQ_V2_ZONE_INTERIOR_PRODUCTION_SPEC_V1.md (16 zones, 188 microdetail groups); associated machine-readable microdetail/dressing manifests; docs/ART_DIRECTION.md; docs/ASSET_GUIDE.md; docs/CHARACTER_SPEC.md; docs/PERFORMANCE_BUDGET.md.

**Historical trap:** production/M4_HEADLESS_RUNBOOK.md and the direct scripts/blender/m4_blender_review.py command describe an OLD M2 stair/room snapshot and must not be the source for new scenes. The old direct native invocation is disabled. Use the live V3 pipeline described below, not old production/rooms/*/room-layout.json snapshots.

## Approved connected geometry — immutable without fresh owner signoff

- Single permanent React+Vite+TS / Three.js R3F / Rapier world. Physically reverse-navigable European street -> Bookstore V3 -> rear secret bookcase -> Stair V3 -> HQ V2 directly underneath -> return. No fake teleport.
- Bookstore V3 is 12x18m, 20 approved furniture anchors, 50 dressing intentions. Player entering facing +Z sees reading corner and cashier on LEFT (+X) and concealed rear bookcase on RIGHT (X=-4.55). Six book genre bays, three islands, display table, cashier, stock and rare books archive. Its repaired green facade corners and opaque wooden ARCH-01 blockout stay intact.
- Secret door opening OP-SEC-01 at X=-4.55/Z=18; 1.6m wide, 2.35m high. Book/shelf interaction and moving collider share one authoritative state. Shelf moves +2.15m X and stays open in V1.
- Stair V3: 30 risers total, two 15-riser U-return flights, 1.8m paths, 208 blockout elements; upper and center walls are FULL concrete to the roof underside (Y=3.2); Patch A lower fall protection stays in place; Patch B rear wall and doorway seam repairs must not regress.
- HQ V2 22x19m, under shop, floor Y=-5.2, clear height 4.4m, 16 zones, 29 furniture anchors, 188 microdetail targets; lower entry OP-HQ-01 X=-2.45/Z=18, rear crossover to central spine. Six servers/glazed enclosure are player RIGHT on arrival facing -Z. Server glass and 1.30m entrance are design-approved; real hinge/physical doorway evaluation remains Form work.
- Original logo image (including original background) must remain BYTE IDENTICAL: public/assets/brand/deddrop/deddrop-logo-original.jpeg, SHA-256 b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f. Build surrounding mural/backdrop color analogous to original logo; never crop/recolor/recreate it. Do not reveal DedDrop identity in public bookstore.
- Preserve avatar third-person gameplay, mobile controls, orbit/zoom camera, asset/runtime quality modes and all M2 reviewed clearances.

## Do real 3D work, not a new PRD

**Visual target:** expressive, beautifully realistic, deeply lived-in physical spaces at close distances. HQ must have CONSIDERABLY more modeled microdetail than bookstore. Visible actual mechanical construction, supports, seams, switches, fasteners, power cables/routing, rack ventilation, keyboards/consoles, maintenance marks, modular furniture construction, props logically resting or mounted on surfaces, believable wear, correct PBR response and area-specific practical lighting. Browser-targeted WebGL optimization through reusable geometry, instances, atlases, sensible texture budgets and LOD. Original/rights-cleared fictional visual content only.

**Production tool guidance:** use available installed skill @Build 3D Game Rooms (gameplay-room adapter and Function->Form->Runtime), @Contour3D Professional 3D (editable Blender topology/assemblies/materials), @Game Asset Production (game-ready GLB/PBR). Use @Game Visual Debugging for real screenshots, and @Game Performance Optimization only for measured workloads. No Meshy/Tripo/Leonardo paid job, marketplace purchase, upload to third party, credit spend, or credential collection without separate explicit owner approval and spend/rights review. Prefer local Blender-generated meshes.

**Sequence:**
M4.0: Verify Blender 4.5.x executable in Work, checkout latest branch, validate brand/source, run tests and create FIRST REAL native .blend from connected V3 runtime geometry. Render and inspect it. Record actual Blender version and artifacts.
M4.1: Turn greyboxes into editable true structural architectural meshes: thick outer shell, five EXACT Boolean cuts, rear portal, stair details and safe sidewalls, shopfront trim, ceiling, HQ glazed partition, 1.30m server doorway. Preserve Rapier-authoritative physical route.
M4.2: PRIORITIZE the 16-zone / 188-group HQ in logical batches. Hero command core, identity-wall original logo + complementary mural, realistic 6 server racks, power/UPS/cooling/cable structure, technical workstations, repair station, storage, lounge/pantry and maintenance marks. Each group needs a functional reason, physical attachment/support and credible scale; high fidelity near camera; optimize distant repeats.
M4.3: Finish Bookstore V3 with 50 approved dressing groups; believable inventory taxonomy, varied books, reading area, cashier, archive, store windows, patina and functional movable shelf. No unlicensed real-world publisher logos.
M4.4: Finish Stair V3 trims/rail/brackets/lighting, without weakening 30-riser route, ceiling closure or anti-fall barriers.
M4.5: Advance original masked Operative rig/animations only after distinct owner visual reference approval.
M4.6: Provide Blender sources, GLBs, textures/PBR/UV, review renders (corners, ceiling, each HQ zone hero detail, lower stairs + storefront), real topology checks, licenses/provenance, coordinate parity, and per-asset budgets. Ask owner to review Form Gate before replacing runtime mesh sources. Runtime Gate is separate, requires actual WebGL/mobile/device interaction/performance tests.

## Work-first execution commands

git fetch origin
git switch feat/engine-foundation
git pull --ff-only
git status --short
node scripts/verify-m4-source-authority.mjs
blender --version
node --version
npm ci
npm run typecheck
npm run lint
npm test
npm run build
node --import tsx scripts/export-connected-blockout.mts
python -m unittest discover -s tests/python -v
python scripts/blender/m2_two_rooms_blockout.py --repo-root . --preflight-only
blender -b -t 4 --python-exit-code 1 --python scripts/blender/m2_two_rooms_blockout.py -- --repo-root . --export-glb --render

If Blender is not on PATH, discover the actual binary in Work; user previously reported Blender 4.5.9 headless in that environment. Do not blindly claim version or availability. If a check fails, inspect/fix current scripts without reverting to historic M2. **No .blend, GLB or render has been verified generated in this chat.**

Expected first native output after successful Work execution: production/generated/m2-pair/deddrop-M2-V3-CONNECTED-BLOCKOUT.blend, review GLB, renders and receipt. This GLB is a REVIEW scene, not a ready-made runtime replacement; do not overlay it over all browser colliders. Author assets in independent semantic layers / groups with Blender editable files and keep original gameplay route.

## Git, size, rights and gates

- Continue on feat/engine-foundation. Commit small reviewable changes with source/QA/provenance. Do not touch main, deploy or inspect Vercel without owner request. Avoid giant binary git pushes; check GitHub size/LFS constraints, make safe managed artifacts and declare exact file hashes/locations.
- Never fabricate testing, rendered outputs, measured FPS or provider/validator success. Report executed commands and real status separately.
- Owner M2 mobile walkthrough is accepted; independent reproduced runtime automation and Form/Runtime approval for M4 final assets remain pending.
- At each asset batch provide actual review renders and a concise approval decision; do not wait to restart planning. Stop at rights/spend, unapproved structural change or Form/Runtime gating conflicts, while continuing safe reversible modeling elsewhere.

**First agent action:** inspect repo and current connected V3 generator, confirm Work's Blender executable, produce real editable base scene and camera evidence, then begin HQ's command/identity and server room high-fidelity modeling. Do not re-brainstorm the PRD.
