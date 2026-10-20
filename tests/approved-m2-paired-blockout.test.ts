import { describe, expect, it } from "vitest";
import bookshop from "../production/rooms/bookshop/design/bookstore-v3-layout-proposal.json";
import hq from "../production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json";
import { geometryStatus, openings, worldBoxes } from "../src/world/layout";

function intersects(
  box: { position: number[]; size: number[] },
  x: readonly number[],
  z: readonly number[],
): boolean {
  return box.position[0] - box.size[0] / 2 < x[1] - 1e-4
    && box.position[0] + box.size[0] / 2 > x[0] + 1e-4
    && box.position[2] - box.size[2] / 2 < z[1] - 1e-4
    && box.position[2] + box.size[2] / 2 > z[0] + 1e-4;
}

describe("owner-approved M2 paired-room blockout", () => {
  const bookBoxes = worldBoxes.filter((b) => b.id.startsWith("bookstore.v3."));
  const hqBoxes = worldBoxes.filter(
    (b) => b.id.startsWith("hq.v2.") && !b.id.startsWith("hq.v2.server."),
  );

  it("uses the approved V3/V2 anchors instead of historical furniture proxies", () => {
    expect(geometryStatus).toContain("M2_OWNER_APPROVED");
    expect(bookshop.status).toContain("OWNER_APPROVED");
    expect(hq.status).toContain("OWNER_APPROVED");
    expect(bookshop.fixtures).toHaveLength(20);
    expect(hq.fixtures).toHaveLength(29);
    expect(bookBoxes).toHaveLength(20);
    expect(hqBoxes).toHaveLength(28); // LOGO-01 is the immutable IdentityWall plane
    expect(new Set(bookBoxes.map((b) => b.id)).size).toBe(20);
    expect(new Set(hqBoxes.map((b) => b.id)).size).toBe(28);
    for (const fixture of bookshop.fixtures) {
      const cube = bookBoxes.find((b) => b.id === `bookstore.v3.${fixture.id}`)!;
      expect(cube.position[0]).toBe(fixture.center[0]);
      expect(cube.position[2]).toBe(fixture.center[1]);
      expect(cube.size).toEqual([fixture.footprint[0], fixture.height, fixture.footprint[1]]);
      expect(cube.collision).toBe(fixture.collision);
    }
    for (const fixture of hq.fixtures.filter((f) => f.id !== "LOGO-01")) {
      const cube = hqBoxes.find((b) => b.id === `hq.v2.${fixture.id}`)!;
      expect(cube.position[0]).toBe(fixture.centerXZ[0]);
      expect(cube.position[2]).toBe(fixture.centerXZ[1]);
      expect(cube.size).toEqual([
        fixture.footprintM[0], fixture.proposedHeightM, fixture.footprintM[1],
      ]);
    }
    expect(worldBoxes.some((b) => b.id.startsWith("shop.bookcase"))).toBe(false);
    expect(worldBoxes.some((b) => b.id.startsWith("hq.desk."))).toBe(false);
  });

  it("keeps corridors, checkout queue and secret shelf sweep clear", () => {
    for (const zone of bookshop.zones.filter((z) => z.kind === "keep-clear" || z.kind === "dynamic-exclusion")) {
      const intrusions = bookBoxes.filter((b) => b.collision && intersects(b, zone.bounds.x, zone.bounds.z));
      expect(intrusions.map((b) => b.id), zone.id).toEqual([]);
    }
    for (const band of hq.protectedBands.filter(
      (z) => z.kind === "main-circulation" || z.kind === "landing",
    )) {
      const intrusions = hqBoxes.filter((b) => b.collision && intersects(b, band.x, band.z));
      expect(intrusions.map((b) => b.id), band.id).toEqual([]);
    }
    expect(openings.map((o) => o.id)).toEqual([
      "OP-EXT-01", "OP-EXT-02", "OP-EXT-03", "OP-SEC-01", "OP-HQ-01",
    ]);
    expect(worldBoxes.some((b) => b.id.startsWith("stair.upper.tread."))).toBe(true);
    expect(worldBoxes.some((b) => b.id.startsWith("stair.lower.tread."))).toBe(true);
  });

  it("builds solid glazed server walls but leaves a true 1.30m doorway void", () => {
    const glass = worldBoxes.filter((b) => b.id.startsWith("hq.v2.server.glass."));
    expect(glass).toHaveLength(5); // two west leaves, overhead, north and south
    expect(glass.every((b) => b.surface === "glass" && b.collision)).toBe(true);
    const open = worldBoxes.find((b) => b.id === "hq.v2.server.door-open-leaf.visual-only");
    expect(open).toBeDefined();
    expect(open?.collision).toBe(false);
    const low = 13.15;
    const high = 14.45;
    expect(high - low).toBeCloseTo(1.3);
    for (const b of glass) {
      const inDoorway = intersects(b, [6.20, 6.30], [low + 0.01, high - 0.01]);
      if (inDoorway) expect(b.position[1] - b.size[1] / 2).toBeGreaterThan(-5.2 + 2.4 - 0.01);
    }
  });

  it("is a blockout candidate, not authorization for full-detail production", () => {
    expect(hq.ownerApproval?.authorizes).toMatch(/blockout/i);
    expect(bookshop.ownerReview.approvalDecisionId).toBe("DEC-021");
    expect(worldBoxes.filter((b) => b.id === "bookstore.v3.ENT-01").every((b) => !b.collision)).toBe(true);
  });
});
