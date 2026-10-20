/**
 * DedDrop M2 — independent, no-dependency Function preflight.
 * This audit reads exactly the exported runtime geometry and three room packets.
 * It NEVER mutates room approvals and does not replace the Build 3D Game Rooms gate.
 *
 * node scripts/m2-function-audit.mjs
 * node scripts/m2-function-audit.mjs --check
 */
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { createHash } from "node:crypto";
import path from "node:path";

const root = process.cwd();
const read = (rel) => JSON.parse(readFileSync(path.join(root, rel), "utf8"));
const sha256 = (buf) => createHash("sha256").update(buf).digest("hex");
const rounded = (v) => Math.round(v * 1e6) / 1e6;
const approx = (a, b, eps=1e-5) => Math.abs(a-b) <= eps;
const boxBounds = (b) => b.position.map((v,i) => [v-b.size[i]/2,v+b.size[i]/2]);
const overlap = (a,b) => Math.min(a[1],b[1])-Math.max(a[0],b[0]);
const fail = (id, detail) => { throw new Error(id + ": " + detail); };
const verify = (cond,id,detail) => { if (!cond) fail(id,detail); };
const nearBox = (x,z,b) => {
  const v=boxBounds(b);
  return Math.hypot(x - Math.max(v[0][0],Math.min(x,v[0][1])),
                    z - Math.max(v[2][0],Math.min(z,v[2][1])));
};

