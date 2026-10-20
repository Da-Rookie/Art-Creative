## STOP — Historical M2 Blender invocation, replaced by current Work M4 handoff (DEC-024)

**Do not run this runbook's direct native Blender authoring command for the accepted V3 world.** It uses OLD `production/rooms/{bookshop,passage,deddrop-hq}/room-layout.json` packet geometry and `scripts/blender/m4_blender_review.py`, whose direct native CLI was explicitly disabled after the Bookstore V3 / Stair V3 / HQ V2 connectivity fixes. Using it would reintroduce the deprecated stair and mirrored rooms.

**Current authoritative Work production guide:** `production/M4_WORK_BLENDER_PRODUCTION_HANDOFF.md`.
**Current machine-readable source authority:** `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json`.
**Required Work guard:** `node scripts/verify-m4-source-authority.mjs`. Never execute the historical native Blender command below.
**Current code pipeline:** `node --import tsx scripts/export-connected-blockout.mts`, then `python scripts/blender/m2_two_rooms_blockout.py --repo-root . --preflight-only` and `blender -b -t 4 --python-exit-code 1 --python scripts/blender/m2_two_rooms_blockout.py -- --repo-root . --export-glb --render`. Validate that Blender executable really exists in the Work session. Owner accepted the latest M2 mobile walkthrough, but M4 Blender Form and final Runtime remain PENDING.

This older document is preserved below only as historical research/evidence. Its earlier pending-M2 commentary has been superseded by DEC-024.

---

# DedDrop M4 — Blender 4.5.9 headless execution and review

**Status:** Script and source preflight committed; **Blender process not executed from this ChatGPT session**. M2 A–D Function blockout owner-approved 2026-10-20; Form and Runtime approvals pending.  
**Environment:** Product Owner states Blender 4.5.9 LTS is connected and working headless in the **separate ChatGPT Work session**. Preserve that environment and reuse its existing executable. Do not reinstall Blender or invoke Vercel for M4.

## Branch and source

- GitHub repository: `Da-Rookie/Art-Creative`
- Branch: `feat/engine-foundation`; `main` remains untouched
- Review script: `scripts/blender/m4_blender_review.py`
- Source manifests: `production/rooms/{bookshop,passage,deddrop-hq}/room-layout.json` and `openings.json`
- Preflight receipt: `production/evidence/m4-source-preflight.json`

The script uses the **same 84 unique geometry boxes** and **five scheduled openings** as the existing runtime validation world. It reconstructs the three segmented parent walls (`shop.front`, `shop.rear`, `hq.rear`) and applies five evaluated Blender `EXACT` Boolean openings to those parents. It preserves correct Y-up → Blender Z-up geometry transformation and uses an unaltered full-frame source-logo texture **only after comparing raw JPEG bytes with the locked SHA-256**.

## In the existing Work session

From the clean working tree of `feat/engine-foundation`, keeping the connected Blender 4.5.9:

```bash
git fetch origin
git switch feat/engine-foundation
git pull --ff-only
python -m unittest discover -s tests/python -v
python scripts/blender/m4_blender_review.py --repo-root . --preflight-only
blender -b -t 4 --python scripts/blender/m4_blender_review.py -- --repo-root . --render
```

Use the configured headless Blender binary in Work if it is not named `blender` on PATH. **Do not run the Blender step on a machine without the actual available executable.** The script saves:

```text
production/generated/m4/
├── deddrop-M4-CANDIDATE.blend
├── m4-review-receipt.json
└── renders/
    ├── street-arrival.png
    ├── bookshop-interior.png
    ├── stair-return.png
    ├── hq-arrival.png
    ├── bookshop-floor-plan.png
    └── hq-floor-plan.png
```

Check the generated receipt for `blenderVersionObserved`, `evaluatedExactBooleans`, `brandSourcePresent` and `renderFiles`. Open the **actual Blender scene** and visually inspect every view and aperture. A successful save is **not** proof of topology, material finish, rigging, performance or artistic approval.

## Review checklist

1. Compare lower-room/ceiling plans and HQ-under-bookstore dimensions to the *existing* geometry-backed Function packet; record owner acceptance or requested revisions explicitly.
2. Inspect five Boolean cuts: no blocked door, thin sliver, flipped normal, sealing leak or missing destination.
3. Inspect stair underside, step headroom, structural contacts, camera sweep and actual player route. Cross-check real Rapier collision mesh; Blender render does not certify gameplay.
4. Review the **original full-logo image** plane for correct facing, aspect, color and readable position; do not re-encode or stylize the JPEG.
5. Review Operative references/turnaround, material rights, and prop images independently; the scene is **not** a completed character rig or PBR package.
6. After Function approval and approved references, proceed to final material/asset modeling, UV/PBR, licensed rig/animations, GLB tiers and Form QA. Paid providers need **new specific spend authorization**.
7. Only after Form approval, integrate GLBs into the persistent React Three Fiber/Rapier world, test mobile and desktop full physical round trip, real GPU FPS and Runtime approval.

## Honest status

| Gate / deliverable | State |
|---|---|
| Source manifests and geometry preflight | **Static check previously measured; M2 A–D subsequently owner-approved. Not Blender execution** |
| Headless Blender 4.5.9 LTS availability | **Reported available by Product Owner in Work** |
| Blender `.blend` generation | **NOT EXECUTED HERE; command prepared** |
| Exact Boolean evaluation in Blender | **NOT VERIFIED HERE** |
| Render suite | **NOT EXECUTED HERE** |
| Final Operative rig / realistic asset GLBs | **NOT CREATED** |
| Function / Form / Runtime owner gates | **Function A–D OWNER APPROVED; Form/Runtime PENDING** |
| Production deploy and merge | **OUT OF SCOPE / NOT PERFORMED** |

### Lessons from current checkpoint

Use the Build 3D Game Rooms gameplay-room workflow and Contour3D editable mesh inspection. Do not confuse render success with Form approval. Review real Blender files and preserve source scene so the geometry remains editable.
