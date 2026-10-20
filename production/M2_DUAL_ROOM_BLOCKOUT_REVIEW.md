# DedDrop M2 — Connected V3 blockout review and runbook

**Last revised:** 2026-10-20  
**Current branch:** `feat/engine-foundation` (no merge or Vercel action)  
**Stage (latest DEC-024):** Latest connected **M2 MOBILE BROWSER WALKTHROUGH ACCEPTED BY OWNER** after the stair, doorway, archive and facade fixes. This is owner visual/navigation acceptance, NOT independent CI/FPS/Blender evidence and NOT automatic Form/Runtime Gate. M4 Blender authoring may start via `production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md`; code-level Rapier CI and native Blender file generation still need execution in Work.

## Stair roof and facade corner source hotfix — owner mobile retest pending (2026-10-20)

**Owner screenshots:** At the service stair, the central U-return partition stopped below the dark overhead roof; on European street, both left and right corners of the Heritage Green bookstore facade show noisy/stippled edges. Store entrance and both side ends must remain visually clean, WITHOUT changing five apertures or gameplay.

**Stair architecture (canonical stair V3 JSON):**
- `stair.v3.shaft.divider` now spans **Y=-5.20 to +3.20 m** rather than stopping at +1.40m.
- `stair.v3.top.landing.guard` is upgraded from a 1.10m railing to a concrete **full-height partition Y=0..3.20 m**, Z=18.19..19.80; it joins the lower U-return divider at Z=19.80 and the roof underside at Y=3.20. This is a visible, collidable physical wall, not a hidden safety barrier.
- The previous **Patch A lower-HQ full-height infill** stays in place; Patch B's 4cm stair-wall setback from the rear bookstore remains; 30 risers, reversible HQ journey and the 1.60m secret opening remain unchanged.
- Stair block count **remains 208** (replaced dimensions/material on existing objects, not layering duplicate wall boxes).

**Storefront corner overlap fix (canonical `src/world/layout.ts`):**
- Structural `shop.front` and `shop.rear` previously spanned **X[-6.3,+6.3]** while the side walls already occupied **X[-6.3,-6]** and **X[+6,+6.3]**. This duplicated `0.30m` of solids in each corner, with exactly coincident forward faces. On mobile this is a credible cause of the observed two-sided z-fighting/shimmer.
- Structural front/rear boxes now terminate **X[-6,+6]**, adjoining sidewall inside faces exactly instead of overlapping. Sidewall colliders do not change.
- Two **noncolliding** thin Heritage-Green corner endcaps (at X=±6.15; Z=-0.173; thickness .035m) dress the exposed sidewall front faces. Their back face is **5.5mm in front** of structural sidewalls, so they are not coplanar. The browser renderer also disables shadow casting/receiving on these tiny trims to avoid new shadow-map acne.
- The original three public front openings, internal rear secret opening, glass panes, fixtures and original DedDrop logo are unchanged.

**Added review evidence:** `tests/stair-roof-and-storefront-corners.test.ts` asserts full-height roof/junction continuity and zero box-volume overlaps between front/rear and side-wall solids, while checking endcap offset and 5 unchanged apertures. Blender source preflight repeats the structural checks. `production/evidence/stair-roof-and-facade-corners-static-audit.json` records static bounds. This is **source validation only**; npm, browser, Rapier and Blender checks have not been executed in this chat.

**Owner mobile retest:** On the upper stair landing, tilt/rotate camera toward the U-turn: no visible partial-height central wall or gap under the roof; route can still descend AND reverse to bookstore/HQ, and lower Patch A remains safe. Outside the bookstore, approach both outer fascia corners from near/oblique views: no flickering/stippled thin vertical strip on either edge; shop front windows/door remain usable. Please send a close-up if only one facade end is still noisy; its cause may instead be neighboring facade shadowing.

## Archive opaque blockout follow-up — owner mobile verification needed (2026-10-20)

**Owner confirms Patch B (secret opening graphics) now safe**, but still sees the old **milky/translucent full-volume cuboid** near the rear archive fixture. Earlier `ARCH-01` wooden cabinet implementation contained an invalid TSX JSX conditional closing token (`)\n{b.collision` instead of `)}\n{b.collision`), which could prevent a fresh browser build from using the new authored mesh. The correction has now been pushed; the live browser state cannot be inferred from a repository commit alone.

**Blockout behavior corrected:** In `src/world/layout.ts`, `bookstore.v3.ARCH-01` (3.30×2.78×0.60m, center X=2/Z=17.5) now uses the **opaque `wood` material token**, never a whole-volume `glass` proxy. In `src/world/World.tsx`, the ARCH-01 conditional correctly renders `ArchiveCabinetBlockout`, with wooden carcass, open shelves and books and **NO alpha-blended glass sheet** at the M2 level. The approved visual intention of glazed rare bookshelves remains for later properly authored M4 glass geometry. **Collision envelope and all furniture placements are unchanged.**

