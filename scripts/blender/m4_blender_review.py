"""LEGACY M2 room packet / M4 Blender composer library — historical snapshot.

Direct authoring from room-layout.json is RETIRED by DEC-023 (old stair / wrong
handedness). Use scripts/blender/m2_two_rooms_blockout.py for the active
Bookstore V3 + Stair V3 + HQ V2 geometry; it reuses build_blender() below
with the true current runtime export.

From repository root in the existing headless Work session:
blender -b -t 4 --python scripts/blender/m4_blender_review.py -- --repo-root . --render
Or preflight without bpy:
python scripts/blender/m4_blender_review.py --repo-root . --preflight-only
Do NOT flag Function/Form/Runtime gates as passed just because this script succeeds.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

ROOMS = ("bookshop", "passage", "deddrop-hq")
BOOLEAN_WALLS = ("shop.front", "shop.rear", "hq.rear")
LOGO_SHA = "b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f"
COLORS = {"stone": (.40,.42,.40), "wood": (.25,.15,.095),
          "plaster": (.57,.53,.44), "green": (.075,.25,.19),
          "concrete": (.22,.26,.28), "steel": (.09,.13,.15),
          "brass": (.47,.36,.18), "glass": (.48,.70,.68)}

def read_design(root):
    boxes, openings, source_sha = {}, {}, None
    for room in ROOMS:
        directory = root / "production" / "rooms" / room
        layout = json.loads((directory / "room-layout.json").read_text())
        schedule = json.loads((directory / "openings.json").read_text())
        assert layout["roomId"] == schedule["roomId"] == room
        assert layout["units"] == "meters" and "PROPOSED" in layout["status"]
        source_sha = source_sha or layout["sourceSha256"]
        assert source_sha == layout["sourceSha256"], "Room geometry revisions differ"
        for obj in layout["surfaces"]:
            assert len(obj["position"]) == len(obj["size"]) == 3
            assert all(math.isfinite(v) for v in obj["position"] + obj["size"])
            assert all(v > 0 for v in obj["size"])
            if obj["id"] in boxes: assert boxes[obj["id"]] == obj
            boxes[obj["id"]] = obj
        for opening in schedule["openings"]:
            if opening["id"] in openings: assert openings[opening["id"]] == opening
            openings[opening["id"]] = opening
    assert len(openings) == 5, "Unexpected aperture schedule"
    return list(boxes.values()), list(openings.values()), source_sha

def bounds(box):
    return [(p-s/2, p+s/2) for p,s in zip(box["position"], box["size"])]

def restore_full_walls(boxes):
    pieces, others = defaultdict(list), []
    for box in boxes:
        # Applied corner caps are separate finish layers, not structural wall cells.
        # Including them restores a too-wide wall and reintroduces the V3 corner overlap.
        parent = next((w for w in BOOLEAN_WALLS if box["id"].startswith(w+".")
                       and not box["id"].startswith(w+".corner-endcap.")), None)
        if parent: pieces[parent].append(box)
        else: others.append(box)
    walls = []
    for wall_id in BOOLEAN_WALLS:
        fragments = pieces[wall_id]
        assert fragments, "Missing wall " + wall_id
        low = [min(bounds(f)[i][0] for f in fragments) for i in range(3)]
        high = [max(bounds(f)[i][1] for f in fragments) for i in range(3)]
        wall = dict(fragments[0])
        wall["id"] = wall_id
        wall["position"] = [(a+b)/2 for a,b in zip(low, high)]
        wall["size"] = [b-a for a,b in zip(low, high)]
        walls.append(wall)
    return others, walls

def preflight(boxes, openings, source_sha):
    remaining, walls = restore_full_walls(boxes)
    apertures = []
    for o in openings:
        wall = next((w for w in walls if w["id"] == o["wall"]), None)
        assert wall is not None, o["id"]
        wb = bounds(wall)
        x,y,z = o["centerMeters"]
        hw,hh = o["widthMeters"]/2,o["heightMeters"]/2
        fits = (wb[0][0]-.001 <= x-hw and x+hw <= wb[0][1]+.001
                and wb[1][0]-.001 <= y-hh and y+hh <= wb[1][1]+.001
                and wb[2][0]-.001 <= z <= wb[2][1]+.001)
        assert fits, "Opening outside wall: "+o["id"]
        apertures.append({"id":o["id"],"wall":o["wall"],
                          "insideWall":fits,"ownerApproved":o.get("approved") is True})
    return {"status":"CANDIDATE_GEOMETRY_REVIEW_NOT_FORM_APPROVAL",
            "sourceGeometrySha256":source_sha,
            "uniqueSourceBoxes":len(boxes),
            "reconstructedBooleanWalls":[w["id"] for w in walls],
            "apertures":apertures,"functionGate":"OWNER_APPROVED_M2_A_D_FUNCTION_BLOCKOUT",
            "formGate":"PENDING","runtimeGate":"NOT_ATTEMPTED",
            "note":"Geometric preflight alone is not Blender proof or human approval."}

def xyz(v):
    # Right-handed Y-up (R3F) to Blender Z-up; glTF conversion reverses this.
    return (v[0], -v[2], v[1])

def build_blender(root, out, boxes, openings, receipt, render):
    import bpy
    from mathutils import Vector
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 12
    scene.render.resolution_x,scene.render.resolution_y = 1280,720
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    collections = {}
    for zone in ("street","bookshop","passage","hq"):
        collections[zone] = bpy.data.collections.new(zone)
        scene.collection.children.link(collections[zone])
    materials = {}
    def mat(token):
        if token not in materials:
            m = bpy.data.materials.new("PROPOSED_"+token)
            m.use_nodes = True
            bsdf = m.node_tree.nodes.get("Principled BSDF")
            bsdf.inputs["Base Color"].default_value = (*COLORS[token],1)
            bsdf.inputs["Roughness"].default_value = .42 if token == "steel" else .84
            bsdf.inputs["Metallic"].default_value = .60 if token in ("steel","brass") else 0
            materials[token] = m
        return materials[token]
    def cube(src, collection=None):
        bpy.ops.mesh.primitive_cube_add(size=1, location=xyz(src["position"]))
        obj = bpy.context.object
        obj.name = src["id"]
        obj.dimensions = (src["size"][0],src["size"][2],src["size"][1])
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        obj.data.materials.append(mat(src["surface"]))
        if collection:
            for existing in list(obj.users_collection): existing.objects.unlink(obj)
            collection.objects.link(obj)
        obj["candidate_only"] = True
        obj["collision_source"] = bool(src["collision"])
        return obj
    remaining,walls = restore_full_walls(boxes)
    for src in remaining: cube(src, collections[src["zone"]])
    booleans = []
    for src in walls:
        wall = cube(src, collections[src["zone"]])
        for o in (x for x in openings if x["wall"] == src["id"]):
            cutter = dict(src)
            cutter["id"] = "TEMP_CUTTER_"+o["id"]
            cutter["position"] = o["centerMeters"]
            cutter["size"] = [o["widthMeters"],o["heightMeters"],src["size"][2]+.3]
            tool = cube(cutter)
            mod = wall.modifiers.new("EXACT_"+o["id"],"BOOLEAN")
            mod.operation,mod.solver,mod.object = "DIFFERENCE","EXACT",tool
            bpy.context.view_layer.objects.active = wall
            bpy.ops.object.modifier_apply(modifier=mod.name)
            bpy.data.objects.remove(tool,do_unlink=True)
            booleans.append(o["id"])
    assert set(booleans) == {o["id"] for o in openings}

    # Brand artwork: a separate FULL original image plane. Never reencode the JPEG.
    logo = root/"public/assets/brand/deddrop/deddrop-logo-original.jpeg"
    receipt["brandSourcePresent"] = logo.is_file()
    if logo.is_file():
        digest = hashlib.sha256(logo.read_bytes()).hexdigest()
        assert digest == LOGO_SHA, "Original logo changed, aborting"
        img = bpy.data.images.load(str(logo),check_existing=True)
        m = bpy.data.materials.new("LOCKED_DEDDROP_FULL_IMAGE")
        m.use_nodes = True
        nodes = m.node_tree.nodes
        nodes.clear()
        tex = nodes.new("ShaderNodeTexImage")
        tex.image = img
        em = nodes.new("ShaderNodeEmission")
        output = nodes.new("ShaderNodeOutputMaterial")
        m.node_tree.links.new(tex.outputs["Color"],em.inputs["Color"])
        m.node_tree.links.new(em.outputs["Emission"],output.inputs["Surface"])
        w,h = 5.6,5.6*858/1536
        verts = [(-w/2,.94,-2.67-h/2),(w/2,.94,-2.67-h/2),
                 (w/2,.94,-2.67+h/2),(-w/2,.94,-2.67+h/2)]
        mesh = bpy.data.meshes.new("logo-uncropped-mesh")
        mesh.from_pydata(verts,[],[(0,1,2,3)])
        mesh.update()
        uv = mesh.uv_layers.new()
        for loop,coord in zip(mesh.polygons[0].loop_indices,((0,0),(1,0),(1,1),(0,1))):
            uv.data[loop].uv = coord
        obj = bpy.data.objects.new("hq.identity_wall.ORIGINAL_LOGO",mesh)
        collections["hq"].objects.link(obj)
        mesh.materials.append(m)
        obj["source_sha256"] = digest

    cameras = {}
    def cam(name,world_position,world_target,ortho=None):
        data = bpy.data.cameras.new(name)
        obj = bpy.data.objects.new(name,data)
        scene.collection.objects.link(obj)
        obj.location = xyz(world_position)
        direction = Vector(xyz(world_target))-obj.location
        obj.rotation_euler = direction.to_track_quat("-Z","Y").to_euler()
        if ortho: data.type,data.ortho_scale = "ORTHO",ortho
        else: data.lens = 24
        cameras[name] = obj
    cam("street-arrival",(0,3.3,-7.8),(0,1.5,1.1))
    cam("bookshop-interior",(-3.2,2.5,4),(0,1.1,14))
    cam("stair-return",(3.7,2.4,18.7),(3.5,-1.5,23.8))
    cam("hq-arrival",(2.2,-2.6,16.8),(0,-2.7,4.8))
    cam("bookshop-floor-plan",(0,23,9),(0,0,9),30)
    cam("hq-floor-plan",(0,19,8.5),(0,-5.2,8.5),30)
    sun = bpy.data.lights.new("neutral-review-sun","SUN")
    sun.energy = 2
    sunlight = bpy.data.objects.new("neutral-review-sun",sun)
    scene.collection.objects.link(sunlight)
    sunlight.rotation_euler = (.6,-.35,-.6)
    out.mkdir(parents=True,exist_ok=True)
    scene.camera = cameras["street-arrival"]
    native = out/"deddrop-M4-CANDIDATE.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(native))
    receipt["blenderVersionObserved"] = bpy.app.version_string
    receipt["nativeSourceFile"] = str(native)
    receipt["evaluatedExactBooleans"] = booleans
    receipt["renderFiles"] = []
    if render:
        (out/"renders").mkdir(exist_ok=True)
        for name,camera in cameras.items():
            scene.camera = camera
            path = out/"renders"/(name+".png")
            scene.render.filepath = str(path)
            bpy.ops.render.render(write_still=True)
            receipt["renderFiles"].append(str(path.relative_to(out)))
    return receipt

def main():
    args_list = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root",type=Path,default=Path.cwd())
    parser.add_argument("--out-dir",type=Path,default=Path("production/generated/m4"))
    parser.add_argument("--preflight-only",action="store_true")
    parser.add_argument("--render",action="store_true")
    args = parser.parse_args(args_list)
    root = args.repo_root.resolve()
    dest = (args.out_dir if args.out_dir.is_absolute() else root/args.out_dir).resolve()
    assert root == dest or root in dest.parents, "Output must remain within repository"
    # Never silently author obsolete X>0 secret stairs from old packet data.
    if not args.preflight_only:
        raise RuntimeError(
            "Legacy Blender CLI is retired by DEC-023. Use "
            "scripts/blender/m2_two_rooms_blockout.py for current V3 source.")
    boxes,openings,digest = read_design(root)
    receipt = preflight(boxes,openings,digest)
    receipt["legacyStatus"]="HISTORICAL_M2_SNAPSHOT_NOT_ACTIVE_V3"
    if not args.preflight_only:
        receipt = build_blender(root,dest,boxes,openings,receipt,args.render)
    dest.mkdir(parents=True,exist_ok=True)
    path = dest/"m4-review-receipt.json"
    path.write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"receipt":str(path),"status":receipt["status"]},sort_keys=True))

if __name__ == "__main__":
    main()
