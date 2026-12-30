import hashlib, html, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'production/generated/m4-production'
REVIEW = BASE / 'review'
OUT = REVIEW / 'owner-review-20261117'
OUT.mkdir(parents=True, exist_ok=True)
for name in ('renders', 'details', 'diagnostics', 'reports'):
    (OUT / name).mkdir(exist_ok=True)

candidate = BASE / 'deddrop-M4-high-fidelity-review-refined-20261117.blend'
expected = '4158c2d5c5a76b7bd0b25fb30a96ddfe84da8590cfd67687b61b121b79d14b14'
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
assert sha(candidate) == expected, 'candidate hash mismatch'

authority = json.loads((ROOT / 'production/M4_ACTIVE_GEOMETRY_AUTHORITY.json').read_text())
dressing = json.loads((ROOT / 'production/rooms/bookshop/design/bookstore-v3-dressing-manifest.json').read_text())
micro = json.loads((ROOT / 'production/rooms/deddrop-hq/design/hq-v2-microdetail-manifest.json').read_text())
authoring = json.loads((BASE / 'authoring-receipt.json').read_text())
receipt = json.loads((REVIEW / 'render-receipt-all.json').read_text())
renders = [r for r in receipt if r.get('nativeSha256') == expected and r.get('width') == 400 and r.get('samples') == 4]
assert len(renders) >= 36
for r in renders:
    p = ROOT / r['file']
    assert p.is_file() and sha(p) == r['sha256']

view_specs = [
 ('Bookstore / exterior approach', 'street-arrival', 'Candidate render of the street and storefront approach'),
 ('Bookstore / facade', 'storefront', 'Candidate storefront camera, if present in the sealed render set'),
 ('Bookstore / entry overview', 'BOOK-corner-1', 'Interior corner view'),
 ('Bookstore / ceiling and lighting', 'BOOK-ceiling-oblique-1', 'Ceiling and lighting view'),
 ('Bookstore / cashier', 'bookstore-cashier', 'Cashier detail'),
 ('Bookstore / reading area', 'bookstore-reading', 'Reading and seating detail'),
 ('Secret entrance / concealed passage', 'V3-bookstore-right-secret-passage', 'Hidden shelf approach and opening context'),
 ('Secret shelf / mechanism', 'shelf-high', 'Isolated high tier GLB; see native sweep report for +2.15m static samples'),
 ('Stair / lower flight', 'stair-lower', 'Lower stair view'),
 ('Stair / upper landing', 'V3-stair-upper-landing', 'Upper landing view; see additional stair detail views in the render index'),
 ('HQ / arrival', 'hq-arrival', 'HQ arrival, server side orientation'),
 ('HQ / rack close-up', 'rack-close', 'Six rack role accents detail'),
 ('HQ / command core', 'command-close', 'Command core close-up'),
]
def image_for(key):
    found = next((x for x in renders if x['camera'] == key), None)
    if found: return ('../renders/' + Path(found['file']).name, found)
    glb = next((x for x in json.loads((REVIEW/'glb-receipt.json').read_text()) if x.get('nativeSha256') == expected and x['asset'] == key and x['tier'] == 'high'), None)
    if glb: return ('../glb/' + Path(glb['file']).name, glb)
    return (None, None)

cards=[]
for title,key,caption in view_specs:
    uri, meta=image_for(key)
    if not uri: continue
    ext=Path(uri).suffix.lower()
    preview=(f'<img loading="lazy" src="{html.escape(uri)}" alt="{html.escape(title)}">' if ext=='.png' else f'<div class="model">GLB · {html.escape(key)}<br>Download or open in Blender</div>')
    cards.append(f'<article><a href="{html.escape(uri)}" target="_blank">{preview}</a><h3>{html.escape(title)}</h3><p>{html.escape(caption)}</p><small>{html.escape(str(meta.get("sha256","")))}</small></article>')

