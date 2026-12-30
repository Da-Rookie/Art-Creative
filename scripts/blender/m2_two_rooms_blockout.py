"""DedDrop connected Bookstore V3 + Stair V3 + HQ V2 Blender blockout.

Uses LIVE exported runtime geometry, NOT historical M2 room-layout.json
or an old staircase preflight snapshot. Blender is required only for authoring.
Install JS deps first: npm ci
Preflight:
  python scripts/blender/m2_two_rooms_blockout.py --repo-root . --preflight-only
Native scene:
  blender -b -t 4 --python-exit-code 1 --python scripts/blender/m2_two_rooms_blockout.py -- --repo-root . --export-glb --render
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parent))
import m4_blender_review as shell

LOGO_SHA=shell.LOGO_SHA

def load_sources(root):
    paths=(
        "production/rooms/bookshop/design/bookstore-v3-layout-proposal.json",
        "production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json",
        "production/rooms/bookshop/design/bookstore-v3-dressing-manifest.json",
        "production/rooms/deddrop-hq/design/hq-v2-microdetail-manifest.json")
    book,hq,dressing,micro=(json.loads((root/p).read_text()) for p in paths)
    assert "OWNER_APPROVED" in book["status"] and "HQ_V2" in hq["status"]
    assert len(book["fixtures"])==20 and len(hq["fixtures"])==29
    assert len(dressing["designGroups"])==50 and len(micro["groups"])==188
    assert book["approvedShell"]["secretDoorX"]==-4.55
    assert hq["architecturalBaseline"]["existingArrivalOpeningX"]==-2.45
    assert math.isclose(hq["conceptChanges"]["newInternalServerDoor"]["nominalClearWidthM"],1.3)
    return book,hq,dressing,micro

def read_runtime(root):
    # Export the CURRENT worldBoxes/door openings with the project's pinned tsx.
    result=subprocess.run(
        ["node","--import","tsx","scripts/export-connected-blockout.mts"],
        cwd=str(root),capture_output=True,text=True)
    if result.returncode:
        raise RuntimeError("Connected runtime export failed; run npm ci first.\n"+
                           result.stdout+"\n"+result.stderr)
    path=root/"production/generated/m2-pair/connected-world-source-v3.json"
    data=json.loads(path.read_text())
    assert data["schema"]=="deddrop.m2.connected-world-source.v3"
    actual=hashlib.sha256((root/data["sourcePath"]).read_bytes()).hexdigest()
    assert actual==data["sourceGeometrySha256"], "Exported world source is stale"
    assert data["logoSha256"]==LOGO_SHA
    return data

def overlap(cx,cz,sx,sz,xb,zb,margin=0.0001):
    return cx-sx/2<xb[1]-margin and cx+sx/2>xb[0]+margin and cz-sz/2<zb[1]-margin and cz+sz/2>zb[0]+margin

def preflight(root,book,hq,dressing,micro,current):
    v3=current["boxes"]
    ids=[box["id"] for box in v3]
    assert len(ids)==len(set(ids)), "Duplicate visual/collider boxes"
    assert len(current["openings"])==5
    assert all(all(math.isfinite(n) for n in box["position"]+box["size"]) and all(v>0 for v in box["size"]) for box in v3)
    lookup={box["id"]:box for box in v3}
    for f in book["fixtures"]:
        b=lookup["bookstore.v3."+f["id"]]
        assert math.isclose(b["position"][0],f["center"][0]) and math.isclose(b["position"][2],f["center"][1])
    for f in hq["fixtures"]:
        if f["id"]=="LOGO-01":continue # separate immutable source image
        b=lookup["hq.v2."+f["id"]]
        assert math.isclose(b["position"][0],f["centerXZ"][0]) and math.isclose(b["position"][2],f["centerXZ"][1])
    assert lookup["bookstore.v3.CASH-01"]["position"][0]>0
    assert lookup["bookstore.v3.READ-01"]["position"][0]>0
    assert lookup["hq.v2.SRV-01"]["position"][0]>0
    openings={x["id"]:x for x in current["openings"]}
    assert openings["OP-SEC-01"]["centerMeters"][0]==-4.55
    assert openings["OP-HQ-01"]["centerMeters"][0]==-2.45
    assert current["shelf"]["closed"][0]==-4.55 and current["shelf"]["travel"]==2.15
    # Patch A: actual visible wall and Rapier collider bridge the dangerous
    # unguarded volume beside the lower landing into the existing divider.
    # The outer side wall is sealed against the HQ opening's right jamb.
    infill=lookup["stair.v3.hq.transition.divider-infill-wall"]
    divider=lookup["stair.v3.shaft.divider"]
    outer=lookup["stair.v3.shaft.side.-1.45"]
    landing=lookup["stair.v3.lower.landing"]
    low_y=infill["position"][1]-infill["size"][1]/2
    high_y=infill["position"][1]+infill["size"][1]/2
    front_z=infill["position"][2]-infill["size"][2]/2
    back_z=infill["position"][2]+infill["size"][2]/2
    divider_front=divider["position"][2]-divider["size"][2]/2
    assert infill["role"]=="wall" and infill["collision"], "Patch A must be real collidable geometry"
    assert math.isclose(low_y,-5.4,abs_tol=.00001) and high_y>=0, "Lower sidewall must span lower landing to top guard"
    assert math.isclose(front_z,17.85,abs_tol=.00001) and math.isclose(back_z,divider_front,abs_tol=.00001), "Patch A wall must join HQ threshold and original divider without horizontal gap"
    assert math.isclose(infill["position"][0]-infill["size"][0]/2,-3.65,abs_tol=.00001)
    assert math.isclose(infill["position"][0]+infill["size"][0]/2,-3.35,abs_tol=.00001)
    assert math.isclose(outer["position"][0]+outer["size"][0]/2,-1.25,abs_tol=.00001), "Outer shaft wall must seal at HQ right jamb"
    assert math.isclose(landing["position"][0],-2.45,abs_tol=.00001)
    assert math.isclose(openings["OP-HQ-01"]["centerMeters"][0],-2.45)
    # Patch B: a too-long shaft roof used to pierce the storefront's rear
    # wall at world Z=17.85..18.15 (reported as flicker/glitch in mobile).
    # The roof must begin precisely BEHIND that wall, not inside the bookstore.
    secret=openings["OP-SEC-01"]
    shaft_roof=lookup["stair.v3.shaft.ceiling"]
    shop_rear_z=secret["centerMeters"][2]+secret["depthMeters"]/2
    roof_near=shaft_roof["position"][2]-shaft_roof["size"][2]/2
    roof_far=shaft_roof["position"][2]+shaft_roof["size"][2]/2
    assert math.isclose(shop_rear_z,18.15,abs_tol=.00001)
    assert roof_near-shop_rear_z>=0.039, "Roof must not be coplanar with bookstore rear wall!"
    assert math.isclose(roof_far,25.81,abs_tol=.00001), "Roof's far end must still enclose the turn landing"
    assert math.isclose(secret["centerMeters"][0],-4.55)
    assert math.isclose(secret["widthMeters"],1.6) and math.isclose(secret["heightMeters"],2.35)
    left=lookup["stair.v3.portal.bookstore.left-reveal"]
    right=lookup["stair.v3.portal.bookstore.right-reveal"]
    head=lookup["stair.v3.portal.bookstore.head-reveal"]
    for item in (left,right,head):
        assert item["role"]=="prop" and not item["collision"], "Door reveals must never block player"
        assert item["position"][2]-item["size"][2]/2>shop_rear_z, "Reveal intersects bookshop wall"
        assert item["position"][2]-item["size"][2]/2>17.83, "Reveal must not hit closed shelf"
    assert left["position"][0]+left["size"][0]/2<=-5.35
    assert right["position"][0]-right["size"][0]/2>=-3.75
    assert head["position"][1]-head["size"][1]/2>2.35, "Door header reduces 2.35m clear opening"
    # Upper portions of both shaft sides must start behind the Bookstore
    # rear wall; lower wall spans must remain in place for accepted Patch A.
    for lower_id,upper_id in (
        ("stair.v3.shaft.side.-5.55","stair.v3.shaft.side.upper.left"),
        ("stair.v3.shaft.side.-1.45","stair.v3.shaft.side.upper.right"),
    ):
        low=lookup[lower_id]
        up=lookup[upper_id]
        assert low["collision"] and up["collision"], "Structural sidewall collider missing"
        assert math.isclose(low["position"][0],up["position"][0],abs_tol=.00001)
        assert math.isclose(low["size"][0],up["size"][0],abs_tol=.00001)
        assert math.isclose(low["position"][1]+low["size"][1]/2,0,abs_tol=.00001)
        assert math.isclose(up["position"][1]-up["size"][1]/2,0,abs_tol=.00001)
        assert math.isclose(low["position"][2]-low["size"][2]/2,17.85,abs_tol=.00001), "Patch A lower side exposure removed"
        assert up["position"][2]-up["size"][2]/2-shop_rear_z>=0.039, "Upper sidewall coplanar with bookstore wall"
        assert math.isclose(up["position"][2]+up["size"][2]/2,low["position"][2]+low["size"][2]/2,abs_tol=.00001)
    # Patch D: full height central stair WALLS must meet the roof underside.
    # The open top of the old 1.10m stair guard was never a real enclosure.
    central=lookup["stair.v3.shaft.divider"]
    entrance=lookup["stair.v3.top.landing.guard"]
    roof=lookup["stair.v3.shaft.ceiling"]
    barrier=lookup["stair.v3.hq.transition.divider-infill-wall"]
    def bounds(box,idx):
        return (box["position"][idx]-box["size"][idx]/2,
                box["position"][idx]+box["size"][idx]/2)
    roof_under=bounds(roof,1)[0]
    for part in (central,entrance):
        assert part["collision"] and part["role"]=="wall" and part["surface"]=="concrete"
        assert math.isclose(bounds(part,1)[1],roof_under,abs_tol=1e-5), "Stair wall stops before actual ceiling"
    assert math.isclose(bounds(central,1)[0],-5.2,abs_tol=1e-5)
    assert math.isclose(bounds(entrance,1)[0],0,abs_tol=1e-5)
    assert math.isclose(bounds(entrance,2)[0],bounds(roof,2)[0],abs_tol=1e-5)
    assert math.isclose(bounds(entrance,2)[1],bounds(central,2)[0],abs_tol=1e-5)
    assert math.isclose(bounds(barrier,1)[1],bounds(entrance,1)[0],abs_tol=1e-5)
    assert math.isclose(bounds(barrier,2)[1],bounds(central,2)[0],abs_tol=1e-5)
    # Patch D: old shop front/rear wall boxes had coplanar 30cm end surfaces
    # in both shop sidewall corners, creating two mobile GPU z-fighting strips.
    street_front=[b for b in v3 if b["id"].startswith("shop.front.") and not b["id"].startswith("shop.front.corner-endcap.")]
    back=[b for b in v3 if b["id"].startswith("shop.rear.")]
    assert street_front and back
    sides=[lookup["shop.side.-6.15"],lookup["shop.side.6.15"]]
    for src in street_front+back:
        assert bounds(src,0)[0]>=-6.00001 and bounds(src,0)[1]<=6.00001
        for side in sides:
            if all(min(bounds(src,i)[1],bounds(side,i)[1])-
                   max(bounds(src,i)[0],bounds(side,i)[0])>1e-5 for i in range(3)):
                raise AssertionError("Facade sidewall and end wall 3D volumes overlap: "+src["id"])
    for label,side in zip(("left","right"),sides):
        cap=lookup["shop.front.corner-endcap."+label]
        assert not cap["collision"] and cap["surface"]=="green"
        assert bounds(cap,2)[1]<bounds(side,2)[0]-0.004, "Facade endcap is coplanar with side face"
        assert all(math.isclose(a,b,abs_tol=1e-5) for a,b in zip(bounds(cap,0),bounds(side,0)))
    detail=[x for x in v3 if x["id"].startswith("stair.v3.")]
    treads=[x for x in detail if ".tread." in x["id"]]
    assert len(treads)==28 and len(detail)>=180
    assert not any(x["id"].startswith(("stair.upper.","stair.lower.","shaft.","hq.desk.")) for x in v3)
    intrusions=[]
    for zone in book["zones"]:
        if zone["kind"] not in ("keep-clear","dynamic-exclusion"):continue
        for f in book["fixtures"]:
            if f["collision"] and overlap(*f["center"],*f["footprint"],zone["bounds"]["x"],zone["bounds"]["z"]):
                intrusions.append("bookstore:"+zone["id"]+":"+f["id"])
    for band in hq["protectedBands"]:
        if band["kind"] not in ("main-circulation","landing"):continue
        for f in hq["fixtures"]:
            if f["id"]!="LOGO-01" and overlap(*f["centerXZ"],*f["footprintM"],band["x"],band["z"]):
                intrusions.append("hq:"+band["id"]+":"+f["id"])
    assert not intrusions, "Approved anchor enters travel clearance: "+str(intrusions)
    aperture_receipt=shell.preflight(v3,current["openings"],current["sourceGeometrySha256"])
    assert len(aperture_receipt["apertures"])==5
    return {
       "status":"M2_CONNECTED_SOURCE_PREFLIGHT_PASS_NOT_BLENDER_OR_RUNTIME_PASS",
       "ownerDecisions":["DEC-020","DEC-021","DEC-022","DEC-023","DEC-024"],
       "liveSourceSha256":current["sourceGeometrySha256"],
       "bookstoreAnchors":20,"hqAnchors":29,"bookstoreDesignDetailGroups":50,
       "hqDesignDetailGroups":188,"stairV3Blocks":len(detail),
       "stairV3CollisionBoxes":sum(bool(x["collision"]) for x in detail),
       "patchAStairToHQWall":"BLOCKOUT_SOURCE_CONTINUITY_VERIFIED_NOT_RAPIER_PROVEN",
       "patchBBookstorePortal":"STATIC_4CM_ROOF_AND_SIDE_CLEARANCE_BROWSER_RETEST_PENDING",
       "patchDStairWallAndFacade":"STATIC_FULL_HEIGHT_AND_NO_COPLANAR_CORNERS_PENDING_NATIVE_RUNTIME_REVIEW",
       "originalLogoSHA256Verified":current["logoSha256"],
       "openings":{k:v["centerMeters"] for k,v in openings.items()},
       "protectedBandIntrusions":intrusions,
       "visibleFromArrival":{"bookstoreCashier":"LEFT","bookstoreSecret":"RIGHT","hqServers":"RIGHT"},
       "nativeSceneGenerated":False,"formGate":"PENDING","runtimeGate":"PENDING",
       "ownerBlockoutReview":"OWNER_ACCEPTED_M2_MOBILE_WALKTHROUGH_DEC_024",
       "warnings":["Owner has accepted M2 mobile browser walkthrough; independently reproduced browser/Rapier/performance QA is not claimed here",
                   "This preflight does not prove camera FOV, hinge clearance or Blender evaluated geometry"]}

def blender_build(root,out,current,receipt,render,export_glb):
    import bpy
    from mathutils import Vector
    out.mkdir(parents=True,exist_ok=True)
    shell.build_blender(root,out,current["boxes"],current["openings"],receipt,False)
    # The legacy review filename created by the shared Boolean builder is only an
    # intermediate in this same V3 run; never mistake it for an M4 final model.
    intermediary=out/"deddrop-M4-CANDIDATE.blend"
    translucent=bpy.data.materials.get("PROPOSED_glass")
    if translucent:
        shader=translucent.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Alpha"].default_value=.23
        translucent.surface_render_method="DITHERED"
    scene=bpy.context.scene
    # A sun outside the sealed basement produces black HQ review frames.
    # Neutral inspection lights are diagnostic only, never a production bake.
    for zone,floor,xs,zs,power in (
        ("HQ",-5.2,(-7,2,8),(4,10,16),160),
        ("BOOK",0,(0,),(3,9,15),180),
        ("STAIR",-2.6,(-4.5,-2.45),(21,24.8),45),
    ):
        for x in xs:
            for z in zs:
                data=bpy.data.lights.new(f"V3-review-light-{zone}-{x}-{z}","AREA")
                data.energy=power
                data.shape="DISK"
                data.size=2.0
                obj=bpy.data.objects.new(data.name,data)
                scene.collection.objects.link(obj)
                obj.location=shell.xyz((x,floor+3.3,z))
                obj["purpose"]="Neutral geometry inspection, not production lighting"
    def cam(name,eye,look):
        lens=bpy.data.cameras.new(name)
        obj=bpy.data.objects.new(name,lens)
        scene.collection.objects.link(obj)
        obj.location=shell.xyz(eye)
        obj.rotation_euler=(Vector(shell.xyz(look))-obj.location).to_track_quat("-Z","Y").to_euler()
        lens.lens=23
        return obj
    views=[
       cam("V3-bookstore-enter-see-left-cashier",(0,2.1,1),(3.6,1.0,14.5)),
       cam("V3-bookstore-right-secret-passage",(0,2.2,15.1),(-4.55,1.25,18)),
       cam("V3-stair-upper-landing",(-4.55,2.2,18.7),(-4.55,-1.1,22.0)),
       cam("V3-stair-turn-landing",(-3.5,-.6,24.95),(-2.45,-3.8,21)),
       cam("V3-HQ-arrival-servers-on-right",(-2.45,-3.4,17),(7.9,-3.7,11.2)),
       cam("V3-HQ-arrival-to-main-spine",(-2.45,-3.3,17),(2.3,-3.3,12)),
    ]
    scene.camera=views[0]
    native=out/"deddrop-M2-V3-CONNECTED-BLOCKOUT.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(native))
    if intermediary.is_file():intermediary.unlink()
    receipt["nativeSceneGenerated"]=native.is_file()
    receipt["status"]="M2_V3_CONNECTED_BLENDER_SCENE_GENERATED_M2_BROWSER_OWNER_ACCEPTED_M4_FORM_PENDING"
    receipt["blenderVersionObserved"]=bpy.app.version_string
    receipt["nativeBlendPath"]=str(native.relative_to(root))
    receipt["nativeStairV3Blocks"]=sum(obj.name.startswith("stair.v3.") for obj in bpy.data.objects)
    receipt["renderFiles"]=[]
    if export_glb:
        path=out/"deddrop-M2-V3-CONNECTED-BLOCKOUT-REVIEW.glb"
        bpy.ops.export_scene.gltf(filepath=str(path),export_format="GLB",export_cameras=False,export_lights=False)
        assert path.is_file() and path.stat().st_size>1000
        receipt["reviewGlbPath"]=str(path.relative_to(root))
        receipt["glbNotRuntimeColliderReplacement"]=True
    if render:
        (out/"renders").mkdir(exist_ok=True)
        for obj in views:
            scene.camera=obj
            image=out/"renders"/(obj.name+".png")
            scene.render.filepath=str(image)
            bpy.ops.render.render(write_still=True)
            receipt["renderFiles"].append(str(image.relative_to(root)))
    return receipt

def main():
    argv=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]
    p=argparse.ArgumentParser()
    p.add_argument("--repo-root",type=Path,default=Path.cwd())
    p.add_argument("--out-dir",type=Path,default=Path("production/generated/m2-pair"))
    p.add_argument("--preflight-only",action="store_true")
    p.add_argument("--export-glb",action="store_true")
    p.add_argument("--render",action="store_true")
    args=p.parse_args(argv)
    root=args.repo_root.resolve()
    out=(args.out_dir if args.out_dir.is_absolute() else root/args.out_dir).resolve()
    assert root in out.parents or root==out
    book,hq,dressing,micro=load_sources(root)
    current=read_runtime(root)
    receipt=preflight(root,book,hq,dressing,micro,current)
    if not args.preflight_only:
        receipt=blender_build(root,out,current,receipt,args.render,args.export_glb)
    out.mkdir(parents=True,exist_ok=True)
    target=out/"m2-two-rooms-blockout-receipt.json"
    target.write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"receipt":str(target),"nativeSceneGenerated":receipt["nativeSceneGenerated"],"status":receipt["status"]}))

if __name__=="__main__":
    main()