**Mandatory QA:** Run `npm run typecheck && npm run build && npm test` (not run in this chat). Test actual browser reload after a successful updated build; the rear archive must now show visible wooden shelves/spines rather than a single translucent beige solid. If the entire block is still translucent, first verify the browser is actually loading the updated source; do not repeatedly move the approved physical fixture or alter camera physics. No deployment or Vercel inspection authorized/performed here.

## PATCH B follow-up — residual vertical interference + milky archive proxy (2026-10-20)

**Owner's second visual report:** The first Patch B reduces the upper beam intrusion but two stippled vertical faces persist at the secret bookcase doorway. Separately, the large pale/translucent rectangular block to the side is **not a new room or a broken secret-wall portal**: it is approved `bookstore.v3.ARCH-01` (rare-book archival cabinet) being rendered with the generic `surface: "glass"` whole-volume proxy. Its original 3.3m × 2.78m × 0.6m envelope is in the approved fixture plan. This is an unfinished *visual placeholder*, not approved cabinet art.

**Follow-up changes:**
1. Three **upper** structural passage objects (`stair.v3.shaft.ceiling`, `stair.v3.shaft.side.upper.left`, `stair.v3.shaft.side.upper.right`) now start at **Z=18.19** instead of Z=18.15. Bookstore rear wall has back face at Z=18.15: they are deliberately **0.04m separated**, not coplanar. Their far end Z=25.81 remains unchanged. Lower protective shaft walls and Patch A anti-fall wall remain untouched. This targets plausible z-fighting/shadow-striping but is NOT yet a verified mobile-render fix.
2. In `src/world/World.tsx`, the approved `ARCH-01` category is rendered as a readable **framed rare-book cabinet**, with wooden frame/back/shelves, colored low-poly book spines, center brass mullion and **two thin 11% alpha glass door panes** instead of an empty whole-volume transparent glass block. The independent `CuboidCollider` under the original fixture's unchanged worldBox stays active; no furniture reposition, collision removal, book art license or Form approval. This browser visual dressing is not automatically a production-grade Blender-authored final cabinet.
3. `tests/approved-m2-paired-blockout.test.ts` and the Blender preflight now require **at least 0.039m** separation at both roof and upper sidewall front faces; prior tests that asserted exact Z=18.15 were updated. The archive enclosure and all 20 approved Bookstore anchors remain unchanged.

**Retest on current branch/build:** Start from same camera angle as user image 1 after the secret shelf is open. Inspect both exposed doorway jambs for shimmer, dark vertical noise and floating crossbars; also orbit/zoom. Walk from Bookstore into passage, ascend and descend, and confirm Patch A remains sealed. Then face `ARCH-01` at rear of the bookstore (user image 2): it should now look like a wooden **cabinet with shelves and books** rather than a blank translucent cuboid. If the stripe persists, gather a fresh close-up with a slightly rotated camera: the next focus would be shadow bias/material/wall mesh interpenetration, not further arbitrary moving of the HQ door.

**Execution honesty:** no local `npm ci`, browser render, GitHub Actions completion, Rapier full E2E or Blender headless session occurred in this chat. Source patch and static audits are not a Runtime Gate PASS. `feat/engine-foundation` only; no Vercel deployment, merge, logo edit or full-detail production.

## PATCH B — Secret bookstore doorway clipping cleanup (2026-10-20)

**Owner acceptance of Patch A:** The mobile browser shows the previously unprotected lower stair exit is now enclosed; Patch A is not subject to redesign. **New issue:** owner's screenshot 2 shows a broad horizontal flickering/overlapping concrete shelf/beam above the opened bookshelf doorway and shimmer near a vertical corner.

**Geometry diagnosis, based on measured AABBs rather than assumptions:** `stair.v3.shaft.ceiling` previously occupied **Z[17.85,25.81], Y[3.2,3.4]**. The Bookstore rear wall, including the actual opening, occupies **Z[17.85,18.15]**. Thus the shaft roof stuck **30cm into the wall itself**, with coincident front faces. Both side shaft walls also extended **to Z=17.85 across the upper bookstore level**, sharing an overlap with the rear wall. This is the plausible cause of the owner's visual glitch; browser proof still required.

**Actual Patch B source modifications** in `production/rooms/passage/design/stair-v3-connected-blockout.json`, version 3.2 (now **208 blocks / 40 collidable structural boxes**):
- Move the front of the concrete stair shaft roof **Z=17.85 → Z=18.15**. The far end stays at Z=25.81; the stair turning landing retains its overhead enclosure.
- Split each stair side shaft wall at Bookstore floor height **Y=0**. The **upper** new sidewall segments (Y=0..3.2) begin at **Z=18.15**, not within the rear wall. The **lower** portions (Y=-5.4..0) keep the original protected span **Z=17.85..25.81**; Patch A wall, HQ lower landing corridor and exit stay intact.
- Add three thin, visually restrained *interior-facing doorway reveal* trims: left jamb, right jamb and head. All render as mesh via the canonical worldBoxes but have **zero collider**. They are entirely behind the rear wall (Z≥18.175), do not intersect the closed bookshelf (its back face Z=17.83), do not shrink the approved **1.60m × 2.35m opening**, and do not block the shelf movement (+2.15m X).
- Both browser Three.js and native Blender source exporter read exactly the same `stairV3.blocks`, so no duplicate static doorway shell should be added.