zone_rows=[]
groups=authoring.get('groups', {})
book_groups={k:v for k,v in groups.items() if k.startswith('BD-')}
hq_groups={k:v for k,v in groups.items() if k.startswith('HQ-D-')}
for zone in range(1,17):
    zid=f'HQ-{zone:02d}'
    gs=[(k,v) for k,v in hq_groups.items() if v.get('zone')==zid]
    cam=next((r for r in renders if r['camera']==f'{zid}-detail'),None)
    zone_rows.append({'area':zid,'groupCount':len(gs),'groups':[{'id':k,'name':v.get('name'),'status':v.get('status'),'nativeObjects':v.get('objects',[])} for k,v in gs], 'zoneRender':('../renders/'+Path(cam['file']).name) if cam else None,'visualStatus':'ZONE_RENDER_AVAILABLE_GROUP_CLOSEUPS_NOT_INDEPENDENTLY_CONFIRMED' if cam else 'NO_MATCHING_ZONE_RENDER','candidateSha256':expected})

book_rows=[{'id':k,'name':v.get('name'),'status':v.get('status'),'nativeObjects':v.get('objects',[]),'visualStatus':'PARTIAL_AREA_VIEWS_ONLY_NOT_GROUP_BY_GROUP_CONFIRMED'} for k,v in sorted(book_groups.items())]
matrix={'schema':'deddrop.m4.owner-review-coverage.v1','candidateSha256':expected,'areaSequence':['Bookstore exterior','Bookstore interior','Secret entrance and shelf','Staircase','HQ entrance and overview']+[f'HQ-{i:02d}' for i in range(1,17)],'bookstore':{'expectedDesignGroups':50,'cataloguedGroups':len(book_rows),'groups':book_rows,'visualStatus':'PARTIAL; overall/cashier/reading/ceiling/exterior renders exist; not all 50 groups have dedicated closeups'},'hq':{'expectedZones':16,'zones':zone_rows,'expectedMicrodetailGroups':188,'cataloguedGroups':len(hq_groups),'status':'PER_ZONE_RENDER_COVERAGE; individual microdetail artistic review remains owner work'},'staircase':{'sourceElements':208,'flights':2,'risersPerFlight':15,'nominalLaneM':1.8,'visualStatus':'PARTIAL_MULTIPLE_VIEWS; available views indexed below'},'shelf':{'travelM':2.15,'nativeSweepReport':'../dynamic-shelf-validation-20261117.json','liveRuntimeAnimation':'NOT_TESTED'},'renders':[{'camera':r['camera'],'file':'../renders/'+Path(r['file']).name,'sha256':r['sha256'],'candidateSha256':r['nativeSha256']} for r in renders],'formGate':'PENDING_OWNER_REVIEW_NOT_PASS'}
(OUT/'coverage-matrix.json').write_text(json.dumps(matrix,indent=2)+'\n',encoding='utf-8')

