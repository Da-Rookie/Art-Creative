# M2 approved dual-room blockout — browser candidate + Blender authoring

**Date:** 2026-10-20  
**Status:** Browser source blockout **committed, not test-executed in this chat**. Blender **authoring script committed, not executed**; no `.blend`, `.glb` or rendered review image claimed.  
**Owner design locks:** `DEC-020` HQ V2, `DEC-021` Bookstore V3, earlier `M2 A–D`. Branch `feat/engine-foundation`; `main` untouched.

## Implemented in the repository

1. `src/world/layout.ts` now imports **actual approved** Bookstore V3 20-fixture plan and HQ V2 29-anchor plan and builds the matching, meter-scaled visual/collision proxies. `LOGO-01` intentionally uses the separate existing unmodified full-image `IdentityWall` implementation rather than a second opaque box.
2. The street/bookstore stair/HQ physics world remains **one persistent Rapier/Three scene**. Approved architecture and all five prior M2-C apertures, sliding shelf and 2×15 riser U-return remain unchanged.
3. The glass server enclosure has fixed collidable window-wall panels and an **actual open gap, Z 13.15–14.45 m, width 1.30 m** on the west side at X 6.25. The folded-away **visual-only** door leaf intentionally has **no collider**. This is a valid **passable blockout** of the approved opening, but **NOT a final swing-hinge/door-interaction implementation**. Validate exact rack aisle clearances and geometry in the real browser.
4. `src/world/World.tsx` and `src/world/art-pass-plan.ts` now draw book/monitor/rack proxy visuals against the revised approved fixture coordinates instead of historical ones.
5. `scripts/blender/m2_two_rooms_blockout.py` **reads the same approved fixture JSON** and calls the existing M4 geometry builder to create an editable review scene from the real structural surfaces, 5 EXACT Boolean architectural openings, preserved original logo, and 20 Bookstore + 28 HQ furniture proxies. It deletes historical furniture placeholders; adds the approved glazed enclosure. Optional GLB and renders are for **review only**; do not overlay an entire GLB over the browser's existing `worldBoxes` with duplicate colliders.
6. `tests/approved-m2-paired-blockout.test.ts` and `tests/python/test_m2_two_rooms_blockout.py` include regression checks for approved counts, exact fixture positions, protected-zone intrusions, original logo and door gap. The Python preflight can run without Blender.

## Execute in the *existing* ChatGPT Work repository environment

Use the **Blender 4.5.9 LTS headless already connected in Work**. Do not install paid assets or deploy Vercel, and do not merge `main`:

```bash
git fetch origin
git switch feat/engine-foundation
git pull --ff-only

# Browser source audit and test
npm ci
npm run typecheck
npm run lint
npm test
npm run build

# Python unit and geometry preflight (no Blender dependency)
python -m unittest discover -s tests/python -v
python scripts/blender/m2_two_rooms_blockout.py --repo-root . --preflight-only

# Actual native 3D authoring and export, in Work where Blender exists
blender -b -t 4 --python scripts/blender/m2_two_rooms_blockout.py -- \
  --repo-root . --export-glb --render

# Inspect local playable blockout in browser; test desktop AND touch controls.
npm run dev -- --host 0.0.0.0
```

Inspect `production/generated/m2-pair/`:

```text
m2-two-rooms-blockout-receipt.json
deddrop-M2-PAIR-BLOCKOUT.blend
deddrop-M2-PAIR-BLOCKOUT-REVIEW.glb    # optional, for review/inspection
renders/
  street-arrival.png
  bookshop-interior.png
  stair-return.png
  hq-arrival.png
  bookshop-floor-plan.png
  hq-floor-plan.png
  M2-bookstore-reading-from-entry.png
  M2-bookstore-rare-shelf.png
  M2-HQ-server-door.png
  M2-HQ-command-center.png
```

Generated files **only exist after a successful actual run**. If rendering or exporting fails, report the traceback and keep the gates pending. Retain editable Blender source and review evidence; get explicit approval before adding final-quality 3D props.

## Active HQ authority and camera-facing layout check (DEC-022)

