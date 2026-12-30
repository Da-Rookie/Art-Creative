import hashlib, json, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'production/generated/m4-production/review/refined-candidate-manifest-20261117.json'
candidate = ROOT / 'production/generated/m4-production/deddrop-M4-high-fidelity-review-refined-20261117.blend'
baseline = ROOT / 'production/generated/m4-production/deddrop-M4-high-fidelity-review.blend'
raw = ROOT / 'production/generated/m4-production/recovery/a12af55-native.blend'
candidate_sha = '4158c2d5c5a76b7bd0b25fb30a96ddfe84da8590cfd67687b61b121b79d14b14'
baseline_sha = '90ba76757b3aed91ba8f068fa47350276787c10765f4cc43265f0bfd219dced2'
raw_sha = 'a12af55fe8873e4391c31d3ec7c15397d806a5ac89f0f0db4602a89196da70a8'

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()

def load(rel):
    return json.loads((ROOT / rel).read_text(encoding='utf-8'))

def checked_file(rel, expected=None):
    p = ROOT / rel
    actual = sha(p) if p.is_file() else None
    return {'file': rel, 'exists': p.is_file(), 'sha256': actual,
            'status': 'PASS' if p.is_file() and (expected is None or actual == expected) else 'FAIL'}

assert sha(candidate) == candidate_sha
assert sha(baseline) == baseline_sha
assert sha(raw) == raw_sha

glb_receipt = load('production/generated/m4-production/review/glb-receipt.json')
glbs = [r for r in glb_receipt if r.get('nativeSha256') == candidate_sha]
assert len(glbs) == 15
glb_checks = []
for r in glbs:
    rel = r['file'].replace('\\', '/')
    glb_checks.append({**checked_file(rel, r['sha256']), 'asset': r['asset'], 'tier': r['tier'], 'triangles': r['triangles']})
assert all(x['status'] == 'PASS' for x in glb_checks)

render_receipt = load('production/generated/m4-production/review/render-receipt-all.json')
renders = [r for r in render_receipt if r.get('nativeSha256') == candidate_sha and r.get('samples') == 4 and r.get('width') == 400]
assert len(renders) == 36
render_checks = []
for r in renders:
    rel = r['file'].replace('\\', '/')
    render_checks.append({**checked_file(rel, r['sha256']), 'camera': r['camera'], 'samples': r['samples'], 'width': r['width']})
assert all(x['status'] == 'PASS' for x in render_checks)

roundtrip = load('production/generated/m4-production/review/glb-roundtrip.json')
roundtrip_entries = roundtrip if isinstance(roundtrip, list) else roundtrip.get('entries', roundtrip.get('results', []))
roundtrip_pass = (roundtrip.get('status') in ('PASS', 'PASS_ALL') if isinstance(roundtrip, dict) else all(str(x.get('status', '')).startswith('PASS') for x in roundtrip_entries)) and len(roundtrip_entries) == 15

git = lambda *args: subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()
manifest = {
    'schema': 'deddrop.m4.refined-candidate-manifest.v1',
    'candidate': {'file': str(candidate.relative_to(ROOT)).replace('\\', '/'), 'sha256': candidate_sha, 'status': 'PASS_IMMUTABLE_REFINED_WORKING_CANDIDATE'},
    'baseline': {'file': str(baseline.relative_to(ROOT)).replace('\\', '/'), 'sha256': baseline_sha, 'actualSha256': sha(baseline), 'status': 'PASS_UNCHANGED'},
    'rawCheckpoint': {'file': str(raw.relative_to(ROOT)).replace('\\', '/'), 'sha256': raw_sha, 'actualSha256': sha(raw), 'status': 'PASS_UNCHANGED'},
    'git': {'branch': git('branch', '--show-current'), 'head': git('rev-parse', 'HEAD'), 'commitCount': int(git('rev-list', '--count', 'HEAD')), 'isShallow': git('rev-parse', '--is-shallow-repository') == 'true'},
    'nativeRegression': {'protectedObjects': 283, 'stairSourceBoxes': 208, 'structuralOpenings': 5, 'hqObjectCount': 4304, 'duplicateCandidatesAfter': 0, 'shelfTravelM': 2.15, 'logo': 'PASS_PACKED_ORIGINAL', 'status': 'PASS_SCOPED_NATIVE_AUDITS'},
    'textures': load('production/generated/m4-production/review/refined-static-form-audit-20261117.json')['externalTexturePaths'],
    'glb': {'count': len(glb_checks), 'checks': glb_checks, 'roundtrip': {'report': 'production/generated/m4-production/review/glb-roundtrip.json', 'entryCount': len(roundtrip_entries), 'status': 'PASS' if roundtrip_pass else 'FAIL'}},
    'renders': {'count': len(render_checks), 'checks': render_checks, 'status': 'PASS_36_NATIVE_RENDER_RECEIPTS'},
    'dynamicShelf': load('production/generated/m4-production/review/dynamic-shelf-validation-20261117.json'),
    'visualRefinement': load('production/generated/m4-production/review/visual-refinement-20261117.json'),
    'staticFormAudit': load('production/generated/m4-production/review/refined-static-form-audit-20261117.json'),
    'gates': {'formGate': 'PENDING_REVIEW_NOT_PASS', 'runtimeGate': 'NOT_ATTEMPTED_LIVE_RAPIER_WEBGL', 'mergeDeployRuntimeReplacement': 'NOT_DONE'},
}
OUT.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'manifest': str(OUT), 'candidate': candidate_sha, 'glbCount': len(glb_checks), 'renderCount': len(render_checks), 'roundtripEntryCount': len(roundtrip_entries)}, indent=2))