form_matrix={
 'schema':'deddrop.m4.form-gate-owner-review.v1',
 'candidateSha256':expected,
 'requirements':[
  {'requirement':'Candidate identity and provenance','evidence':'../refined-candidate-manifest-20261117.json','status':'PASS_EVIDENCE_HASH_BOUND'},
  {'requirement':'283 protected source objects','evidence':'../refined-visual-candidate-verification.json','status':'PASS_NATIVE_CHECK'},
  {'requirement':'Duplicate refinement 34 to 0','evidence':'../refined-visual-candidate-verification.json','status':'PASS_NATIVE_CHECK'},
  {'requirement':'208 stair elements, 5 openings, +2.15m shelf','evidence':'../native-audit.json and ../dynamic-shelf-validation-20261117.json','status':'PASS_SCOPED_NATIVE_ONLY'},
  {'requirement':'9 PBR maps and original logo','evidence':'../refined-static-form-audit-20261117.json and ../native-audit.json','status':'PASS_STATIC_HASH_CHECK'},
  {'requirement':'36 native render receipts','evidence':'../render-receipt-all.json','status':'PASS_36_BASE_VIEWS_PLUS_2_EXTERIOR_VIEWS'},
  {'requirement':'15 GLB export tiers and Blender roundtrip','evidence':'../glb-receipt.json and ../glb-roundtrip.json','status':'PASS_BLENDER_STATIC_ROUNDTRIP'},
  {'requirement':'16 HQ zone visual review','evidence':'coverage-matrix.json','status':'EVIDENCE_AVAILABLE_OWNER_ART_REVIEW_PENDING'},
  {'requirement':'50 bookstore dressing visual review','evidence':'coverage-matrix.json','status':'PARTIAL_AREA_VIEWS_DEDICATED_GROUP_CLOSEUPS_MISSING'},
  {'requirement':'188 HQ microdetail artistic review','evidence':'coverage-matrix.json','status':'CATALOGUED_ZONE_VIEWS_ONLY_INDIVIDUAL_CLOSEUPS_INCOMPLETE'},
  {'requirement':'WebGL loading of refined M4 assets','evidence':'none','status':'BLOCKED_BROWSER_UNAVAILABLE_AND_RUNTIME_DOES_NOT_ADMIT_CANDIDATE'},
  {'requirement':'Live Rapier shelf and player route','evidence':'../dynamic-shelf-validation-20261117.json','status':'NOT_TESTED_LIVE_RUNTIME'},
  {'requirement':'Human artistic / form acceptance','evidence':'owner decision required','status':'PENDING_OWNER'},
 ],
 'knownIssues':['Playwright browser executable unavailable; CDN download failed DNS resolution.','Existing runtime scene remains source-authored and does not consume the refined GLBs.','Physics production chunk is approximately 2.24 MB minified; build warns over 500 kB.','npm ci reports 9 moderate audit advisories; no automatic dependency changes made.'],
 'decision':'OWNER_REVIEW_REQUESTED_FORM_GATE_NOT_PASSED'
}
(OUT/'form-gate-evidence-matrix.json').write_text(json.dumps(form_matrix,indent=2)+'\n',encoding='utf-8')

render_cards=[]
for r in renders:
    fname=Path(r['file']).name
    render_cards.append(f'<article><a href="../renders/{html.escape(fname)}" target="_blank"><img loading="lazy" src="../renders/{html.escape(fname)}" alt="{html.escape(r["camera"])}"></a><h3>{html.escape(r["camera"])}</h3><small>400px · Cycles CPU · 4 samples · SHA {r["sha256"][:16]}…</small></article>')
