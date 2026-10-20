/** Current V3 connected browser world → Blender source, not historical M2 snapshot.
 * Usage: node --import tsx scripts/export-connected-blockout.mts
 * This does NOT execute Blender nor change Form/Runtime gates.
 */
import { createHash } from "node:crypto";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { worldBoxes, openings, shelf, stair, geometryStatus, logo } from "../src/world/layout.ts";

const sourceFile = "src/world/layout.ts";
const sourceGeometrySha256=createHash("sha256").update(readFileSync(sourceFile)).digest("hex");
const brandSha=createHash("sha256").update(readFileSync("public"+logo.url)).digest("hex");
if(brandSha!==logo.sha256)throw Error("Original DedDrop logo modified; refuse connected export");
if(!geometryStatus.includes("V3_CONNECTED"))throw Error("Not using active V3 connected source");
if(worldBoxes.some(b=>b.id.startsWith("stair.upper.")||b.id.startsWith("shaft.")||b.id.startsWith("hq.desk.")))throw Error("Legacy staircase or HQ proxy still in active world");
const stairs=worldBoxes.filter(b=>b.id.startsWith("stair.v3."));
if(stairs.length<100||worldBoxes.filter(b=>b.id.startsWith("stair.v3.upper.tread.")).length!==14||worldBoxes.filter(b=>b.id.startsWith("stair.v3.lower.tread.")).length!==14)throw Error("Detailed stair V3 missing full flights");
const schedule=openings.map(o=>({id:o.id,wall:o.wall,centerMeters:o.center,widthMeters:o.width,heightMeters:o.height,depthMeters:o.depth,approved:true}));
const result={
 schema:"deddrop.m2.connected-world-source.v3",
 status:"M2_OWNER_ACCEPTED_MOBILE_WALKTHROUGH_FORM_AND_FINAL_RUNTIME_UNVERIFIED",
 date:"2026-10-20",
 sourcePath:sourceFile,
 sourceGeometrySha256,
 logoSha256:brandSha,
 coordinateSystem:"Y_UP_METERS",
 stair,
 shelf,
 openings:schedule,
 boxes:[
   ...worldBoxes,
   {id:"bookstore.review-only.hidden-shelf-closed",zone:"bookshop",position:shelf.closed,size:shelf.size,surface:"wood",role:"prop",collision:false},
 ],
 gates:{design:"M2_OWNER_ACCEPTED_DEC_024",form:"PENDING",runtime:"PENDING"},
 note:"All collidable browser boxes and one additional visual-only closed shelf pose for Blender. Do not add duplicate shelf to browser or treat GLB as a validated collider source."
};
const out="production/generated/m2-pair/connected-world-source-v3.json";
mkdirSync(dirname(out),{recursive:true});
writeFileSync(out,JSON.stringify(result,null,2)+"\n");
process.stdout.write(JSON.stringify({out,sourceSha256:sourceGeometrySha256,stairBlocks:stairs.length,boxes:result.boxes.length,openingCount:schedule.length})+"\n");