**Verification added:** `tests/approved-m2-paired-blockout.test.ts` checks roof and both split sidewalls meet the bookstore wall BACK face and that doorway trims never shrink physical clearance or collide with the shelf. The Blender authoring preflight enforces the same invariant. `tests/e2e/mobile.spec.ts` will save **`bookstore-secret-open-patch-b.png`** for side-by-side comparison of the originally reported view.

**Current source-level audit:** roof and upper sidewalls begin exactly Z=18.15; lower sidewalls still begin Z=17.85; portal clear volume contains no structural obstacle; Patch A's lower HQ infill stays present and collidable. Evidence: `production/evidence/patch-b-bookstore-secret-portal-static-audit.json`. **No npm unit/physics/E2E, browser render, Blender execution, Vercel check, deployment or main merge happened in this chat.**

**Required owner mobile retest:** open the shelf, stand on the Bookstore side at the same angle as screenshot 2, rotate camera and zoom: no ghost stripe above opening, no shimmering wall side, no floating frame; then cross the original 1.60m portal, traverse stairs, ensure Patch A wall still blocks the side fall, enter HQ and return. Browser and Form/Runtime gates remain PENDING until verified; do not call Patch B closed based on JSON alone.

## PATCH A — Lower stair → HQ enclosure hotfix (2026-10-20)

**Owner mobile-browser finding:** At the lower U-return landing facing back toward the stairs from HQ, the player could enter an uncovered void beside the staircase and fall. The main descent and return path otherwise worked. This request is **Patch A only**; bookstore secret doorway mesh/clipping from screenshot 2 is **Patch B, not changed**.

**Root-cause hypothesis from geometry:** The concrete shaft divider began at Z=19.80 while the lower landing occupies Z=18.00…19.80, leaving a full-height undercroft gap beside the lower corridor at X≈−3.5, Z=17.85…19.8. The side shaft wall's rightmost X boundary also stopped 0.10m short of the HQ jamb. This is inferred from geometry and browser screenshots; real repro is pending.

**Implemented in the SAME canonical V3 stair manifest** (`production/rooms/passage/design/stair-v3-connected-blockout.json`, **203 blocks immediately after Patch A**; Patch B later increases the active total to **208**):
- New **visible, collidable concrete infill** `stair.v3.hq.transition.divider-infill-wall` bounding **X[-3.65,-3.35], Y[-5.40,0], Z[17.85,19.80]**. It joins the lower landing, existing main stair divider and upper landing guard; leaves no empty corridor from landing into upper-flight undercroft.
- Existing outer shaft wall `stair.v3.shaft.side.-1.45` expanded **from X[-1.55,-1.35] to X[-1.55,-1.25]**, meeting the right boundary of `OP-HQ-01` instead of leaving a visible hairline gap.
- New *visual-only* lower wall foot trim and wayfinding detail, without new player collision.
- The original **1.80m clear lower corridor** remains **X[-3.35,-1.55]**, centered X=-2.45. The approved HQ rear door center remains X=-2.45, structural door aperture nominal width 2.40m; the **stair corridor itself remains narrower at 1.80m**, matching approved nominal stair lanes. No stair flight, control inputs, HQ furniture, logo or server room moved.

**Single-source correctness:** The browser `src/world/layout.ts` already imports `stairV3.blocks`, and `World.tsx` renders each box using the same `CuboidCollider` dimensions. The connected Blender export reads the same live `worldBoxes`, so the new wall should appear in **both** after those pipelines execute. No invisible-only collision.

**Source-level static checks observed:** barrier joins existing divider at Z=19.8 and reaches the HQ entrance edge at Z=17.85; full Y extent closes the fall cavity; 1.8m lower passage remains; original 20 Bookstore / 29 HQ anchors remain. `tests/approved-m2-paired-blockout.test.ts` asserts wall continuity and lane width; `tests/physics.test.ts` adds actual Rapier avatar pushing sideways at the lower landing then walking out/in to HQ; `scripts/blender/m2_two_rooms_blockout.py` checks patch geometry before Blender. These tests are **committed but NOT executed** in this chat.

**Mandatory mobile retest:** enter HQ from stairs → on the last landing intentionally push the joystick toward the *formerly open* side wall for a few seconds → confirm the avatar hits visible wall and **cannot pass/fall** → walk through the actual HQ entrance → go back to bookstore via stairs; test camera orbit while pressing sideways. Record screenshot and any remaining seam. Do not approve the patch based on static geometry alone.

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

1. `production/rooms/passage/design/stair-v3-connected-blockout.json` **208 current blockout objects**, collision-tagged. Includes all three floor landings, 28 intermediate treads (2×14 between two sets of 15 risers), enclosed side walls, turning divider, top guard, structural shaft ceiling and noncollision riser/nosing trim, actual supported rail posts, discreet luminaire housings and wayfinding marks. This is a **walkable 30-riser U-return**, NOT a final detailed modeled staircase.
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
