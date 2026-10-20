import { describe, expect, it } from "vitest";
import staircase from "../production/rooms/passage/design/stair-v3-connected-blockout.json";
import { openings, route, shelf, worldBoxes, type Box } from "../src/world/layout";

const byId = (id: string): Box => {
  const box = worldBoxes.find((entry) => entry.id === id);
  if (!box) throw new Error(`Missing blockout part: ${id}`);
  return box;
};
const span = (box: Box, axis: 0 | 1 | 2): [number, number] => [
  box.position[axis] - box.size[axis] / 2,
  box.position[axis] + box.size[axis] / 2,
];
const volumeOverlaps = (a: Box, b: Box): boolean =>
  ([0, 1, 2] as const).every(
    (axis) =>
      Math.min(span(a, axis)[1], span(b, axis)[1]) -
        Math.max(span(a, axis)[0], span(b, axis)[0]) >
      0.00001,
  );

describe("Stair roof enclosure + street facade edge hotfix", () => {
  it("makes both central stair walls ceiling height, without covering the bookcase door", () => {
    const divider = byId("stair.v3.shaft.divider");
    const upper = byId("stair.v3.top.landing.guard");
    const roof = byId("stair.v3.shaft.ceiling");
    const antiFall = byId("stair.v3.hq.transition.divider-infill-wall");
    const secret = openings.find((o) => o.id === "OP-SEC-01")!;
    expect(staircase.patchD?.collision).toBe(true);
    expect(divider.role).toBe("wall");
    expect(upper.role).toBe("wall");
    expect(divider.surface).toBe("concrete");
    expect(upper.surface).toBe("concrete");
    expect(divider.collision).toBe(true);
    expect(upper.collision).toBe(true);
    expect(antiFall.collision).toBe(true);
    expect(span(divider, 1)[0]).toBeCloseTo(-5.2);
    expect(span(divider, 1)[1]).toBeCloseTo(span(roof, 1)[0]);
    expect(span(upper, 1)).toEqual([0, 3.2]);
    expect(span(upper, 2)[1]).toBeCloseTo(span(divider, 2)[0]);
    expect(span(upper, 2)[0]).toBeCloseTo(span(roof, 2)[0]);
    expect(span(antiFall, 1)[1]).toBeCloseTo(span(upper, 1)[0]);
    expect(span(antiFall, 2)[1]).toBeCloseTo(span(divider, 2)[0]);
    expect(upper.position[0]).toBeCloseTo(divider.position[0]);
    expect(upper.size[0]).toBeCloseTo(divider.size[0]);
    // Door is X[-5.35,-3.75]; divider stays outside the 1.60m aperture.
    expect(span(upper, 0)[0]).toBeGreaterThan(secret.center[0] + secret.width / 2);
    expect(secret.width).toBe(1.6);
    expect(shelf.travel).toBe(2.15);
    expect(route.some((p) => p[0] === -2.45 && p[1] === -5.2)).toBe(true);
  });

  it("eliminates duplicate coplanar storefront end faces at BOTH building edges", () => {
    const sides = [-6.15, 6.15].map((x) => byId(`shop.side.${x}`));
    const front = worldBoxes.filter((b) =>
      b.id.startsWith("shop.front.") && !b.id.startsWith("shop.front.corner-endcap."),
    );
    const rear = worldBoxes.filter((b) => b.id.startsWith("shop.rear."));
    expect(front.length).toBeGreaterThan(5);
    expect(rear.length).toBeGreaterThan(3);
    for (const structural of [...front, ...rear]) {
      expect(span(structural, 0)[0]).toBeGreaterThanOrEqual(-6.000001);
      expect(span(structural, 0)[1]).toBeLessThanOrEqual(6.000001);
      for (const side of sides) expect(volumeOverlaps(structural, side)).toBe(false);
    }
    for (const sign of ["left", "right"] as const) {
      const cap = byId(`shop.front.corner-endcap.${sign}`);
      const side = byId(`shop.side.${sign === "left" ? -6.15 : 6.15}`);
      expect(cap.collision).toBe(false);
      expect(cap.surface).toBe("green");
      expect(cap.size).toEqual([0.3, 4, 0.035]);
      expect(span(cap, 2)[1]).toBeLessThan(span(side, 2)[0] - 0.004);
      expect(span(cap, 0)).toEqual(span(side, 0));
    }
  });

  it("never edits the five apertures, HQ entry or accepted lower-stair fall guard", () => {
    expect(openings).toHaveLength(5);
    expect(openings.find((o) => o.id === "OP-HQ-01")?.center).toEqual([-2.45, -3.95, 18]);
    expect(byId("stair.v3.hq.transition.divider-infill-wall").collision).toBe(true);
    expect(byId("stair.v3.shaft.side.-1.45").collision).toBe(true);
    expect(staircase.blocks.filter((b) => b.id.startsWith("stair.v3."))).toHaveLength(208);
  });
});