groups_html=''.join(f'<details><summary>{html.escape(z["area"])} — {z["groupCount"]} groups · {html.escape(z["visualStatus"])}</summary><ul>'+''.join(f'<li>{html.escape(g["id"])} — {html.escape(str(g["name"]))} ({html.escape(str(g["status"]))})</li>' for g in z['groups'])+'</ul></details>' for z in zone_rows)
book_html=''.join(f'<details><summary>{html.escape(g["id"])} — {html.escape(str(g["name"]))} · {html.escape(str(g["status"]))}</summary><p>{html.escape("; ".join(g["nativeObjects"] if isinstance(g["nativeObjects"],list) else [str(g["nativeObjects"])]))}</p></details>' for g in book_rows)
page=f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>DED DROP M4 — OWNER REVIEW CANDIDATE</title><style>body{{margin:0;background:#111719;color:#e6e0d2;font:16px/1.5 system-ui}}header{{padding:2rem;background:#1b2929;position:sticky;top:0;z-index:2}}h1{{margin:.2rem 0}}nav a{{color:#d6bc81;margin-right:1rem}}main{{max-width:1400px;margin:auto;padding:1rem}}section{{padding:1rem 0;border-bottom:1px solid #394343}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:1rem}}article{{background:#20292a;padding:.7rem;border-radius:8px;overflow-wrap:anywhere}}img{{width:100%;height:210px;object-fit:contain;background:#090c0d}}small{{color:#9faaa7}}.model{{height:210px;display:grid;place-content:center;background:#090c0d;text-align:center}}summary{{cursor:pointer}}.badge{{color:#ffdc84}}</style><header><div class="badge">DED DROP M4 — OWNER REVIEW CANDIDATE</div><h1>Visual review gallery</h1><div>Candidate SHA-256: {expected} · Form Gate pending</div><nav><a href="#walkthrough">Walkthrough</a><a href="#renders">36 native views</a><a href="#hq">16 HQ zones</a><a href="#bookstore">50 bookstore groups</a><a href="../refined-candidate-manifest-20261117.json">Technical manifest</a></nav></header><main><section id="walkthrough"><h2>Walkthrough highlights</h2><div class="grid">{''.join(cards)}</div><p>Review preview only. GLBs and Blender source are not admitted to production runtime. Live player traversal of this candidate has not been tested.</p></section><section id="renders"><h2>Native render index · {len(render_cards)} views</h2><div class="grid">{''.join(render_cards)}</div></section><section id="hq"><h2>HQ coverage · {len(zone_rows)} zones / {len(hq_groups)} catalogued groups</h2><p>Each zone render is available; individual detail closeups and artistic acceptance remain pending review.</p>{groups_html}</section><section id="bookstore"><h2>Bookstore dressing · {len(book_rows)} catalogued groups</h2><p>50 groups are traceable to the design manifest. Current images provide partial area coverage, not a dedicated closeup for each group.</p>{book_html}</section><section><h2>Reports and source</h2><ul><li><a href="../refined-candidate-manifest-20261117.json">Candidate SHA, native regression and GLB manifest</a></li><li><a href="../dynamic-shelf-validation-20261117.json">Native shelf sweep (+2.15m), not live Rapier</a></li><li><a href="../native-audit.json">Native parity and opening audit</a></li><li><a href="../glb-roundtrip.json">GLB roundtrip report</a></li><li><a href="../../../deddrop-M4-high-fidelity-review-refined-20261117.blend">Open refined Blender candidate</a></li></ul></section></main></html>'''
(OUT/'index.html').write_text(page,encoding='utf-8')

readme=f'''# DED DROP M4 — OWNER REVIEW CANDIDATE\n\nCandidate SHA-256: `{expected}`\n\nOpen `index.html` in a browser or serve this repository directory with a local static server. The gallery links to verified renders and review GLBs. The `.blend` file is linked from the gallery and can be opened in Blender 4.5.14 LTS.\n\nThis is visual review material. It is not production runtime admission or Form Gate approval. WebGL live integration and player traversal of this candidate remain unverified.\n'''
(OUT/'README.md').write_text(readme,encoding='utf-8')
(OUT/'OWNER_REVIEW_INDEX.md').write_text(f'''# Owner review index\n\n1. Bookstore street approach, then BOOK corners and ceiling views.\n2. Interior cashier and reading area.\n3. Secret entrance: V3 secret-passage view, shelf High GLB, native sweep report.\n4. Staircase: lower flight and upper landing renders; stair GLB tiers.\n5. HQ: arrival, corners, ceiling, command/rack closeups, then HQ-01 through HQ-16 renders.\n6. Expand the 50 bookstore design groups and 188 HQ microdetail groups in the coverage matrix. Cataloguing is traceability, not proof every group has an isolated closeup.\n7. Review `form-gate-evidence-matrix.json` for missing evidence and owner decisions.\n\nCandidate: `{expected}`. All indexed native views are 400px Cycles CPU/4 samples and match the candidate SHA. Owner artistic review is pending.\n''',encoding='utf-8')

files=[]
for p in sorted(OUT.rglob('*')):
    if p.is_file() and p.name!='sha256-manifest.json': files.append({'file':p.relative_to(OUT).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
(OUT/'sha256-manifest.json').write_text(json.dumps({'candidateSha256':expected,'files':files},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'output':str(OUT),'candidate':expected,'renderCount':len(renders),'hqZones':len(zone_rows),'hqGroups':len(hq_groups),'bookstoreGroups':len(book_rows),'gallery':str(OUT/'index.html')},indent=2))
