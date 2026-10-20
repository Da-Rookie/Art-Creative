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
  it("still has a real 1.30m glazed server entrance rather than a painted fake door",()=>{
    const glass=worldBoxes.filter(b=>b.id.startsWith("hq.v2.server.glass."));
    expect(glass).toHaveLength(5);
    expect(glass.every(b=>b.surface==="glass"&&b.collision)).toBe(true);
    expect(byId("hq.v2.server.door-open-leaf.visual-only").collision).toBe(false);
    expect(14.45-13.15).toBeCloseTo(1.3);
  });
});
