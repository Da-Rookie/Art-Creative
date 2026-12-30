#!/usr/bin/env python3
"""Build review-only spatial evidence from the *actual* runtime box geometry export.

Run `npx tsx scripts/evidence-export.ts` first. No approval flags are set by this
script. Optional --skill-root runs the unmodified Build 3D Game Rooms utilities.
Requires Pillow; opening trace additionally needs the skill's numpy/opencv deps.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import html
import itertools
import json
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'production'
FONT_PATH = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'


def font(n=16):
    return ImageFont.truetype(FONT_PATH, n) if Path(FONT_PATH).exists() else ImageFont.load_default()


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


def bounds(b):
    return tuple([b['position'][i] - b['size'][i] / 2, b['position'][i] + b['size'][i] / 2] for i in range(3))


def vertices(b):
    """Same 8 corner positions as the actual unrotated Three BoxGeometry."""
    return list(itertools.product(*bounds(b)))


def convex_hull(points):
    points = sorted(set(points))
    if len(points) <= 1:
        return points
    def cross(o, a, b):
        return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lower, upper = [], []
    for p in points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def projection(b, mode):
    verts = vertices(b)
    if mode in ('floor', 'ceiling'):
        return convex_hull([(x, -z) for x, y, z in verts])
    if mode == 'elevation':
        return convex_hull([(x, -y) for x, y, z in verts])
    if mode == 'section':
        return convex_hull([(z, -y) for x, y, z in verts])
    return convex_hull([((x-z)*.7071, (x+z)*.32-y) for x, y, z in verts])


def render_projection(boxes, path, mode, route=None, dimensions=True):
    """Orthographic projected corner silhouettes, not guessed prop icons."""
    shapes = [(b, projection(b, mode)) for b in boxes]
    if not shapes:
        raise ValueError(f'No actual geometry for {path}')
    points = [p for _, shape in shapes for p in shape]
    lo = [min(p[i] for p in points) for i in range(2)]
    hi = [max(p[i] for p in points) for i in range(2)]
    width, height, pad = 1400, 1300, 75
    scale = min((width-2*pad)/(hi[0]-lo[0]), (height-2*pad)/(hi[1]-lo[1]))
    def screen(p):
        return (pad+(p[0]-lo[0])*scale, pad+(p[1]-lo[1])*scale)
    im = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(im)
    # Floors first, furniture next, walls last; dimensions/IDs live in metadata.
    priority = {'floor':0, 'ceiling':1, 'stair':2, 'prop':3, 'railing':4, 'wall':5}
    if mode == 'isometric':
        shapes.sort(key=lambda item: sum(item[0]['position'][i] for i in (0,2)))
    else:
        shapes.sort(key=lambda item: priority[item[0]['role']])
    shades = {'floor':250, 'ceiling':242, 'stair':232, 'prop':211, 'railing':150, 'wall':185}
    for b, shape in shapes:
        pts = [screen(p) for p in shape]
        if len(pts) >= 3:
            color = shades[b['role']]
            draw.polygon(pts, fill=(color,color,color), outline=(25,25,25), width=2)
    if route and mode == 'floor':
        pts = [screen((p[0],-p[2])) for p in route]
        if len(pts)>1:
            draw.line(pts, fill=(35,35,35), width=3)
        for pt in pts:
            draw.ellipse((pt[0]-4,pt[1]-4,pt[0]+4,pt[1]+4), fill='white', outline='black', width=2)
    if dimensions:
        # Numeric dimensions only; semantic labels remain in accessible HTML.
        y=height-25
        draw.line([(pad,y),(pad+(hi[0]-lo[0])*scale,y)],fill='black',width=2)
        draw.text((pad+8,y-25),f'{hi[0]-lo[0]:.3f} m',fill='black',font=font(17))
        draw.line([(25,pad),(25,pad+(hi[1]-lo[1])*scale)],fill='black',width=2)
        draw.text((35,pad+5),f'{hi[1]-lo[1]:.3f} m',fill='black',font=font(17))
        # 2 m scale bar.
        scale_start=width-pad-2*scale
        draw.line([(scale_start,height-30),(width-pad,height-30)],fill='black',width=4)
        draw.text((scale_start,height-60),'2 m',fill='black',font=font(16))
    path.parent.mkdir(parents=True,exist_ok=True)
    im.save(path)
    return {'path':str(path.relative_to(OUT)), 'projection':mode, 'sourceBoxIds':[b['id'] for b in boxes], 'projectedBoundsMeters':[lo,hi], 'pixelsPerMeter':scale, 'dimensionsMeaning':'Overall projected geometry bounds, including wall thickness; not clear room dimensions.'}


def headroom_samples(data):
    boxes=data['boxes']
    samples=[]
    # Probe actual tread centers and landing centers, not the schematic route line.
    for b in boxes:
        if b['role'] != 'stair' and not b['id'].startswith('stair.'):
            continue
        x,_,z=b['position']
        top=bounds(b)[1][1]
        overhead=[]
        for other in boxes:
            if other['id']==b['id']:
                continue
            xb,yb,zb=bounds(other)
            if xb[0]+1e-6<x<xb[1]-1e-6 and zb[0]+1e-6<z<zb[1]-1e-6 and yb[0]>top+1e-5:
                overhead.append((yb[0]-top,other['id']))
        nearest=min(overhead) if overhead else (None,None)
        samples.append({'surface':b['id'],'sample':[x,top,z],'headroomMeters':nearest[0],'overheadSurface':nearest[1]})
    return samples


def opening_checks(data):
    results=[]
    for o in data['openings']:
        cx,cy,cz=o['center']
        hole=[[cx-o['width']/2,cx+o['width']/2],[cy-o['height']/2,cy+o['height']/2],[cz-o['depth']/2,cz+o['depth']/2]]
        hits=[]
        for b in data['boxes']:
            if not b['id'].startswith(o['wall']+'.'):
                continue
            bb=bounds(b)
            overlap=[min(bb[i][1],hole[i][1])-max(bb[i][0],hole[i][0]) for i in range(3)]
            if all(v>1e-6 for v in overlap):
                hits.append(b['id'])
        results.append({'openingId':o['id'],'staticWallIntersections':hits,'emptyCellAperture':not hits,'method':'3-axis box-volume intersection against wall cells; not Blender Boolean/manifold proof','openingAreaSquareMeters':o['width']*o['height']})
    return results


def make_mask(o,path):
    im=Image.new('L',(256,320),0)
    d=ImageDraw.Draw(im)
    # White cut contour is inside black retained substrate, touching floor for doors.
    d.rectangle((32,32,223,319 if o['type']=='door' else 287),fill=255)
    im.save(path)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--skill-root',type=Path)
    args=parser.parse_args()
    src=OUT/'evidence/world-geometry.json'
    data=json.loads(src.read_text())
    # A regeneration must never erase a human review record.
    for existing in (OUT/'rooms').glob('*/milestone-reviews.json'):
        review=json.loads(existing.read_text())
        if any(review.get(g,{}).get('status')=='approved' for g in ('function','form','runtime')):
            raise SystemExit(f'Refusing to overwrite approved review package: {existing}')
    samples=headroom_samples(data)
    check={
        'schema':'deddrop.geometry-review.v1','status':'MEASURED_STATIC_PROTOTYPE_ONLY',
        'sourceSha256':data['sourceSha256'],'gateStatus':'PENDING',
        'apertures':opening_checks(data),'stairHeadroomSamples':samples,
        'minimumSampledHeadroomMeters':min(s['headroomMeters'] for s in samples if s['headroomMeters'] is not None),
        'sampleCoverage':'Tread and landing centers only; full animation/camera swept-volume and boundary headroom remain runtime review work.',
        'shopFootprintSquareMeters':12*18,'hqFootprintSquareMeters':22*19,'shopHqOverlapSquareMeters':12*18,
        'footprintMethod':'Computed from actual shop.floor and hq.floor box x/z extents.',
        'shelfSweep':{'closedCenter':data['shelf']['closed'],'size':data['shelf']['size'],'translationX':data['shelf']['travel'],'mechanismStatus':'PROPOSED'},
        'limitations':['No structural engineering or accessibility certification.','Headroom probes do not replace live rig/camera validation.','No final .blend, UV, PBR, GLB, BVH or lightmap validation.','Box-partition apertures are real empty prototype geometry but not approved Blender Boolean authoring.'],
    }
    floor=lambda prefix:next(b for b in data['boxes'] if b['id']==prefix+'.floor')
    shop,hq=bounds(floor('shop')),bounds(floor('hq'))
    check['shopFootprintSquareMeters']=(shop[0][1]-shop[0][0])*(shop[2][1]-shop[2][0])
    check['hqFootprintSquareMeters']=(hq[0][1]-hq[0][0])*(hq[2][1]-hq[2][0])
    check['shopHqOverlapSquareMeters']=math.prod(max(0,min(shop[i][1],hq[i][1])-max(shop[i][0],hq[i][0])) for i in (0,2))
    check['entireShopInsideHq']=all(hq[i][0]<=shop[i][0] and shop[i][1]<=hq[i][1] for i in (0,2))
    write_json(OUT/'evidence/geometry-checks.json',check)
    configs={
        'bookshop':{'zones':['street','bookshop'],'hero':'shop.secret_bookshelf_01','heroRole':'Concealed passage reveal','bounds':[18.6,4.2,27.3],'heroBounds':[1.9,2.4,.7],'camera':[0,2.3,-8],'target':[0,1.4,0],'primary':'OP-EXT-01','minimum':1.6,'purpose':'Street arrival, ordinary warm vintage bookstore, rear secret passage discovery.'},
        'passage':{'zones':['passage'],'hero':'stair.u-return','heroRole':'Continuous two-way 5.2 m descent','bounds':[4.3,8.8,7.96],'heroBounds':[4.1,5.2,7.66],'camera':[4.55,1.8,18.6],'target':[4.55,-1,23],'primary':'OP-SEC-01','minimum':1.6,'purpose':'Physical U-return stairs joining bookshop and the HQ below it.'},
        'deddrop-hq':{'zones':['hq'],'hero':'hq.identity_wall','heroRole':'Original complete DedDrop artwork visible without interaction','bounds':[22.6,4.6,19.3],'heroBounds':[5.6,5.6*858/1536,.2],'camera':[2.45,-3.6,17],'target':[0,-2.8,-.9],'primary':'OP-HQ-01','minimum':2.4,'purpose':'Spacious under-bookshop headquarters with command, workstations and server zones.'},
    }
    report_rows=[]
    for room,cfg in configs.items():
        package=OUT/'rooms'/room
        if not package.exists() and args.skill_root:
            subprocess.run([sys.executable,str(args.skill_root/'scripts/create_room.py'),room,'--family','gameplay-room','--output',str(package)],check=True,capture_output=True)
        for directory in ('images','meshes','masks','plans','renders','runtime'):
            (package/directory).mkdir(parents=True,exist_ok=True)
        boxes=[b for b in data['boxes'] if b['zone'] in cfg['zones']]
        lower=[]
        for original in boxes:
            if original['role']=='ceiling':
                continue
            b=copy.deepcopy(original)
            # True plan cut: do not let a lintel projected from above falsely
            # close a ground-level doorway. Furniture stays as its real envelope.
            cut=1.2 if room=='bookshop' else (-4.0 if room=='deddrop-hq' else 1.2)
            if b['role']=='wall':
                lo,hi=bounds(b)[1]
                if lo>=cut:
                    continue
                hi=min(hi,cut)
                b['position'][1]=(lo+hi)/2
                b['size'][1]=hi-lo
            lower.append(b)
        if room=='bookshop':
            # Exact authoritative moving shelf collider, at its closed review pose.
            lower.append({'id':'shop.secret_bookshelf_01.closed-collision-envelope','zone':'bookshop','position':data['shelf']['closed'],'size':data['shelf']['size'],'surface':'wood','role':'prop','collision':True})
        ceiling=[b for b in boxes if b['role'] in ('ceiling','wall')]
        routes=[p for p in data['route'] if (room=='bookshop' and p[1]>=0 and p[2]<18.2) or (room=='passage' and p[2]>=18.2) or (room=='deddrop-hq' and p[1]<-4 and p[2]<=18)]
        projections=[]
        projections.append(render_projection(lower,package/'plans/lower-room.png','floor',routes))
        projections.append(render_projection(ceiling,package/'plans/reflected-ceiling.png','ceiling'))
        elevations=[b for b in boxes if b['role']=='wall' and (b['id'].startswith('shop.front') or b['id'].startswith('hq.rear') or b['id']=='shaft.end')]
        projections.append(render_projection(elevations,package/'plans/wall-elevation.png','elevation'))
        cutaway=[b for b in boxes if b['role'] not in ('ceiling','wall')]
        projections.append(render_projection(cutaway,package/'plans/geometry-isometric.png','isometric'))
        if room=='passage':
            for name,x in [('upper',data['stair']['upperX']),('lower',data['stair']['lowerX'])]:
                sections=[b for b in boxes if bounds(b)[0][0] <= x <= bounds(b)[0][1] and b['role']!='wall']
                projections.append(render_projection(sections,package/f'plans/section-{name}.png','section'))
            sections=[b for b in boxes if bounds(b)[2][0]<=24.76<=bounds(b)[2][1]]
            projections.append(render_projection(sections,package/'plans/section-transverse.png','elevation'))
        openings=[o for o in data['openings'] if o['zone'] in cfg['zones']]
        if room=='passage':
            openings=[o for o in data['openings'] if o['id'] in ('OP-SEC-01','OP-HQ-01')]
        schedule=[]
        for o in openings:
            mask=package/'masks'/f"{o['id']}.png"
            make_mask(o,mask)
            entry={'id':o['id'],'kind':o['type'],'wall':o['wall'],'centerMeters':o['center'],'widthMeters':o['width'],'heightMeters':o['height'],'depthMeters':o['depth'],'sillMeters':o['center'][1]-o['height']/2 if o['type']=='window' else 0,'thresholdWorldY':o['center'][1]-o['height']/2,'destination':o['destination'],'mask':f"masks/{o['id']}.png",'cutter':f"masks/{o['id']}.json",'approved':False,'dimensionsStatus':'PROPOSED_VALIDATION_ONLY'}
            if args.skill_root:
                command=[sys.executable,str(args.skill_root/'scripts/trace_opening_mask.py'),str(mask),'--id',o['id'],'--kind',o['type'],'--width-m',str(o['width']),'--height-m',str(o['height']),'--depth-m',str(o['depth']),'--out',str(package/entry['cutter']),'--preview',str(package/'masks'/f"{o['id']}.preview.png")]
                if o['type']=='window':
                    command += ['--sill-m',str(entry['sillMeters'])]
                subprocess.run(command,check=True,capture_output=True)
            schedule.append(entry)
        # Black and white review contact sheet; original traced previews remain beside it.
        sheet=Image.new('RGB',(460*len(schedule),440),'white')
        d=ImageDraw.Draw(sheet)
        for i,o in enumerate(schedule):
            x=i*460
            d.text((x+15,10),o['id']+' | '+o['kind'],fill='black',font=font(18))
            sheet.paste(Image.open(package/o['mask']).convert('RGB'),(x+90,44))
            d.text((x+15,375),f"{o['widthMeters']:.2f} × {o['heightMeters']:.2f} m; depth {o['depthMeters']:.2f} m",fill='black',font=font(16))
            d.text((x+15,405),'PROPOSED / approval pending',fill='black',font=font(16))
        sheet.save(package/'masks/contact-sheet.png')
        write_json(package/'openings.json',{'schema':'game-room.opening-schedule.v1','roomId':room,'primaryArrival':{'openingId':cfg['primary'],'exception':'Concealed 1.60 m service entry intentionally narrower than 2.40 m public entrance; prototype camera verification required.' if room=='passage' else ''},'openings':schedule,'unscheduledVolumeNote':'Stair shaft is a full-height enclosure without an internal horizontal closure; OP-STAIR-01 is represented by actual tread/landing geometry, not an invented wall door.'})
        props=[]
        instances=[]
        for b in boxes:
            if b['role']!='prop':
                continue
            name=b['id']
            render_projection([b],package/'images'/f'{name}.png','isometric',dimensions=False)
            props.append({'id':name,'function':'Furniture envelope preserving circulation before approved production asset replacement','description':f"Actual {b['surface']} validation box; not final prop design",'class':'hero' if 'command' in name else 'reusable','dimensionsMeters':b['size'],'attachmentFace':'floor','semanticFront':'positive-z','targetPolycount':100,'targetPolycountStatus':'PROPOSED final proxy-replacement review target; actual box is 12 triangles','intendedInstances':1,'rejectionCriteria':['Blocks story circulation or original-logo sight line','Unsupported geometry or wrong metre scale','Mistaken for an approved production asset'],'image':{'prompt':'Orthographic isometric projection of this actual runtime box envelope; not an AI concept or final prop reference.','generator':'scripts/evidence-build.py / deterministic actual box-corner projection','source':f'images/{name}.png','approved':False,'approvedBy':''},'sourceType':'procedural_validation_proxy','attempts':[]})
            instances.append({'id':name,'assetId':name,'position':b['position'],'rotation':[0,0,0],'dimensionsMeters':b['size']})
        # Passage hero is its staircase, not a fabricated paid prop requirement.
        if room=='passage':
            hero=next(b for b in boxes if b['id']=='stair.turn.landing')
            render_projection([hero],package/'images/turn-landing.png','isometric',dimensions=False)
            props.append({'id':'stair.turn.landing','function':'Full-width 180-degree turning landing connecting flights','description':'Actual prototype structural landing; treated as hero for review only','class':'hero','dimensionsMeters':hero['size'],'attachmentFace':'freestanding','semanticFront':'positive-y','targetPolycount':100,'targetPolycountStatus':'PROPOSED production review only; actual box is 12 triangles','intendedInstances':1,'rejectionCriteria':['Insufficient route or camera turning clearance','No supporting structure in final authored model'],'image':{'prompt':'Actual geometric envelope of connecting landing; not final art.','generator':'scripts/evidence-build.py','source':'images/turn-landing.png','approved':False,'approvedBy':''},'sourceType':'procedural_validation_proxy','attempts':[]})
            instances.append({'id':'stair.turn.landing','assetId':'stair.turn.landing','position':hero['position'],'dimensionsMeters':hero['size']})
        write_json(package/'props.json',{'schema':'game-room.prop-manifest.v1','roomId':room,'generation':{'provider':'none','apiModel':None,'pricingSource':None,'pricingVerifiedAt':None,'creditsPerTexturedTask':None,'hardCreditCeiling':0,'maxChargedAttemptsPerAsset':2,'note':'No paid generation requested or authorized. Unmodified upstream validator requires Meshy even for procedural work; failures preserved honestly.'},'assets':props})
        camera={'viewport':[1440,900],'location':cfg['camera'],'target':cfg['target'],'verticalFovDegrees':60,'status':'PROPOSED review camera; actual runtime follow camera remains authoritative'}
        write_json(package/'room-layout.json',{'schema':'game-room.layout.v1','roomId':room,'units':'meters','status':'PROPOSED_VALIDATION_ONLY','sourceSha256':data['sourceSha256'],'surfaces':[b for b in boxes if b['role']!='prop'],'instances':instances,'productionCamera':camera,'method':'Exact runtime BoxGeometry descriptors; cell subtraction leaves true openings; not approved Blender Boolean construction.'})
        actual_bounds=[max(bounds(b)[axis][1] for b in boxes)-min(bounds(b)[axis][0] for b in boxes) for axis in range(3)]
        write_json(package/'room-brief.json',{'schema':'game-room.room-brief.v1','roomId':room,'family':'gameplay-room','status':'PROPOSED_VALIDATION_ONLY','purpose':cfg['purpose'],'runtimeSurface':'Persistent React Three Fiber + Rapier browser validation world','boundsMeters':actual_bounds,'hero':{'id':cfg['hero'],'role':cfg['heroRole'],'reservedBoundsMeters':cfg['heroBounds']},'symmetry':{'mode':'none','order':1,'appliesTo':[],'exceptions':['Intentional rear-right stair and unequal bookstore/HQ equipment zones; repeated furniture follows aligned bays.']},'circulation':{'description':'Street → bookshop → secret shelf → two-flight U-return → HQ; exact reverse route.','minimumClearanceMeters':cfg['minimum'],'status':'PROPOSED / verify full live capsule and camera envelope'},'productionCamera':camera,'performanceBudget':{'maxSceneTriangles':1500000,'maxVLowBytes':26214400,'maxHighTextureBytes':1073741824,'status':'PROPOSED investigative thresholds from Performance Budget; not measured or approved caps'},'creditBudget':{'maximumCredits':0,'approvalRequired':True},'environment':{'type':'none','identity':'','source':'','assignmentKey':''},'artifacts':{'floorPlan':'plans/lower-room.png','reflectedCeilingPlan':'plans/reflected-ceiling.png','planMetadata':'plan-metadata.json','wallElevations':['plans/wall-elevation.png'],'visualTarget':'plans/geometry-isometric.png','visualTargetStatus':'Geometry-only proxy preview, NOT an approved visual target','openingContactSheet':'masks/contact-sheet.png'}})
        coverage=['room-outline','cutouts','openings','exterior-apron','main-sign','ingress-props','floor-markers','barriers','columns','circulation','placed-features']
        write_json(package/'plan-metadata.json',{'schema':'game-room.plan-metadata.v1','roomId':room,'style':'monochrome-engineering','projectionSource':'actual-meshes','projectionMethod':'Project the exact eight BoxGeometry vertices from runtime descriptors onto orthographic image plane; no generic symbolic substitutes.','layers':['lower-room','reflected-ceiling'],'semanticLabelsOutsideImage':True,'aiInspirationIncluded':False,'aiInspirationReason':'','coverage':coverage,'coverageNotes':{'main-sign':'Final public store name unresolved; no invented approved storefront brand.','columns':'No column geometry in current prototype; structural Form design pending.','floor-markers':'Route trace is review overlay only, not claimed runtime asset.','placed-features':'All exported box descriptors included; procedural visual embellishments outside the export require later parity audit.','cutouts':'Actual cell-subtracted wall apertures; not certified Blender Boolean export.'},'objects':boxes,'projections':projections,'route':routes,'sourceSha256':data['sourceSha256']})
        reviews={'schema':'game-room.milestone-reviews.v1','roomId':room}
        for gate in ('function','form','runtime'):
            reviews[gate]={'status':'pending','approvedBy':'','approvedAt':'','evidence':['plans/lower-room.png','plans/reflected-ceiling.png','plans/wall-elevation.png','masks/contact-sheet.png'] if gate=='function' else [],'strangestElement':'Primitive furniture and stair support promise a finished physical location; final structural/art assets are not yet produced.','notes':'Engineering prototype evidence does not approve the gate. Explicit owner review and complete final-design evidence remain required.'}
        write_json(package/'milestone-reviews.json',reviews)
        write_json(package/'final-report.json',{'schema':'game-room.room-final-report.v1','roomId':room,'gates':{'function':False,'form':False,'runtime':False},'formChecks':{},'reviewRenders':{'corners':[],'ceiling':[],'environment':{}},'runtimeChecks':{'vlow':False,'textureTiers':False,'lightmap':False,'lightingManifest':False,'performance':False,'browserCapture':'','errors':['Final runtime approval not attempted.']},'postmortem':{'observations':['Actual exported prototype geometry now has reproducible orthographic projections and opening masks.'],'corrections':[],'remainingRisks':check['limitations']},'proposedLessons':[]})
        if args.skill_root:
            result=subprocess.run([sys.executable,str(args.skill_root/'scripts/validate_room.py'),str(package),'--gate','function'],text=True,capture_output=True)
            (package/'function-validator.txt').write_text('UNMODIFIED BUILD 3D GAME ROOMS VALIDATOR\nCommand: validate_room.py <package> --gate function\nExit code: '+str(result.returncode)+'\n\n'+result.stdout+result.stderr)
            report_rows.append({'roomId':room,'validatorExitCode':result.returncode,'gateStatus':'PENDING','expectedFailures':'Explicit owner approvals, production reference approvals, and upstream mandatory Meshy pricing/budget assumptions.'})
    write_json(OUT/'evidence/function-validation-summary.json',{'schema':'deddrop.function-validation-summary.v1','status':'PENDING','rooms':report_rows,'paidCreditsUsed':0,'sourceSha256':data['sourceSha256']})
    if args.skill_root:
        write_json(OUT/'evidence/skill-tool-provenance.json',{'skill':'build-3d-game-rooms','resourceRoot':'skill://plugins_6a9b2be86be881918c6773ae0d2c68aa/build-3d-game-rooms','execution':'Unmodified scripts downloaded into temporary execution directory; not vendored as project-owned code.','scripts':[{ 'path':name,'sha256':hashlib.sha256((args.skill_root/name).read_bytes()).hexdigest()} for name in ['scripts/create_room.py','scripts/validate_room.py','scripts/room_contracts.py','scripts/trace_opening_mask.py']]})
    sections=[]
    for room in configs:
        pkg=OUT/'rooms'/room
        images=['lower-room','reflected-ceiling','wall-elevation','geometry-isometric']
        if room=='passage':
            images+=['section-upper','section-lower','section-transverse']
        cards=''.join(f'<figure><img src="rooms/{room}/plans/{name}.png" alt="{html.escape(room+" "+name)}"><figcaption>{html.escape(name.replace("-"," "))} — actual prototype geometry</figcaption></figure>' for name in images)
        objs=json.loads((pkg/'plan-metadata.json').read_text())['objects']
        rows=''.join(f'<tr><td>{html.escape(b["id"])}</td><td>{b["position"]}</td><td>{b["size"]}</td><td>{b["role"]}</td></tr>' for b in objs)
        sections.append(f'<section id="{room}"><h2>{room}</h2><div class="grid">{cards}<figure><img src="rooms/{room}/masks/contact-sheet.png" alt="Proposed opening masks"><figcaption>Proposed opening dimensions and traced cutting masks</figcaption></figure></div><details><summary>Geometry IDs and exact metre dimensions</summary><table><thead><tr><th>Object</th><th>Centre X/Y/Z</th><th>Size X/Y/Z</th><th>Role</th></tr></thead><tbody>{rows}</tbody></table></details><p><a href="rooms/{room}/function-validator.txt">Unmodified skill validator output</a> · <a href="rooms/{room}/milestone-reviews.json">Pending review record</a></p></section>')
    (OUT/'review.html').write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>DedDrop · Function review</title><style>body{margin:0;background:#f4f3ef;color:#181b19;font:16px/1.5 system-ui}main{max-width:1320px;margin:auto;padding:32px}nav{display:flex;gap:20px;flex-wrap:wrap}a{color:#24513c}.flag{display:inline-block;background:#e8dbc1;padding:8px 14px;border:1px solid #9a8459}h1{font-size:42px;line-height:1.1}h2{margin-top:56px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:20px}figure{margin:0;background:white;border:1px solid #ccc}img{width:100%;display:block}figcaption{padding:12px}table{border-collapse:collapse;width:100%;font-size:13px}td,th{border:1px solid #ccc;padding:6px;text-align:left}details{margin-top:20px;overflow:auto}code{overflow-wrap:anywhere}.note{max-width:90ch}</style><main><p class="flag">FUNCTION GATE PENDING · GEOMETRY VALIDATION PROTOTYPE</p><h1>DedDrop spatial review</h1><p class="note">These views project the exact box meshes used by the playable validation world. They are engineering evidence for review, not final Blender assets, final visual targets, or an approval. Semantic labels stay outside drawings; metre dimensions include structural thickness where shown. The original artwork has not been altered.</p><nav><a href="ENGINEERING_REPORT.md">Engineering report</a><a href="evidence/runtime/journey.json">Browser evidence</a><a href="#bookshop">Bookshop</a><a href="#passage">Passage</a><a href="#deddrop-hq">HQ</a><a href="evidence/geometry-checks.json">Measured geometry checks</a></nav>''' + f'<p>Source SHA-256: <code>{data["sourceSha256"]}</code></p><p>Bookshop / HQ projected overlap: {check["shopHqOverlapSquareMeters"]:.2f} m². Entire shop contained: {check["entireShopInsideHq"]}. Minimum sampled stair-centre overhead clearance: {check["minimumSampledHeadroomMeters"]:.3f} m. This is a limited static sample, not a complete camera, rig, building-code or structural audit.</p>' + ''.join(sections) + '<section><h2>Approval and production blockers</h2><p>Owner review of dimensions, camera clearance and proposed E-triggered sliding/stay-open mechanism remains required. Final character and isolated prop designs are not approved. Blender shell/Boolean/manifold proofs, final supports and full review renders remain pending. No credits were spent. The unmodified skill validator also requires Meshy pricing and positive credit budgets even for procedural-only work; these failures were retained instead of inventing spend authorization.</p><p>Actual runtime traversal evidence is recorded separately by the application tests. This page does not claim a successful browser walkthrough or benchmark.</p></section></main></html>')
    print(json.dumps({'status':'PENDING','rooms':len(configs),'geometryCheckMinimumSampledHeadroom':check['minimumSampledHeadroomMeters'],'review':'production/review.html'}))


if __name__=='__main__':
    main()
