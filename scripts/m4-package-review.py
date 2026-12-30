"""Seal only matching native/export/render/test evidence into a review index.
This packages local review files; it never sets an approval or admits runtime assets.
"""
import collections
import hashlib
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'production/generated/m4-production/review'

def read(name):
    return json.loads((OUT / name).read_text())

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verify(entry):
    path = ROOT / entry['file']
    assert path.is_file() and digest(path) == entry['sha256'], entry['file']

native = OUT.parent / 'deddrop-M4-high-fidelity-review.blend'
native_hash = digest(native)
author, audit, clearance = [read(n) for n in ('authoring-receipt.json', 'native-audit.json', 'detail-clearance.json')]
exports, renders, roundtrips = [read(n) for n in ('glb-receipt.json', 'render-receipt-all.json', 'glb-roundtrip.json')]
webgl, validation = [read(n) for n in ('glb-webgl-smoke.json', 'validation-results.json')]
assert audit['nativeSha256'] == clearance['nativeSha256'] == native_hash
assert clearance['status'] == 'PASS_EVALUATED_VERTEX_AABB_ONLY'
assert audit['sourceParity']['status'] == 'PASS' and all(x['status'] == 'PASS' for x in audit['booleans'])
assert audit['nativeLogo']['status'] == 'PASS_BYTES_FULL_FRAME_ASPECT'
assert not audit['missingImageFiles']
for path, value in author['authoringSourceHashes'].items():
    assert digest(ROOT / path) == value, ('stale authoring source', path)
expected = {(asset, tier) for asset in ('hq', 'bookstore', 'stairs', 'facade', 'shelf') for tier in ('high', 'medium', 'low')}
assert {(x['asset'], x['tier']) for x in exports} == expected and len(exports) == 15
assert len(renders) == 36 and {x['camera'] for x in renders} == set(author['reviewCameras'])
for entry in exports + renders:
    assert entry['nativeSha256'] == native_hash, entry['file']
    verify(entry)
for results in (roundtrips, webgl['results']):
    assert len(results) == 15
    assert {x['file']: x['sha256'] for x in results} == {x['file']: x['sha256'] for x in exports}
assert all(x['status'].startswith('PASS') for x in roundtrips)
assert webgl['status'] == 'PASS_ISOLATED_WEBGL_IMPORT_NOT_M5_RUNTIME' and not webgl['errors']
assert validation['status'] == 'PASS_ENGINEERING_ONLY'

textures = sorted((ROOT / 'production/authoring/m4/textures').glob('*.png'))
provenance = {
    'schema': 'deddrop.m4.asset-provenance.v1', 'paidProviders': [], 'thirdPartyModels': [],
    'geometry': 'Original local Blender Python assemblies, meshes, curves and editable modifiers; active V3 substrate from this repository.',
    'textures': [{'file': str(p.relative_to(ROOT)), 'sha256': digest(p), 'bytes': p.stat().st_size,
                  'source': 'Original deterministic local NumPy/Pillow authoring; no downloaded photography or AI/provider output'} for p in textures],
    'fictionalBookCatalog': 'production/authoring/m4/book-catalog.json; original fictional titles, dimensions and geometric jackets; no real publisher marks.',
    'nativePhotos': 'Three full-frame renders of the actual connected V3 base, packed into the native scene; source files in generated/m2-pair/renders.',
    'fonts': 'Blender distributed Bfont in native editable text; DejaVu Sans for locally rasterized book atlas. Font notices in authoring/m4/licenses.',
    'brand': {'file': 'public/assets/brand/deddrop/deddrop-logo-original.jpeg', 'sha256': audit['logoSha256'],
              'rights': 'Owner-supplied immutable original. No additional license or trademark clearance invented.', 'nativeCheck': audit['nativeLogo']},
    'tooling': {'blender': audit['blender'], 'mode': 'CPU headless', 'gameDevCli': 'NOT_INSTALLED; equivalent local checks, no canonical game-dev package-validation claim'},
}
(OUT / 'asset-provenance.json').write_text(json.dumps(provenance, indent=2) + '\n')

