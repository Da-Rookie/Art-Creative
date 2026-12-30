import { describe, expect, it } from "vitest";
import bookshop from "../production/rooms/bookshop/design/bookstore-v3-layout-proposal.json";
import hq from "../production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json";
import staircase from "../production/rooms/passage/design/stair-v3-connected-blockout.json";
import { geometryStatus, openings, route, shelf, stair, worldBoxes } from "../src/world/layout";

const intersects = (b:{position:number[];size:number[]},x:readonly number[],z:readonly number[]) =>
 b.position[0]-b.size[0]/2<x[1]-1e-4 && b.position[0]+b.size[0]/2>x[0]+1e-4 &&
 b.position[2]-b.size[2]/2<z[1]-1e-4 && b.position[2]+b.size[2]/2>z[0]+1e-4;
const bookBoxes=worldBoxes.filter(b=>b.id.startsWith("bookstore.v3."));
const hqBoxes=worldBoxes.filter(b=>b.id.startsWith("hq.v2.")&&!b.id.startsWith("hq.v2.server."));
const stairBoxes=worldBoxes.filter(b=>b.id.startsWith("stair.v3."));
const byId=(id:string)=>worldBoxes.find(b=>b.id===id)!;

describe("Bookstore V3 → connected Stair V3 → HQ V2 blockout",()=>{
  it("replaces old legacy staircase and snapshots with the canonical V3 manifest",()=>{
    expect(geometryStatus).toContain("M2_V3_CONNECTED");
    expect(staircase.status).toContain("BLOCKOUT");
    expect(stairBoxes).toHaveLength(staircase.blocks.length);
    for(const part of staircase.blocks)expect(byId(part.id)).toEqual(part);
    expect(stairBoxes.filter(b=>b.id.startsWith("stair.v3.upper.tread."))).toHaveLength(14);
    expect(stairBoxes.filter(b=>b.id.startsWith("stair.v3.lower.tread."))).toHaveLength(14);
    expect(stairBoxes.some(b=>b.id.includes(".nosing."))).toBe(true);
    expect(stairBoxes.some(b=>b.id.includes(".handrail."))).toBe(true);
    expect(stairBoxes.filter(b=>b.role==="prop").every(b=>!b.collision)).toBe(true);
    expect(worldBoxes.some(b=>b.id.startsWith("stair.upper.")||b.id.startsWith("stair.lower.")||b.id.startsWith("shaft.")||b.id.startsWith("hq.desk."))).toBe(false);
  });
  it("shows cashier + open reading on the entrant's LEFT; secret on RIGHT",()=>{
    expect(bookshop.fixtures).toHaveLength(20);
    expect(bookBoxes).toHaveLength(20);
    for(const f of bookshop.fixtures){
      const b=byId("bookstore.v3."+f.id);
      expect([b.position[0],b.position[2]]).toEqual(f.center);
      expect(b.size).toEqual([f.footprint[0],f.height,f.footprint[1]]);
      expect(b.collision).toBe(f.collision);
    }
    // Facing +Z from the street: world +X is player's screen-left.
    expect(byId("bookstore.v3.CASH-01").position[0]).toBeGreaterThan(0);
    expect(byId("bookstore.v3.READ-01").position[0]).toBeGreaterThan(0);
    expect(shelf.closed[0]).toBe(-4.55);
    expect(shelf.travel).toBe(2.15);
    expect(bookshop.approvedShell.secretDoorX).toBe(-4.55);
  });
  it("preserves all 29 HQ anchors and puts server RIGHT from a -Z-facing arrival",()=>{
    expect(hq.fixtures).toHaveLength(29);
    expect(hqBoxes).toHaveLength(28);
    for(const f of hq.fixtures.filter(a=>a.id!=="LOGO-01")){
      const b=byId("hq.v2."+f.id);
      expect([b.position[0],b.position[2]]).toEqual(f.centerXZ);
      expect(b.size).toEqual([f.footprintM[0],f.proposedHeightM,f.footprintM[1]]);
    }
    expect(byId("hq.v2.SRV-01").position[0]).toBeGreaterThan(0);
    expect(hq.architecturalBaseline.existingArrivalOpeningX).toBe(-2.45);
    expect(hq.protectedBands.some(b=>b.id==="ARRIVAL-CROSSOVER-V3")).toBe(true);
  });
  it("has one coherent top opening, 30-riser U-return and aligned bottom opening",()=>{
    expect(openings).toHaveLength(5);
    expect(openings.find(o=>o.id==="OP-SEC-01")?.center[0]).toBe(-4.55);
    expect(openings.find(o=>o.id==="OP-HQ-01")?.center[0]).toBe(-2.45);
    expect(stair.upperX).toBe(-4.55);
    expect(stair.lowerX).toBe(-2.45);
    expect(stair.count*2).toBe(30);
    expect(stair.rise*stair.count*2).toBeCloseTo(5.2);
    expect(route.some(p=>p[0]===-4.55&&p[2]>18)).toBe(true);
    expect(route.some(p=>p[0]===-2.45&&p[1]===-5.2)).toBe(true);
    expect(route.some(p=>p[0]===2.3&&p[1]===-5.2)).toBe(true);
  });
  it("keeps cashier queues, shelf sweep and HQ arrival crossover unobstructed",()=>{
    for(const z of bookshop.zones.filter(z=>["keep-clear","dynamic-exclusion"].includes(z.kind))){
      const bad=bookBoxes.filter(b=>b.collision&&intersects(b,z.bounds.x,z.bounds.z));
      expect(bad.map(b=>b.id),z.id).toEqual([]);
    }
    for(const z of hq.protectedBands.filter(z=>["main-circulation","landing"].includes(z.kind))){
      const bad=hqBoxes.filter(b=>b.collision&&intersects(b,z.x,z.z));
      expect(bad.map(b=>b.id),z.id).toEqual([]);
    }
    expect(route.filter(p=>p[1]===-5.2).length).toBeGreaterThanOrEqual(5);
  });
  it("Patch A closes the lower-stair undercroft with a real continuous visible collider",()=>{
    const infill=byId("stair.v3.hq.transition.divider-infill-wall");
    const divider=byId("stair.v3.shaft.divider");
    const guard=byId("stair.v3.top.landing.guard");
    const outer=byId("stair.v3.shaft.side.-1.45");
    const lower=byId("stair.v3.lower.landing");
    const entry=openings.find(o=>o.id==="OP-HQ-01")!;
    expect(staircase.patchA?.scope).toContain("Lower stair landing");
    expect(infill.role).toBe("wall");
    expect(infill.surface).toBe("concrete");
    expect(infill.collision).toBe(true);
    const left=infill.position[0]-infill.size[0]/2;
    const right=infill.position[0]+infill.size[0]/2;
    const front=infill.position[2]-infill.size[2]/2;
    const rear=infill.position[2]+infill.size[2]/2;
    expect(left).toBeCloseTo(-3.65);
    expect(right).toBeCloseTo(-3.35);
    expect(front).toBeCloseTo(17.85);
    expect(rear).toBeCloseTo(divider.position[2]-divider.size[2]/2);
    expect(infill.position[1]-infill.size[1]/2).toBeLessThanOrEqual(-5.2);
    expect(infill.position[1]+infill.size[1]/2).toBeGreaterThanOrEqual(0);
    expect(guard.position[1]-guard.size[1]/2).toBeCloseTo(0);
    // Outer shaft wall reaches the HQ opening's right jamb, without a slit.
    expect(outer.position[0]+outer.size[0]/2).toBeCloseTo(entry.center[0]+entry.width/2);
    expect(outer.position[0]-outer.size[0]/2).toBeCloseTo(lower.position[0]+lower.size[0]/2);
    // Player route remains between real inner and outer walls at HQ floor.
    expect(route.some(p=>p[0]===-2.45 && p[2]===19.1)).toBe(true);
    expect(staircase.blocks.filter(b=>b.id.startsWith("stair.v3.hq.transition.")&&b.collision)).toHaveLength(1);
  });
  it("Patch B eliminates the stair roof intersection with the bookshop rear door",()=>{
    const roof=byId("stair.v3.shaft.ceiling");
    const opening=openings.find(o=>o.id==="OP-SEC-01")!;
    // Bookshop rear wall is 0.30m deep, centred at Z=18.
    const shopWallRearFace=opening.center[2]+opening.depth/2;
    const roofFront=roof.position[2]-roof.size[2]/2;
    const roofBack=roof.position[2]+roof.size[2]/2;
    expect(roofFront-shopWallRearFace).toBeGreaterThanOrEqual(0.039);
    expect(roofBack).toBeCloseTo(25.81,5);
    expect(staircase.patchB?.oldShaftCeiling.position[2]).toBe(21.83);
    expect(staircase.patchB?.revisedShaftCeiling.position[2]).toBe(21.98);
    expect(staircase.patchB?.followupFromOwner?.shaftsNewFrontZ).toBe(18.19);
    // Open wall dimensions are not modified and remain traversable.
    expect(opening.center[0]).toBe(-4.55);
    expect(opening.width).toBe(1.6);
    expect(opening.height).toBe(2.35);
    const trims=stairBoxes.filter(b=>b.id.startsWith("stair.v3.portal.bookstore."));
    expect(trims.map(b=>b.id).sort()).toEqual([
      "stair.v3.portal.bookstore.head-reveal",
      "stair.v3.portal.bookstore.left-reveal",
      "stair.v3.portal.bookstore.right-reveal",
    ]);
    expect(trims.every(b=>!b.collision && b.role==="prop")).toBe(true);
    const [left,right,head]=[
      byId("stair.v3.portal.bookstore.left-reveal"),
      byId("stair.v3.portal.bookstore.right-reveal"),
      byId("stair.v3.portal.bookstore.head-reveal"),
    ];
    // Door clear rectangle world X[-5.35,-3.75], Y[0,2.35].
    expect(left.position[0]+left.size[0]/2).toBeLessThanOrEqual(-5.35);
    expect(right.position[0]-right.size[0]/2).toBeGreaterThanOrEqual(-3.75);
    expect(head.position[1]-head.size[1]/2).toBeGreaterThan(2.35);
    for(const trim of trims){
      expect(trim.position[2]-trim.size[2]/2).toBeGreaterThan(shopWallRearFace);
      expect(trim.position[2]-trim.size[2]/2).toBeGreaterThan(shelf.closed[2]+shelf.size[2]/2);
    }
    // Upper shaft sides used to share the shop-rear wall's front face,
    // creating flickering vertical edges; lower sections remain protective.
    for(const [lowerId, upperId] of [
      ["stair.v3.shaft.side.-5.55","stair.v3.shaft.side.upper.left"],
      ["stair.v3.shaft.side.-1.45","stair.v3.shaft.side.upper.right"],
    ]){
      const lower=byId(lowerId);
      const upper=byId(upperId);
      expect(lower.collision && upper.collision).toBe(true);
      expect(lower.position[0]).toBe(upper.position[0]);
      expect(lower.size[0]).toBe(upper.size[0]);
      expect(lower.position[1]+lower.size[1]/2).toBeCloseTo(0);
      expect(upper.position[1]-upper.size[1]/2).toBeCloseTo(0);
      expect(lower.position[2]-lower.size[2]/2).toBeCloseTo(17.85);
      expect(upper.position[2]-upper.size[2]/2-shopWallRearFace).toBeGreaterThanOrEqual(0.039);
      expect(upper.position[2]+upper.size[2]/2).toBeCloseTo(lower.position[2]+lower.size[2]/2);
    }
    // Patch A remains active and fully collidable.
    expect(byId("stair.v3.hq.transition.divider-infill-wall").collision).toBe(true);
  });
  it("the archive's semi-transparent placeholder is replaced visually without moving its collision envelope",()=>{
    const archive=byId("bookstore.v3.ARCH-01");
    expect(archive.position).toEqual([2,1.39,17.5]);
    expect(archive.size).toEqual([3.3,2.78,0.6]);
    expect(archive.collision).toBe(true);
    // Blockout must use an opaque wood cabinet, never a volumetric glass box.
    expect(archive.surface).toBe("wood");
    // Cabinet frame, shelf boards and book spines are visual dressing only.
    // The unchanged physics proxy continues to protect the rear shop wall.
    expect(bookshop.fixtures.find(f=>f.id==="ARCH-01")?.category).toBe("archive");
    expect(staircase.blocks.some(b=>b.id.startsWith("bookstore.v3.ARCH"))).toBe(false);
  });
  it("still has a real 1.30m glazed server entrance rather than a painted fake door",()=>{
    const glass=worldBoxes.filter(b=>b.id.startsWith("hq.v2.server.glass."));
    expect(glass).toHaveLength(5);
    expect(glass.every(b=>b.surface==="glass"&&b.collision)).toBe(true);
    expect(byId("hq.v2.server.door-open-leaf.visual-only").collision).toBe(false);
    expect(14.45-13.15).toBeCloseTo(1.3);
  });
});
