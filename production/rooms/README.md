# DedDrop rooms — M4 current source versus archived M2 room packets

**CURRENT AUTHORITY — DEC-024 (20 Oct 2026):** M2 mobile walk-through passed Product Owner review for the connected Bookstore V3 → Stair V3 → HQ V2 world. Use `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json` (machine readable) and `production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md` for current Blender-based M4 production.

## ACTIVE — must be used for new Blender models

| Geometry owner | Current path |
|---|---|
| Runtime's real geometry and collision | `src/world/layout.ts` (imports Bookstore V3, Stair V3 and HQ V2 geometry) |
| Bookstore V3 fixtures | `production/rooms/bookshop/design/bookstore-v3-layout-proposal.json` (20 approved anchors) |
| Stair V3 | `production/rooms/passage/design/stair-v3-connected-blockout.json` (208 parts, full-height central walls, approved safety/visual patches) |
| HQ V2 fixtures / service glass | `production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json` (16 zones, 29 anchors) |
| Interior detail targets | Bookshop's `bookstore-v3-dressing-manifest.json` (50 groups) and HQ's `hq-v2-microdetail-manifest.json` (188 groups) |
| Actual current-world export | `scripts/export-connected-blockout.mts` |
| Native Blender source composer | `scripts/blender/m2_two_rooms_blockout.py` (uses current-world export + shared legacy Boolean *library*) |

## HISTORICAL — do not author from these snapshots

- `production/rooms/bookshop/room-layout.json` and associated earlier standalone packet layout.
- `production/rooms/passage/room-layout.json`: contains historical +4.55/+2.45 stairs and must **never** replace active −4.55/−2.45 U-return.
- `production/rooms/deddrop-hq/room-layout.json` and historical furnishing coordinates.
- Old packet `openings.json` and `props.json` where their axes/coordinates conflict with current V3/V2 live runtime.
- `production/M4_HEADLESS_RUNBOOK.md` and direct CLI of `scripts/blender/m4_blender_review.py`; only `build_blender` inside that script remains a helper library consumed by the current wrapper.

**Preserve historical files unchanged.** Their outdated coordinates are needed for history, old audits and evidence. Do not delete, edit, reclassify them as Form PASS, or use them for new high-fidelity M4 models.

## Gate to run in Work before Blender

```bash
git fetch origin
git switch feat/engine-foundation
git pull --ff-only
npm ci
npm run verify:m4-source
node --import tsx scripts/export-connected-blockout.mts
python scripts/blender/m2_two_rooms_blockout.py --repo-root . --preflight-only
blender -b -t 4 --python-exit-code 1 --python scripts/blender/m2_two_rooms_blockout.py -- --repo-root . --export-glb --render
```

Use the actual Blender binary available in Work; the commands are a handoff, not evidence they executed. Work must verify and inspect native `.blend`, review renders, geometries, original logo and actual mobile/desktop runtime after M4 assets are authored. Form Gate (M4) and Runtime Gate (M5) remain PENDING.
