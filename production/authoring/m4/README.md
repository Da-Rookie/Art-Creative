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
blender -b -t 4 --python-exit-code 1 --python scripts/blender/m4_detail_clearance.py
blender -b -t 4 --python-exit-code 1 --python scripts/blender/m4_review.py -- --export
blender -b -t 4 --python-exit-code 1 --python scripts/blender/m4_review.py -- --render --width 800 --samples 8
blender -b -t 4 --python-exit-code 1 --python scripts/blender/m4_glb_roundtrip.py
BLENDER_EXECUTABLE_PATH=/absolute/path/to/blender node scripts/m4-validate.mjs
BROWSER_EXECUTABLE_PATH=/absolute/path/to/chromium node scripts/m4-asset-smoke.mjs
python scripts/m4-package-review.py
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

Current evidence lives under `production/generated/m4-production/review/`.
The packager rejects mixed source hashes, missing camera coverage and stale GLB
import checks. Historical/interrupted root exports are excluded from Git. Render
and GLB receipts are written after each completed view/tier. Do not run concurrent
writers to the same review folder; use one heavy Blender job at a time.

High preserves full evaluated geometry. Medium reduces editable bevel/curve
sampling in temporary evaluated copies; Low also removes tiny mesh details and
small extruded lettering. Original book titles remain in the shared atlas.
Medium/Low glass uses alpha instead of transmission to avoid a measured full-scene
prepass. Textures retain shared resolution. These are review candidates, not
accepted mobile presets. Draco compressed positions are checked within 1 mm.

Native immediate-text-transform regressions run without a dependency-graph update
to catch stale newly created FONT matrices. Detailed clearance uses evaluated mesh
vertices, actual source floor/ceiling levels and protected circulation volumes.
This found and corrected misplaced microtype, below-floor drawer faces/restock
boxes and a Bezier cable elbow overshooting the ceiling. The native geometry and
original source recipe were corrected together; no gameplay source changed.

All 188 HQ and 50 bookstore design IDs are mapped in `authoring-receipt.json`.
A mapped ID is not an artistic acceptance: some entries are clear-space rules,
material treatments or later camera/UI checks. All modeled entries are review
candidates. Review low/high texture/geometry tiers, support/clipping, individual
closeup finish and baked lighting before admitting any asset into M5.

The Operative remains the existing engineering proxy. M4.5 requires distinct
owner visual-reference approval; no new character appearance is silently locked.
Form Gate and M5 Runtime Gate remain pending. No runtime asset replacement,
merge to main, deployment or Vercel inspection is performed in this batch.


## Supervised continuation from the committed native checkpoint

```sh
python scripts/m4-run-review.py --blender /absolute/path/to/blender --browser /absolute/path/to/chromium
python scripts/m4-run-review.py --blender /absolute/path/to/blender --through render
```

The Linux supervisor runs source/version checks, clearance, export, render,
roundtrip, engineering, WebGL and packaging serially. It does not rebuild the
native scene, install tools, call providers, replace runtime assets or approve gates.
It verifies authoring-recipe hashes and the authorized feature branch first.

A completed 15-file export can be reused only when native/script/file hashes and
tier coverage match. Rendering runs in four-camera batches, with HQ views first,
to release Blender memory between batches. Individual renders are reused only
when their native hash, render-script hash, width, samples and image hash match.
A rerender replaces the old camera entry instead of appending duplicate coverage.
Truncated JSON receipts trigger fresh work; receipt writes use atomic replacement.

An advisory output-folder lock prevents simultaneous supervisor instances.
Manual Blender jobs do not acquire this lock; do not run them concurrently.
Owned command groups are stopped after completion, timeouts or handled signals,
including descendants left by an exited wrapper. Linux parent-death signaling
also interrupts the supervisor if its outer wrapper disappears. Forceful host
shutdown may still prevent cleanup; receipts are the recovery boundary.

Logs are Git-ignored under generated/m4-production/review/logs. The atomic
pipeline-state.json records command status and keeps Form pending. Command
success is not artistic acceptance or a final M4 completion certificate.

**Not executed yet:** the supervisor, render-cache correction and four new
receipt/process-lifecycle regressions were added through the GitHub connector
while the execution environment was unavailable. Earlier validation results do
not certify these changes. Run the Python suite and supervised review when
execution returns.