The Product Owner retired the *legacy* HQ layout. **HQ V2 is the only active HQ layout**; use `production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json` with its 16 zones, 29 anchors and 188 design-only microdetail groups. Old browser/Blender HQ placement references are historical, not an alternate layout. Do not delete approved HQ V2 geometry or the original DedDrop identity art.

**Critical reported mismatch — not runtime-verified:** The owner sees the bookstore cashier on the right instead of the requested left, a misplaced secret entry/stair relationship, and the HQ servers on the left instead of the expected right. Audit positions **from two specified reference views**, not arbitrary orbit angles:

- Bookstore: character enters at `Z≈0` heading toward `+Z`; **cashier visually left**, secret rear bookshelf/door **visually right**, reading corner open from the entry. World positive-X can appear on the *screen's left* from this heading.
- HQ: character emerges from the U-return stair into HQ near `Z≈18` heading toward `-Z`; **server room visually right**, with glass partition and 1.30m doorway. World positive-X can appear on the *screen's right* from this opposite heading.
- Verify camera yaw, world-coordinate conventions, route markers, shelf motion, both flights/landings, HQ arrival opening, and static/kinematic collider parity **as one connected geometry contract**. Do not apply a blind global X mirror: the bookstore and HQ are entered in opposite facing directions.
- Before marking blockout ready for owner review, capture player-camera evidence for **both** reference views and forward/reverse desktop/mobile traversal. Static anchor/count tests alone cannot prove screen-left and screen-right.

**Gate: NOT VERIFIED / OWNER BLOCKOUT APPROVAL PENDING.** Changes to geometry must be rechecked against approved fixture locations, circulation, original logo integrity and the continuous physical journey. No full-detail production yet.

## Blockout owner acceptance requirements

| Location | Check from character camera (not only top-down render) | Pass threshold |
|---|---|---|
| Street → shopfront | Door usable, two windows, no false storefront blocker | Enter/exit while camera rotates |
| Bookstore V3 entrance | Open left-front reading corner clearly visible | No tall prop or shelving blocking it |
| Six perimeter bays | Bookstore visibly grouped into correct categories | V3 anchors aligned; no legacy positions |
| Central book fixtures | Three islands + featured table; good circulation | Keep `[-1.25,1.25]` central 2.50m spine clear |
| Back-left retail | Cash register, stool, stock and rear rare books where expected | Real walkaround; checkout queue not blocked |
| Rear-right secret | Trigger, shelf sweep -2.15m, actual 1.60m aperture | Discovery/interact/descend/return works |
| U-return stair | Real 30 risers; no collision gap, headroom or camera snag | Reversible descent/ascent on desktop and mobile |
| HQ command/workstation | CMD-01/02/03, six different desks, repair/storage/pantry/lounge | Approved 29-anchor layout; no central corridor collision |
| Server enclosure | 6 racks behind transparent glazing, 1.30m west door gap | Walk into/out of server; evaluate leaf swing and service aisle as future review |
| Original logo | Full unmodified JPEG visible from center arrival route | Source SHA intact, no crop/overlays |
| Entire scene | Collision and visual geometry match, quality modes respond | No crash/softlock/giant FPS drop; measured later on real devices |

## Hard stop / remaining work

- **Not executed here:** `npm ci`, `npm run typecheck`, unit tests, native Blender script, GLB export, screenshots, desktop/mobile runtime E2E, real GPU benchmarks. We have **source commits and static source checks** only until those tools execute in Work.
- The current Blender script is **review candidate**. A passing preflight never proves Boolean topology, glass appearance, headroom, FOV occlusion, valid door swing or material finish.
- The server leaf is deliberately shown folded open and nonphysical for **safe doorway width testing**; a fully animated hinged door and collision authority is not part of this pass.
- Re-run historical browser E2E after replacing old colliders. Keep old test receipts dated and separate; do not treat them as passing this revised layout.
- **Form** and **Runtime** gates remain PENDING. No full-detail assets, original/logo edits, purchases, Vercel checks, public deploy, or merge without explicit downstream approval.

**Next decision after actual review:** Owner approves/rejects **both** Bookstore V3 + HQ V2 blockout based on real browser navigation and Blender views. Only then start final high-fidelity modeling, PBR, UVs, prop variants and optimization.
