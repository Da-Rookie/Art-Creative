# DedDrop M2 — Connected V3 blockout review and runbook

**Last revised:** 2026-10-20  
**Current branch:** `feat/engine-foundation` (no merge or Vercel action)  
**Stage:** **V3 CODE AUTHORED + STATIC PLAN AUDITED**. Browser execution, real Rapier passage QA, native Blender .blend/.glb generation and owner approval **PENDING**.

## Latest Product Owner intent

- `DEC-020`: HQ V2 16 zones / 29 fixture anchors / 188 microdetail groups including 1.30m glass-door server room.
- `DEC-021`: Bookstore V3 20 anchored fixtures / 50 detailing groups and entrance-visible reading area.
- `DEC-022`: OLD HQ layout **retired**, no alternative legacy HQ scene.
- `DEC-023`: replace old staircase and align RIGHT-side Bookstore secret opening to new physical Stair V3 and HQ V2. **Do not simply mirror the entire HQ**. Updated geometry is a proposed BLOCKOUT revision; it still needs physical browser testing and owner blockout acceptance.

**Viewing convention, from the actual character:**
- Enter Bookstore from street at Z≈0 **facing +Z**: world +X looks screen-LEFT. Cashier +X≈4.35, open reading corner +X≈4.72, concealed exit world X=-4.55 looks screen-RIGHT.
- Descend real U stair through new top opening X=-4.55, two 15-riser flights, to new bottom HQ opening **X=-2.45**, enter HQ **facing -Z**. Rear crossover leads to existing central protected 3.10m spine. Server room remains world +X≈8.85, i.e. screen-RIGHT facing -Z. HQ V2 workstation, server and lounge anchors remain unchanged.
- Shelf moves world +X **2.15m** to uncover opening, stays open, and its **kinematic collider** must match rendered shelf and verified open state. Old direction world -X is retired.

## Changes in active 3D implementation

1. `production/rooms/passage/design/stair-v3-connected-blockout.json` **200 blockout objects**, collision-tagged. Includes all three floor landings, 28 intermediate treads (2×14 between two sets of 15 risers), enclosed side walls, turning divider, top guard, structural shaft ceiling and noncollision riser/nosing trim, actual supported rail posts, discreet luminaire housings and wayfinding marks. This is a **walkable 30-riser U-return**, NOT a final detailed modeled staircase.
2. `src/world/layout.ts` imports the exact new staircase geometry JSON and the reoriented approved Bookstore fixture JSON. **No historical `stair.upper.*`, `shaft.*` or `hq.desk.*` placeholder geometry is emitted**. The 5 main room openings and walls use current centers. Both visual meshes and Rapier CuboidColliders are driven by the same `worldBoxes`.
3. `src/game/mechanism.ts` detects the new +X swept clearance; `src/game/runtime.ts` takes initial shelf positions from the relocated canonical layout. `src/world/World.tsx` aligns stair wall lights to the new shaft.
4. `production/rooms/bookshop/design/bookstore-v3-layout-proposal.json`: 20 bookshop anchors mirror their X coordinate without changing category or 50 dressing families. Reading corner now on player-left and secret entry on player-right.
5. `production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json`: HQ's 29 furniture anchors stay where they were; the rear opening and first/reverse arrival bands move to X=-2.45. Added a clear rear **arrival-crossover** to the existing central spine. Server room glass, access and original full logo unchanged.
6. **Critical Blender consistency change:** `scripts/export-connected-blockout.mts` exports actual current `src/world/layout.ts` objects and opening centers to `production/generated/m2-pair/connected-world-source-v3.json`. `scripts/blender/m2_two_rooms_blockout.py` reads that same live exported source, performs fresh checks and uses an EXACT Boolean Blender builder. The old standalone M4 composer refuses direct native execution; historical M2 `room-layout.json` packets are not active V3 authoring authority.
7. Regression checks updated in `tests/approved-m2-paired-blockout.test.ts`, `tests/mechanism.test.ts`, `tests/physics.test.ts` and `tests/python/test_m2_two_rooms_blockout.py`.

## Run browser 3D blockout without Blender (local machine, not necessarily Work)

Prerequisite: authenticated clone of the private repository, Node >=22.12 and npm.

```bash
git fetch origin
git switch feat/engine-foundation
git pull --ff-only
npm ci
npm run typecheck
npm run lint
npm test
npm run build
npm run dev -- --host 0.0.0.0
```

Open `http://localhost:5173` on desktop; on a phone on the same LAN, use `http://<YOUR-COMPUTER-LAN-IP>:5173`. Do not infer passing gameplay from a successful build alone.

**Mandatory actual gameplay inspection:** enter shop (cashier+reading on LEFT), see secret shelf on RIGHT, interact once, visually check opening/collider slide, physically descend **both V3 flights**, turn at far landing, cross **lower HQ door X=-2.45**, reach original logo and visit server room on RIGHT, reverse all the way to the street. Repeat on mobile and with free orbit/zoom camera. Measure softlocks, clipping, FPS and touch issues; preserve evidence. A failed test blocks blockout approval.

## Native Blender 4.5 LTS (only on a machine where Blender executable really exists)

Running the source exporter is required before Blender, but the Python driver also regenerates it.

```bash
npm ci
node --import tsx scripts/export-connected-blockout.mts
python -m unittest discover -s tests/python -v
python scripts/blender/m2_two_rooms_blockout.py --repo-root . --preflight-only
blender --version
blender -b -t 4 --python-exit-code 1 \
  --python scripts/blender/m2_two_rooms_blockout.py -- \
  --repo-root . --export-glb --render
```

If successful the **expected** files (not already generated by this chat) are:

```text
production/generated/m2-pair/
  connected-world-source-v3.json
  m2-two-rooms-blockout-receipt.json
  deddrop-M2-V3-CONNECTED-BLOCKOUT.blend
  deddrop-M2-V3-CONNECTED-BLOCKOUT-REVIEW.glb
  renders/
    V3-bookstore-enter-see-left-cashier.png
    V3-bookstore-right-secret-passage.png
    V3-stair-upper-landing.png
    V3-stair-turn-landing.png
    V3-HQ-arrival-servers-on-right.png
    V3-HQ-arrival-to-main-spine.png
```

Do not add this review GLB on top of the existing browser boxes without deduplication; it includes geometry that the runtime already renders. Do not treat Blender static screenshots as proof of avatar circulation.

## Acceptance and immutable rules

- **Must still prove:** source TS build/lint/tests, first-person-perspective-in-third-person camera, exact visible left/right in both areas, swept collider shelf opens toward +X, portal threshold and 30 riser footfalls/headroom, U turn, HQ arrival crossover, server-door/rack servicing, forward/reverse route, mobile controls and camera occlusion.
- The **original DedDrop logo JPEG must remain byte-identical**, aspect unmodified. HQ P0 mural stays separate around image.
- Do not accidentally use **legacy old HQ** or M2 `room-layout.json` snapshots to generate production scenes. The old original M2 Function evidence remains a **historical record**, not a passed V3 Stair QA.
- **No Blender or browser actual execution was performed from this conversation so far.** 3D preview is source-ready, but no verified playable URL or native .blend/.glb exists from this task. Form/Runtime and Product Owner blockout approval remain PENDING.
- No final detailed mesh/PBR production, bought/licensed assets, Vercel deployment or merge to `main` until user explicitly approves next step.
