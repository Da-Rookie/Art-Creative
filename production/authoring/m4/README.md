# M4 native production — active V3 / HQ V2

Authoring follows `production/M4_ACTIVE_GEOMETRY_AUTHORITY.json` and DEC-024.
Do not run the historical `m4_blender_review.py` standalone authoring CLI.

Observed tool: Blender 4.5.9 LTS, build hash `8bf95cbd38d1`, CPU headless.
Distribution: https://download.blender.org/release/Blender4.5/blender-4.5.9-linux-x64.tar.xz
The tool is installed outside the repository. Initial extraction had short writes;
all truncated files were identified by archive entry size and repaired before use.
`game-dev` is absent: no Game Asset Production CLI/package-validation receipt is
claimed. Its provenance/inspection policy informs the equivalent local Blender
checks. Build 3D Game Rooms and Contour3D guide the actual native authoring.
No paid provider, generation credits, external model or texture has been used.

Run from repository root, with your observed Blender 4.5 executable on PATH:

```sh
node scripts/verify-m4-source-authority.mjs
node --import tsx scripts/export-connected-blockout.mts
python scripts/blender/m2_two_rooms_blockout.py --repo-root . --preflight-only
blender -b -t 4 --python-exit-code 1 --python scripts/blender/m2_two_rooms_blockout.py -- --repo-root . --export-glb --render
python production/authoring/m4/material_tiles.py
python production/authoring/m4/book_atlas.py
blender -b -t 4 --python-exit-code 1 --python scripts/blender/m4_high_fidelity.py
blender -b -t 4 --python-exit-code 1 --python scripts/blender/m4_review.py -- --export
blender -b -t 4 --python-exit-code 1 --python scripts/blender/m4_review.py -- --render --width 800 --samples 8
```

`material_tiles.py` uses NumPy/Pillow. These are authoring dependencies, not web
application dependencies. Tiles are original deterministic 512px base-color,
roughness and tangent-normal resources. Repeating UV overlap is intentional;
these are not unique lightmap UVs. Text objects use Blender's built-in Bfont;
Blender-distributed font license notices are retained in `licenses/`.

The base `.blend` retains the exact 208 stair boxes, structural meshes and five
applied Exact Boolean apertures. The detail `.blend` retains named parts,
curves, bevels, weighted-normal/solidify modifiers, editable text and packed PBR
resources. Accepted furniture envelopes remain hidden reference objects, excluded
from detail delivery exports. Review GLBs contain semantic presentation layers;
they do not replace Rapier colliders or the current runtime renderer.

All 188 HQ and 50 bookstore design IDs are mapped in `authoring-receipt.json`.
A mapped ID is not an artistic acceptance: some entries are clear-space rules,
material treatments or later camera/UI checks. All modeled entries are review
candidates. Review low/high texture/geometry tiers, support/clipping, individual
closeup finish and baked lighting before admitting any asset into M5.

The Operative remains the existing engineering proxy. M4.5 requires distinct
owner visual-reference approval; no new character appearance is silently locked.
Form Gate and M5 Runtime Gate remain pending. No runtime asset replacement,
merge to main, deployment or Vercel inspection is performed in this batch.
