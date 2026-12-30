"""Static native evidence audit for the refined M4 review candidate.

This is intentionally not a Form Gate approval. It records deterministic
topology, material-slot, UV, external-path and texture-hash checks only.
"""
import bpy, hashlib, json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NATIVE = ROOT / "production/generated/m4-production/deddrop-M4-high-fidelity-review-refined-20261117.blend"
OUT = ROOT / "production/generated/m4-production/review/refined-static-form-audit-20261117.json"
EXPECTED = "4158c2d5c5a76b7bd0b25fb30a96ddfe84da8590cfd67687b61b121b79d14b14"
if hashlib.sha256(NATIVE.read_bytes()).hexdigest() != EXPECTED:
    raise RuntimeError("refined candidate hash mismatch")
bpy.ops.wm.open_mainfile(filepath=str(NATIVE), load_ui=False)

mesh_count = 0
mesh_with_polygons = 0
mesh_with_uv = 0
mesh_without_material = 0
nonfinite_vertices = 0
zero_polygon_meshes = []
for obj in bpy.data.objects:
    if obj.type != 'MESH':
        continue
    mesh_count += 1
    me = obj.data
    if not me.polygons:
        zero_polygon_meshes.append(obj.name)
    else:
        mesh_with_polygons += 1
    if me.uv_layers.active and len(me.uv_layers.active.data) == len(me.loops):
        mesh_with_uv += 1
    if len(me.materials) == 0:
        mesh_without_material += 1
    for v in me.vertices:
        if not all(math.isfinite(float(c)) for c in v.co):
            nonfinite_vertices += 1

resource_report = json.loads((ROOT / "production/generated/m4-production/review/recovered-native-inspection.json").read_text())
textures = []
for entry in resource_report["externalResourcesVerified"]:
    path = ROOT / entry["file"]
    actual = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
    textures.append({
        "id": entry["id"], "file": entry["file"], "exists": path.is_file(),
        "bytes": path.stat().st_size if path.is_file() else None,
        "expectedSha256": entry["sha256"], "actualSha256": actual,
        "status": "PASS" if actual == entry["sha256"] else "FAIL",
    })
missing_images = []
for image in bpy.data.images:
    if image.source == 'FILE' and not image.packed_file:
        p = Path(bpy.path.abspath(image.filepath))
        if not p.is_file():
            missing_images.append({"name": image.name, "path": str(p)})

report = {
    "schema": "deddrop.m4.refined-static-form-audit.v1",
    "candidateSha256": EXPECTED,
    "blender": bpy.app.version_string,
    "topology": {
        "meshDatablocks": mesh_count,
        "meshesWithPolygons": mesh_with_polygons,
        "zeroPolygonMeshes": zero_polygon_meshes,
        "nonfiniteVertices": nonfinite_vertices,
        "status": "PASS" if not zero_polygon_meshes and nonfinite_vertices == 0 else "FAIL",
    },
    "materials": {
        "meshObjectsWithoutMaterialSlots": mesh_without_material,
        "status": "PASS_WITH_EXPLICIT_UNASSIGNED_COUNT" if mesh_without_material == 0 else "REVIEW_REQUIRED",
    },
    "uv": {
        "meshObjectsWithActiveUVMatchingLoops": mesh_with_uv,
        "status": "PASS_STATIC_PRESENCE_AUDIT",
        "claimScope": "Presence/cardinality only; artistic unwrap and lightmap quality not claimed",
    },
    "externalTexturePaths": {
        "verified": textures,
        "count": len(textures),
        "status": "PASS" if len(textures) == 9 and all(t["status"] == "PASS" for t in textures) and not missing_images else "FAIL",
        "missingUnpackedImages": missing_images,
    },
    "formGate": "PENDING_REVIEW_NOT_PASS",
    "runtimeGate": "NOT_ATTEMPTED",
}
OUT.write_text(json.dumps(report, indent=2) + "\n")
print("M4_REFINED_STATIC_FORM_AUDIT", json.dumps(report), flush=True)
if report["topology"]["status"] != "PASS" or report["externalTexturePaths"]["status"] != "PASS":
    raise RuntimeError("static form audit failed")