counts = collections.Counter(g['status'] for g in author['groups'].values())
rows = '\n'.join(f"| {x['asset']} | {x['tier']} | {x['triangles']:,} | {x['bytes']/1_000_000:.2f} | {x['batchedMaterialMeshes']} |" for x in exports)
status_rows = '\n'.join(f'| {name} | {count} |' for name, count in sorted(counts.items()))
shots = {x['camera']: x for x in renders}
featured = ['HQ-14-detail', 'command-close', 'rack-close', 'HQ-15-detail', 'bookstore-reading', 'storefront', 'stair-lower']
images = '\n\n'.join(f"**{name}**\n\n![{name}]({Path(shots[name]['file']).relative_to('production')})" for name in featured)
text = f'''# M4 — native Blender review candidate

Branch: `feat/engine-foundation`. Function baseline: owner accepted under DEC-024.
**Form: PENDING. M5: NOT ADMITTED. Character reference: PENDING separate owner approval.**
This is a concrete environment asset review packet, not a declaration that M4 or production is complete.

[Editable Blender source](generated/m4-production/{native.name}) · [All 36 actual renders](generated/m4-production/review/review.html) · [File integrity index](generated/m4-production/review/review-package.json)

Blender {audit['blender']}, CPU headless. Native SHA-256: `{native_hash}`.
The current gameplay renderer, colliders, shelf mechanism and mobile controls have not been replaced.

## Observed checks

- Reopened native: 280 source envelopes match within 0.01 mm; all 208 Stair V3 source parts retained.
- Five applied Exact Boolean apertures: 125/125 grid rays clear; zero non-manifold edges on tested walls.
- {clearance['checkedDetailObjects']:,} evaluated detail objects: no protected-circulation AABB violations or lateral/vertical shell findings. Vertical bounds derive from the actual source floor/ceiling, not assumed heights.
- Packed native logo bytes match the immutable JPEG; full-frame UVs and original 1536:858 aspect verified.
- Fifteen actual GLB files reimported in clean Blender scenes: topology and bounds checked with 1 mm Draco quantization tolerance.
- Fifteen isolated Three.js/WebGL2 imports: no page/GL errors. Chrome {webgl['browser']}, software GPU; these are import/compile checks, not gameplay or device FPS benchmarks.
- TypeScript, ESLint, 39 Vitest tests, 10 Python regressions, six native immediate-text-transform cases, and production build pass. Detailed observed commands/output: [validation-results.json](generated/m4-production/review/validation-results.json).

## Authored detail coverage

All 188 HQ and 50 bookstore design IDs are accounted for. IDs marked modeled remain review candidates. Clear-space reservations intentionally add no mesh.

| Recorded status | Groups |
| --- | ---: |
{status_rows}

Native parts include command/work desks, keyboards, monitor mounts, task chairs, six server assemblies and ports/cables, repair tools, power/UPS cabinets, storage, lounge/pantry, wall graphics, ceiling services and practical fixtures. Bookstore includes accepted furniture anchors, fictional atlas inventory, reading/cashier dressing, archive, movable shelf details and shopfront joinery. Stair source geometry stays intact with added finish details.

## Measured review assets

Semantic detail layers exclude the preserved structural substrate and existing logo plane. Load them with the source scene for full room review. Each file is world aligned; the shelf is an independent layer at its accepted closed position. None is admitted into the game.

| Layer | Tier | Triangles | MB, decimal | Material meshes |
| --- | --- | ---: | ---: | ---: |
{rows}

High evaluates the full editable source. Medium reduces bevel/curve sampling. Low omits bevels, text under 35 mm and meshes under 20 mm and further reduces curves. Medium/Low glass uses alpha blending to avoid a measured full-scene transmission prepass. Textures share the same resolution across tiers. Draco level 6 / position 16 bits. These are review LOD candidates; silhouette/readability and real-device budgets remain unapproved.

## Outstanding work and approval scope

Review the images for composition, realistic construction, HQ-versus-bookstore detail hierarchy, warm bookstore versus industrial HQ lighting, ceiling attachments, server glazing/door orientation, shelf concealment and brand presentation. A positive visual response is not a substitute for remaining technical checks.

Still pending: exhaustive BVH support/contact and swept shelf/camera checks; close-up topology/UV/material finish review; unique traffic/wear masks; lightmap baking; production camera inspection; real mobile/device benchmarks; final texture-tier admission. The operative remains the engineering proxy until a distinct owner visual reference is approved. No character production-final claim is made.

The approval sought next is feedback on this environment review candidate and its remaining finish work. **Do not mark Form passed or begin M5 runtime replacement until outstanding Form findings are resolved and the owner explicitly approves.** No paid service, main merge, Vercel inspection or deployment occurred.

## Actual native renders

{images}
'''
(ROOT / 'production/M4_FORM_REVIEW.md').write_text(text)
cards = []
for entry in renders:
    name = html.escape(entry['camera'])
    path = html.escape(str(Path(entry['file']).relative_to('production/generated/m4-production/review')))
    cards.append(f'<figure><a href="{path}"><img loading="lazy" src="{path}" alt="{name}"></a><figcaption>{name}</figcaption></figure>')
page = f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>DedDrop M4 — native review</title>
<style>body{{margin:0;background:#111a1c;color:#e5e1d5;font:16px system-ui}}header{{padding:28px;max-width:1000px}}h1{{font-size:32px;margin:0 0 12px}}a{{color:#8fd9d5}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:18px;padding:18px}}figure{{margin:0;background:#1c282b;border:1px solid #3b494b;border-radius:8px;overflow:hidden}}img{{width:100%;display:block}}figcaption{{padding:12px}}code{{word-break:break-all}}</style>
<header><h1>DedDrop / M4 environment review</h1><p>36 actual Blender renders · Form pending · M5 not admitted</p><p>Each image comes from the same reopened editable source. Click for original resolution. Software WebGL checks do not establish device FPS.</p><p><a href="../{native.name}">Download editable .blend</a> · <a href="review-package.json">Integrity index</a> · <a href="../../../M4_FORM_REVIEW.md">Checks, budgets and outstanding work</a></p><small>Native SHA-256 <code>{native_hash}</code></small></header><main class="grid">{''.join(cards)}</main></html>'''
(OUT / 'review.html').write_text(page)
paths = {native, *[ROOT / e['file'] for e in exports + renders]}
paths.update(OUT / n for n in ['authoring-receipt.json','native-audit.json','detail-clearance.json','glb-receipt.json','render-receipt-all.json','glb-roundtrip.json','glb-webgl-smoke.json','validation-results.json','lighting-manifest.json','asset-provenance.json','review.html'])
paths.add(ROOT / 'production/M4_FORM_REVIEW.md')
package = {'schema': 'deddrop.m4.review-package.v1', 'status': 'INTEGRITY_CHECKED_REVIEW_CANDIDATE', 'nativeSha256': native_hash,
           'formGate': 'PENDING_OWNER_AND_REMAINING_TECHNICAL_REVIEW', 'runtimeGate': 'NOT_ATTEMPTED',
           'files': [{'file': str(p.relative_to(ROOT)), 'sha256': digest(p), 'bytes': p.stat().st_size} for p in sorted(paths)]}
(OUT / 'review-package.json').write_text(json.dumps(package, indent=2) + '\n')
print('SEALED_M4_REVIEW', len(package['files']), 'files', len(exports), 'GLBs', len(renders), 'renders')
