"""Editable, owner-approved DedDrop M2 *paired room* BLOCKOUT; NOT final Form/Runtime.

Requires Blender 4.5.x only for actual authoring, in the user's Work environment:
  python scripts/blender/m2_two_rooms_blockout.py --repo-root . --preflight-only
  blender -b -t 4 --python scripts/blender/m2_two_rooms_blockout.py -- \
      --repo-root . --export-glb --render

Reads the approved Bookstore V3 / HQ V2 layouts directly. Generates a .blend and an
optional full-scene candidate GLB plus review images. Does NOT touch gameplay or
claim performance, door-swing safety, character rig or final-detail readiness.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

# Blender --python does not universally put its script directory on sys.path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import m4_blender_review as shell

APPROVALS = ("DEC-020", "DEC-021")
LOGO_SHA = shell.LOGO_SHA
LEGACY_PREFIXES = (
    "shop.bookcase.", "shop.table.", "shop.cashier",
    "hq.desk.", "hq.server.", "hq.command",
)

def load_sources(root: Path):
    book = json.loads((root / "production/rooms/bookshop/design/bookstore-v3-layout-proposal.json").read_text())
    hq = json.loads((root / "production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json").read_text())
    dressing = json.loads((root / "production/rooms/bookshop/design/bookstore-v3-dressing-manifest.json").read_text())
    micro = json.loads((root / "production/rooms/deddrop-hq/design/hq-v2-microdetail-manifest.json").read_text())
    if "OWNER_APPROVED" not in book["status"] or "OWNER_APPROVED" not in hq["status"]:
        raise ValueError("Both latest M2 designs must have explicit owner approval")
    assert len(book["fixtures"]) == 20 and len(hq["fixtures"]) == 29, "Unexpected fixture counts"
    assert len(dressing["designGroups"]) == 50 and len(micro["groups"]) == 188
    assert len({f["id"] for f in book["fixtures"]}) == 20
    assert len({f["id"] for f in hq["fixtures"]}) == 29
    assert all(g["approval"] == "OWNER_APPROVED_M2_DESIGN_TARGET" for g in dressing["designGroups"])
    door = hq["conceptChanges"]["newInternalServerDoor"]
    assert door["status"].startswith("OWNER_APPROVED")
    assert math.isclose(door["nominalClearWidthM"], door["z"][1] - door["z"][0], abs_tol=1e-8)
    assert math.isclose(door["nominalClearWidthM"], 1.3, abs_tol=1e-8)
    assert math.isclose(door["x"], 6.25)
    return book, hq, dressing, micro

def overlap(cx, cz, sx, sz, xbounds, zbounds, tol=0.0001):
    return (cx - sx / 2 < xbounds[1] - tol and cx + sx / 2 > xbounds[0] + tol
            and cz - sz / 2 < zbounds[1] - tol and cz + sz / 2 > zbounds[0] + tol)

def preflight(root, book, hq, dressing, micro, source_receipt):
    collisions = []
    for zone in book["zones"]:
        if zone["kind"] not in ("keep-clear", "dynamic-exclusion"):
            continue
        for fixture in book["fixtures"]:
            if fixture["collision"] and overlap(*fixture["center"], *fixture["footprint"], zone["bounds"]["x"], zone["bounds"]["z"]):
                collisions.append(f"bookstore:{zone['id']}:{fixture['id']}")
    for zone in hq["protectedBands"]:
        if zone["kind"] not in ("main-circulation", "landing"):
            continue
        for fixture in hq["fixtures"]:
            if fixture["id"] != "LOGO-01" and overlap(*fixture["centerXZ"], *fixture["footprintM"], zone["x"], zone["z"]):
                collisions.append(f"hq:{zone['id']}:{fixture['id']}")
    assert not collisions, f"Approved fixture placement intrudes into protected corridor: {collisions}"
    logo = root / "public/assets/brand/deddrop/deddrop-logo-original.jpeg"
    logo_sha = hashlib.sha256(logo.read_bytes()).hexdigest()
    assert logo_sha == LOGO_SHA, "Brand source changed; abort before geometry"
    assert source_receipt["sourceGeometrySha256"], "Missing architectural baseline"
    assert len(source_receipt["apertures"]) == 5, "Lost an existing opening"
    return {
        "status": "M2_PAIRED_ROOM_BLOCKOUT_SOURCE_PREFLIGHT_NOT_BLENDER_EXECUTION",
        "ownerDecisions": list(APPROVALS),
        "bookstore": {"anchors":20, "detailFamiliesApprovedAsDesign":50, "footprintMeters":[12,18]},
        "hq": {"anchors":29, "detailGroupsApprovedAsDesign":188,
               "zones":16, "footprintMeters":[22,19], "floorY":-5.2},
        "door": {"positionWestWallX":6.25, "zOpening": [13.15,14.45],
                 "clearWidthM":1.3, "openBlockoutGap":True, "swingVerified":False},
        "protectedBandIntrusions":collisions,
        "existingArchitectureOpenings":5,
        "originalLogoSHA256Verified":logo_sha,
        "formGate":"PENDING", "runtimeGate":"PENDING",
        "ownerBlockoutReview":"PENDING",
        "nativeSceneGenerated":False,
        "note":"Static checks do not certify visual occlusion, traversability or Blender export."}

def blender_build(root, out, book, hq, receipt, base_boxes, base_openings, base_sha, render, export_glb):
    import bpy
    from mathutils import Vector

    out.mkdir(parents=True,exist_ok=True)
    candidate = shell.preflight(base_boxes, base_openings, base_sha)
    shell.build_blender(root, out, base_boxes, base_openings, candidate, False)
    scene = bpy.context.scene
    removed = []
    for obj in list(bpy.data.objects):
        if obj.name.startswith(LEGACY_PREFIXES):
            removed.append(obj.name)
            bpy.data.objects.remove(obj, do_unlink=True)
    receipt["historicalPlaceholderMeshesReplaced"] = removed
    assert removed, "Expected prototype furniture placeholders before replacement"
    collections = {name:bpy.data.collections[name] for name in ("bookshop","hq")}
    def material(name, color, metallic=0.0, alpha=1.0):
        existing=bpy.data.materials.get(name)
        if existing is not None:
            return existing
        mat=bpy.data.materials.new(name)
        mat.use_nodes=True
        shader=mat.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Base Color"].default_value=(*color,1)
        shader.inputs["Metallic"].default_value=metallic
        shader.inputs["Roughness"].default_value=0.68
        shader.inputs["Alpha"].default_value=alpha
        if alpha < 1.0: mat.surface_render_method="DITHERED"
        return mat

    finishes = {
        "bookshop.wood": material("M2_BOOKSHOP_WARM_WOOD",(.32,.21,.13)),
        "bookshop.green": material("M2_BOOKSHOP_READING_TEXTILE",(.16,.27,.23)),
        "bookshop.feature": material("M2_BOOKSHOP_DISPLAY",(.48,.35,.18)),
        "bookshop.archive": material("M2_BOOKSHOP_ARCHIVE",(.28,.28,.27),.25),
        "bookshop.mat": material("M2_BOOKSHOP_MAT",(.29,.27,.20)),
        "hq.steel": material("M2_HQ_DARK_STEEL",(.14,.18,.22),.28),
        "hq.utility": material("M2_HQ_UTILITY",(.27,.32,.34),.08),
        "hq.lounge": material("M2_HQ_LOUNGE",(.35,.27,.23)),
        "hq.glass": material("M2_HQ_APPROVED_GLASS",(.40,.70,.77),.07,.22),
        "hq.graphic": material("M2_HQ_BOARD",(.22,.31,.36)),
    }

    def cube(name, x, world_y, z, width, height, depth, finish, zone, collision,
             source_id=None):
        values=[x,world_y,z,width,height,depth]
        assert all(math.isfinite(v) for v in values) and min(width,height,depth)>0, name
        bpy.ops.mesh.primitive_cube_add(size=1,location=shell.xyz([x,world_y,z]))
        obj=bpy.context.object
        obj.name=name
        obj.dimensions=(width,depth,height)
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        for owner in list(obj.users_collection):
            owner.objects.unlink(obj)
        collections[zone].objects.link(obj)
        obj.data.materials.append(finishes[finish])
        obj["owner_approved_m2"] = True
        obj["blockout_only_not_finished_asset"] = True
        obj["collision_source"]=bool(collision)
        if source_id:
            obj["source_fixture_id"]=source_id
        return obj

    for fixture in book["fixtures"]:
        x,z=fixture["center"]
        width,depth=fixture["footprint"]
        h=fixture["height"]
        finish=("bookshop.mat" if fixture["category"]=="entry" else
                "bookshop.green" if fixture["category"]=="reading" else
                "bookshop.feature" if fixture["category"]=="window-display" else
                "bookshop.archive" if fixture["category"]=="archive" else
                "bookshop.wood")
        cube("bookstore.v3."+fixture["id"],x,h/2,z,width,h,depth,finish,"bookshop",
             fixture["collision"],fixture["id"])
    count_hq=0
    for fixture in hq["fixtures"]:
        if fixture["id"]=="LOGO-01":
            continue  # The base scene already contains the preserved ORIGINAL full-logo plane.
        x,z=fixture["centerXZ"]
        width,depth=fixture["footprintM"]
        h=fixture["proposedHeightM"]
        finish=("hq.lounge" if fixture["id"].startswith("LOU-") else
                "hq.utility" if fixture["id"].startswith(("PAN-","STO-","UPS-","MEP-")) else
                "hq.graphic" if fixture["id"] in ("CMD-04","LORE-01") else
                "hq.steel")
        cube("hq.v2."+fixture["id"],x,-5.2+h/2,z,width,h,depth,finish,"hq",
             fixture["id"] not in ("CMD-04","LORE-01"),fixture["id"])
        count_hq+=1
    assert count_hq==28
    door=hq["conceptChanges"]["newInternalServerDoor"]
    west_x=float(door["x"])
    zlo,zhi=door["z"]
    for name,low,high in [("west.before-door",6.5,zlo),("west.after-door",zhi,14.6)]:
        cube("hq.v2.server.glass."+name,west_x,-3,(low+high)/2,
             .08,4.4,high-low,"hq.glass","hq",True)
    cube("hq.v2.server.glass.door-header",west_x,-1.8,(zlo+zhi)/2,
         .08,2,1.3,"hq.glass","hq",True)
    for name,z in [("south",6.5),("north",14.6)]:
        cube("hq.v2.server.glass."+name,(6.25+10.75)/2,-3,z,
             10.75-6.25,4.4,.08,"hq.glass","hq",True)
    cube("hq.v2.server.door-open-leaf.visual-only",6.36,-4,12.48,
         .045,2.4,1.27,"hq.steel","hq",False)

    # Source truth ensures the logo's whole frame; do not create a replacement mock logo.
    assert bpy.data.objects.get("hq.identity_wall.ORIGINAL_LOGO") is not None
    native=out/"deddrop-M2-PAIR-BLOCKOUT.blend"
    def camera(name, eye, target, ortho=None):
        camdata=bpy.data.cameras.new(name)
        obj=bpy.data.objects.new(name,camdata)
        scene.collection.objects.link(obj)
        obj.location=shell.xyz(eye)
        obj.rotation_euler=(Vector(shell.xyz(target))-obj.location).to_track_quat("-Z","Y").to_euler()
        if ortho is not None:
            camdata.type="ORTHO"
            camdata.ortho_scale=ortho
        else:
            camdata.lens=24
        return obj
    cameras=[
        camera("M2-bookstore-reading-from-entry",(0,2.45,0.85),(-3.85,1,3.9)),
        camera("M2-bookstore-rare-shelf",(0.9,2.2,13.2),(4.55,1.35,17.48)),
        camera("M2-HQ-server-door",(3.8,-2.6,13),(7.9,-3.65,13.8)),
        camera("M2-HQ-command-center",(1.3,-2.4,10),(-3.1,-4.1,9.2)),
    ]
    scene.camera=cameras[0]
    bpy.ops.wm.save_as_mainfile(filepath=str(native))
    intermediate=out/"deddrop-M4-CANDIDATE.blend"
    if intermediate.is_file():
        intermediate.unlink()
    receipt["nativeSceneGenerated"]=native.is_file()
    receipt["status"]="M2_PAIRED_ROOM_BLENDER_BLOCKOUT_GENERATED_UNREVIEWED_FORM_RUNTIME_PENDING"
    receipt["nativeBlendPath"]=str(native.relative_to(root))
    receipt["blenderVersionObserved"]=bpy.app.version_string
    receipt["nativeFixtureMeshes"]={"bookstore":20,"hq":28,"logoPreservedSeparate":True}
    receipt["glazedServerDoorVoidM"]=1.3
    receipt["renderFiles"]=[]
    if export_glb:
        path=out/"deddrop-M2-PAIR-BLOCKOUT-REVIEW.glb"
        bpy.ops.export_scene.gltf(filepath=str(path),export_format="GLB",
                                  export_cameras=False,export_lights=False)
        assert path.is_file() and path.stat().st_size>1000
        receipt["candidateSceneGlbPath"]=str(path.relative_to(root))
        receipt["glbNotAValidatedRuntimeReplacement"]=True
    if render:
        original_cameras=["street-arrival","bookshop-interior","stair-return","hq-arrival","bookshop-floor-plan","hq-floor-plan"]
        views=[bpy.data.objects[name] for name in original_cameras]+cameras
        (out/"renders").mkdir(exist_ok=True)
        for view in views:
            scene.camera=view
            file=out/"renders"/(view.name+".png")
            scene.render.filepath=str(file)
            bpy.ops.render.render(write_still=True)
            receipt["renderFiles"].append(str(file.relative_to(root)))
    return receipt

def main():
    argv=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]
    parser=argparse.ArgumentParser()
    parser.add_argument("--repo-root",type=Path,default=Path.cwd())
    parser.add_argument("--out-dir",type=Path,default=Path("production/generated/m2-pair"))
    parser.add_argument("--preflight-only",action="store_true")
    parser.add_argument("--render",action="store_true")
    parser.add_argument("--export-glb",action="store_true")
    args=parser.parse_args(argv)
    root=args.repo_root.resolve()
    dest=(args.out_dir if args.out_dir.is_absolute() else root/args.out_dir).resolve()
    assert root in dest.parents, "Prevent writes outside the repository"
    book,hq,dressing,micro=load_sources(root)
    boxes, openings, source_sha=shell.read_design(root)
    source_receipt=shell.preflight(boxes,openings,source_sha)
    receipt=preflight(root,book,hq,dressing,micro,source_receipt)
    if not args.preflight_only:
        receipt=blender_build(root,dest,book,hq,receipt,boxes,openings,
                              source_sha,args.render,args.export_glb)
    dest.mkdir(parents=True,exist_ok=True)
    file=dest/"m2-two-rooms-blockout-receipt.json"
    file.write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"receipt":str(file),"status":receipt["status"],
                      "nativeSceneGenerated":receipt["nativeSceneGenerated"]},sort_keys=True))

if __name__=="__main__":
    main()