function validate() {
  const evidence = read("production/evidence/world-geometry.json");
  verify(evidence.schema==="deddrop.prototype-geometry-evidence.v1","geometry.schema","unexpected schema");
  verify(evidence.geometryStatus.includes("PROPOSED"),"geometry.status","export must remain a proposed candidate");
  const codeDigest = sha256(readFileSync(path.join(root,evidence.sourcePath)));
  verify(evidence.sourceSha256===codeDigest,"geometry.freshness","Run: node --import tsx scripts/evidence-export.ts");
  verify(evidence.units==="meters" && evidence.up==="+Y","geometry.axes","source coordinate convention changed");
  const config = readFileSync(path.join(root,"src/game/config.ts"),"utf8");
  const controller = config.split("export const controllerConfig =")[1]?.split("};")[0] ?? "";
  const camera = config.split("export const cameraConfig =")[1]?.split("};")[0] ?? "";
  function numeric(block,key) {
    const found = block.match(new RegExp("\\b"+key+"\\s*:\\s*([0-9]+(?:\\.[0-9]+)?)"));
    if (!found) fail("config.numeric","missing literal "+key);
    return Number(found[1]);
  }
  const radius=numeric(controller,"radius"),height=numeric(controller,"height");
  const anchorHeight=numeric(camera,"anchorHeight"),cameraPadding=numeric(camera,"padding");
  verify(radius>0 && height>radius*2 && anchorHeight>radius && cameraPadding>=0,
    "controller.contract","invalid measured player/camera envelope");
  const allIds=new Set();
  for(const b of evidence.boxes){
    verify(!allIds.has(b.id),"geometry.duplicate",b.id);allIds.add(b.id);
    verify(b.position.length===3 && b.size.length===3,"geometry.dimensions",b.id);
    verify([...b.position,...b.size].every(Number.isFinite) && b.size.every(n=>n>0),
      "geometry.finite",b.id);
  }
  const boxById=new Map(evidence.boxes.map(b=>[b.id,b]));
  const packetIds=new Set(),openingById=new Map(),rooms=[];
  for(const roomId of ["bookshop","passage","deddrop-hq"]){
    const base="production/rooms/"+roomId+"/";
    const layout=read(base+"room-layout.json"),schedule=read(base+"openings.json");
    const reviews=read(base+"milestone-reviews.json");
    verify(layout.roomId===roomId && schedule.roomId===roomId,"room.identity",roomId);
    verify(layout.sourceSha256===codeDigest,"room.parity",roomId+" differs from gameplay world");
    verify(reviews.function.status==="approved" && reviews.function.approvedBy.includes("Product Owner") && reviews.function.approvedAt==="2026-10-20","gate.integrity",roomId+" lacks explicit M2 A-D owner approval");
    const finalReport=read(base+"final-report.json"), propManifest=read(base+"props.json");
    verify(finalReport.gates.function===true && finalReport.gates.form===false && finalReport.gates.runtime===false,"gate.scope",roomId+" invalid Function/Form/Runtime status");
    verify(propManifest.generation.provider==="none" && propManifest.generation.hardCreditCeiling===0,"asset.budget",roomId+" paid provider not approved");
    verify(propManifest.assets.every(a => a.image.approved===true && a.image.approvalScope?.includes("blockout reference only") && a.visualFinalApproved===false),"asset.reference",roomId+" M2-D approval not limited to blockout");
    for(const b of layout.surfaces){
      verify(boxById.has(b.id),"room.surface.missing",b.id);
      verify(JSON.stringify(boxById.get(b.id))===JSON.stringify(b),"room.surface.parity",b.id);
      packetIds.add(b.id);
    }
    for(const p of layout.instances){
      const b=boxById.get(p.id);
      verify(b,"room.instance.missing",p.id);
      verify(b.position.every((v,i)=>approx(v,p.position[i])) &&
             b.size.every((v,i)=>approx(v,p.dimensionsMeters[i])),
             "room.instance.parity",p.id);
      packetIds.add(p.id);
    }
    for(const o of schedule.openings){
      if(openingById.has(o.id)){
        verify(JSON.stringify(openingById.get(o.id))===JSON.stringify(o),"opening.conflict",o.id);
      } else openingById.set(o.id,o);
      verify(o.approved===true && o.dimensionsStatus==="M2_FUNCTION_OWNER_APPROVED_A_C_BLOCKOUT_NOT_FORM","gate.opening",o.id+" lacks M2-C aperture approval");
    }
    rooms.push({roomId,surfaces:layout.surfaces.length,instances:layout.instances.length,
      openingReferences:schedule.openings.length,functionGate:"FUNCTION_OWNER_APPROVED"});
  }
  verify(packetIds.size===boxById.size &&
    [...boxById.keys()].every(id=>packetIds.has(id)),"room.coverage","room manifests omit gameplay boxes");
  verify(openingById.size===evidence.openings.length,"opening.coverage","missing scheduled opening");
  const apertures=[];
  for(const candidate of evidence.openings){
    const o=openingById.get(candidate.id);
    verify(o && o.wall===candidate.wall && o.kind===candidate.type,
      "opening.parity",candidate.id);
    verify(approx(o.widthMeters,candidate.width) && approx(o.heightMeters,candidate.height) &&
      candidate.center.every((v,i)=>approx(v,o.centerMeters[i])),
      "opening.dimensions",candidate.id);
    const [x,y,z]=candidate.center, halfW=candidate.width/2,halfH=candidate.height/2;
    const openingBounds=[[x-halfW,x+halfW],[y-halfH,y+halfH],
                         [z-candidate.depth/2,z+candidate.depth/2]];
    const matching=evidence.boxes.filter(b=>b.id.startsWith(candidate.wall+"."));
    verify(matching.length>0,"opening.wall",candidate.wall);
    const cellHits=matching.filter(b=>boxBounds(b).every((v,i)=>overlap(v,openingBounds[i])>1e-5));
    verify(cellHits.length===0,"opening.blocked",candidate.id+" blocked by parent cells");
    const floorClear=candidate.type!=="door" || approx(y-halfH,o.thresholdWorldY);
    verify(floorClear,"opening.threshold",candidate.id+" threshold mismatch");
    const effectiveWidth=rounded(candidate.width-2*radius);
    if(candidate.type==="door")verify(effectiveWidth>0 && candidate.height>=height+0.2,
      "opening.player",candidate.id+" smaller than player envelope");
    const pane = evidence.boxes.find(b=>b.id===candidate.id+".glazing");
    verify(candidate.type==="window" ? !!pane && pane.collision===true : !pane,
      "opening.glazing",candidate.id+" has wrong glazing rule");
    apertures.push({id:candidate.id,kind:candidate.type,widthMeters:candidate.width,
      heightMeters:candidate.height,wallCellsTested:matching.length,
      emptyInParentWall:true,thresholdCorrect:floorClear,
      playerClearWidthMeters:candidate.type==="door"?effectiveWidth:null});
  }

  const shop=boxById.get("shop.floor"),hq=boxById.get("hq.floor");
  verify(shop && hq,"footprint.missing","expected floor slabs");
  const s=boxBounds(shop),b=boxBounds(hq);
  const shopArea=rounded(shop.size[0]*shop.size[2]),hqArea=rounded(hq.size[0]*hq.size[2]);
  const overlapArea=rounded(Math.max(0,overlap(s[0],b[0]))*Math.max(0,overlap(s[2],b[2])));
  verify(approx(overlapArea,shopArea),"footprint.not-underground","basement does not contain shop");
  const shopTop=s[1][1], hqTop=b[1][1];
  verify(approx(shopTop,0) && approx(hqTop,-5.2),"floor.elevation","proposed floor elevations changed");
  const hqCeiling=boxById.get("hq.ceiling");
  const hqHead=rounded(boxBounds(hqCeiling)[1][0]-hqTop);
  verify(hqHead>=4.2,"hq.headroom","proposed basement ceiling below required review height");

  const upper=[...boxById.values()].filter(b=>b.id.startsWith("stair.upper.tread."))
    .sort((a,b)=>Number(a.id.split(".").at(-1))-Number(b.id.split(".").at(-1)));
  const lower=[...boxById.values()].filter(b=>b.id.startsWith("stair.lower.tread."))
    .sort((a,b)=>Number(a.id.split(".").at(-1))-Number(b.id.split(".").at(-1)));
  const st=evidence.stair, rise=st.rise;
  verify(upper.length===st.count-1 && lower.length===st.count-1,
    "stair.count","missing tread or flight riser");
  verify(approx(rise*st.count*2,shopTop-hqTop),"stair.descent","wrong total elevation");
  const treadSteps=[];
  for(const [lane,steps,startY,xCoord,sign] of [
    ["upper",upper,0,st.upperX,1],["lower",lower,-st.count*rise,st.lowerX,-1]
  ]){
    for(let i=0;i<steps.length;i++){
      const top=boxBounds(steps[i])[1][1],expectedTop=startY-(i+1)*rise;
      verify(approx(top,expectedTop),"stair.rise",steps[i].id);
      verify(approx(steps[i].position[0],xCoord)&&approx(steps[i].size[0],st.laneWidth),
        "stair.width",steps[i].id);
      verify(approx(steps[i].size[2],st.tread),"stair.tread",steps[i].id);
      if(i>0) verify(approx(Math.abs(steps[i].position[2]-steps[i-1].position[2]),st.tread),
        "stair.no-gaps",steps[i].id);
      if(i===0) verify(approx(steps[i].position[2], sign===1?st.startZ+st.tread/2:st.turnZ-st.tread/2),
        "stair.origin",steps[i].id);
      treadSteps.push(steps[i].id);
    }
  }
  for(const [id,expected] of [
    ["stair.upper.landing",shopTop],
    ["stair.turn.landing",-(st.count*rise)],
    ["stair.lower.landing",hqTop]
  ]){
    const slab=boxById.get(id);
    verify(slab && approx(boxBounds(slab)[1][1],expected),"stair.landing",id);
  }
  verify(st.laneWidth-2*radius>=0.9,"stair.width","walking lane too narrow");

  // Conservative AABB/cylinder-style 2D envelope on every 8-cm segment:
  // excludes support floors and treads; includes props, physical walls,
  // barriers and the shelf when fully OPEN. A dedicated GPU/browser camera
  // sweep and animation rig review remain independent later gates.
  const staticObstacles=evidence.boxes.filter(b=>b.collision &&
    ["wall","railing","prop","ceiling"].includes(b.role));
  const moving={id:"shelf.open",position:[
    evidence.shelf.closed[0]+evidence.shelf.travel,
    evidence.shelf.closed[1],evidence.shelf.closed[2]
  ],size:evidence.shelf.size,role:"prop"};
  const obstacles=[...staticObstacles,moving];
  const route=evidence.route;
  verify(route.length>=10,"route.short","missing a major story beat");
  verify(approx(route[0][0],evidence.spawn[0]) && approx(route[0][2],evidence.spawn[2]),
    "route.spawn","route start differs from player spawn");
  let sampleCount=0,minimumMargin=Infinity,nearest=null,
      minHeadroom=Infinity,overhead=null,minimumAnchorMargin=Infinity,
      minAnchorObstacle=null;
  const segments=[];
  for(let i=0;i<route.length-1;i++){
    const a=route[i],b=route[i+1];
    const n=Math.max(1,Math.ceil(Math.hypot(b[0]-a[0],b[2]-a[2])/0.08));
    let segmentMargin=Infinity;
    for(let j=0;j<=n;j++){
      const t=j/n,p=a.map((v,k)=>v+(b[k]-v)*t),[x,y,z]=p;
      sampleCount++;
      for(const solid of obstacles){
        const q=boxBounds(solid),d=nearBox(x,z,solid);
        const bodyOverlap=overlap([y+0.05,y+height],q[1]);
        if(solid.role!=="ceiling" && bodyOverlap>1e-5){
          const margin=d-radius;
          if(margin<segmentMargin)segmentMargin=margin;
          if(margin<minimumMargin){
            minimumMargin=margin;nearest={segment:i,object:solid.id,at:p.map(rounded)};
          }
          verify(margin>=-1e-4,"route.capsule-collision",solid.id+" at segment "+i);
        }
        if(solid.role==="ceiling" && d<radius && q[1][0]>y){
          const headroom=q[1][0]-y;
          if(headroom<minHeadroom){minHeadroom=headroom;overhead={segment:i,object:solid.id,at:p.map(rounded)}}
          verify(headroom>=height+0.15,"route.headroom",solid.id+" at segment "+i);
        }
        const anchorY=y+anchorHeight;
        if(d<radius && overlap([anchorY-0.18,anchorY+0.18],q[1])>1e-5){
          fail("camera.anchor-collision",solid.id+" at segment "+i);
        }
        if(overlap([anchorY-0.18,anchorY+0.18],q[1])>1e-5 && d-0.18<minimumAnchorMargin){
          minimumAnchorMargin=d-0.18;
          minAnchorObstacle={segment:i,object:solid.id};
        }
      }
    }
    segments.push({index:i,capsuleClearanceMarginMeters:
      Number.isFinite(segmentMargin)?rounded(segmentMargin):null});
  }
  verify(Number.isFinite(minimumMargin),"route.no-probe","missing collision measurements");
  verify(Number.isFinite(minHeadroom),"route.no-ceiling-probe","missing headroom measurements");
  verify(approx(route.at(-1)[1],hqTop),"route.hq","route does not reach basement");
  const result={
    schema:"deddrop.m2-independent-function-preflight.v1",
    status:"TECHNICAL_STATIC_CHECKS_PASS_OWNER_APPROVED_M2_A_D",
    gate:"FUNCTION_OWNER_APPROVED_PROCEDURAL_VALIDATOR_EXCEPTION",
    source:{
      geometrySource:evidence.sourcePath,
      geometrySha256:codeDigest,
      gameController:"src/game/config.ts",
      controllerSha256:sha256(Buffer.from(config)),
      immutableLogoSha256:evidence.logo.sha256,
    },
    auditScope:"Immutable geometry/collider source, room-manifest parity, aperture cuts, stair and sampled capsule + camera target clearances",
    world:{runtimeBoxes:evidence.boxes.length,roomPacketBoxes:packetIds.size,rooms,
      shopFloorSquareMeters:shopArea,hqFloorSquareMeters:hqArea,
      areaOverlapSquareMeters:overlapArea,hqClearHeightMeters:hqHead,
      proposedDescentMeters:rounded(shopTop-hqTop)},
    openings:{unique:apertures.length,details:apertures},
    stair:{risersPerFlight:st.count,totalRisers:2*st.count,intermediateTreads:treadSteps.length,
      riseMeters:rounded(rise),treadMeters:st.tread,laneWidthMeters:st.laneWidth,
      clearWalkingWidthMeters:rounded(st.laneWidth-radius*2)},
    route:{sampleSpacingMaxMeters:0.08,samples:sampleCount,segments,
      playerRadiusMeters:radius,playerHeightMeters:height,
      nearestSolid:nearest,minimumMeasuredHorizontalMarginMeters:rounded(minimumMargin),
      nearestOverhead:overhead,minimumMeasuredHeadroomMeters:rounded(minHeadroom),
      cameraTargetAnchorHeightMeters:anchorHeight,cameraCollisionSweepInBrowser:"PREVIOUS_M3_EVIDENCE_ONLY"},
    approval:{
      roomPlans:"OWNER_APPROVED_M2_A_B",openingSchedule:"OWNER_APPROVED_M2_C",
      referenceSheets:"OWNER_APPROVED_M2_D_BLOCKOUT_ONLY",mechanismVariant:"OWNER_APPROVED_M2_C_V1",
      exactBlenderBooleans:"NOT_COVERED_IN_M2_STATIC_AUDIT",
      formGate:"PENDING",runtimeGate:"PENDING",commercialAssets:"UNVERIFIED",
      approvedBy:"Product Owner — Setujui M2 A-D (2026-10-20)",
      approvedAt:"2026-10-20",
      upstreamValidator:"HISTORICAL_FAIL_NOT_RERUN_MESHY_ONLY_FIELDS",
    },
    limitations:[
      "Static route sampling is a conservative body envelope, not continuous Rapier/animation swept-volume proof.",
      "Camera anchor clearance is not the full third-person boom sweep; real browser camera tests remain authoritative.",
      "Architectural codes, structural engineering, egress, accessibility and building safety have not been certified.",
      "Function approval cannot be inferred from passing checks or previous playable test evidence.",
    ]
  };
  return result;
}
const output=validate();
const target=path.join(root,"production/evidence/m2-independent-function-preflight.json");
if(process.argv.includes("--check")){
  const existing=read("production/evidence/m2-independent-function-preflight.json");
  if(JSON.stringify(existing)!==JSON.stringify(output)){
    console.error("M2 source evidence is stale. Run node scripts/m2-function-audit.mjs and commit.");
    process.exitCode=1;
  }else console.log("M2 deterministic preflight agrees with committed source evidence.");
}else{
  mkdirSync(path.dirname(target),{recursive:true});
  writeFileSync(target,JSON.stringify(output,null,2)+"\n");
  console.log(JSON.stringify({status:output.status,samples:output.route.samples,
    minHorizontalMargin:output.route.minimumMeasuredHorizontalMarginMeters,
    minHeadroom:output.route.minimumMeasuredHeadroomMeters},null,2));
}
