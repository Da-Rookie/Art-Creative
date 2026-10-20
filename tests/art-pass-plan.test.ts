import { describe, expect, it } from "vitest";
import { worldBoxes } from "../src/world/layout";
import {
  buildArtDirectionPlan,
  countDetailInstances,
  DETAIL_BUDGET,
} from "../src/world/art-pass-plan";

describe("reversible M4 art-direction prototype", () => {
  it("keeps the shared physics and architectural contracts untouched", () => {
    const baseline = JSON.stringify(worldBoxes);
    for (const quality of ["low", "medium", "high"] as const) {
      buildArtDirectionPlan(quality);
      expect(JSON.stringify(worldBoxes)).toBe(baseline);
    }
  });

  it("increases detail predictably without breaking the instance budgets", () => {
    const low = buildArtDirectionPlan("low");
    const medium = buildArtDirectionPlan("medium");
    const high = buildArtDirectionPlan("high");
    const counts = [low, medium, high].map(countDetailInstances);
    expect(counts[0]).toBeGreaterThan(0);
    expect(counts[0]).toBeLessThan(counts[1]);
    expect(counts[1]).toBeLessThan(counts[2]);
    expect(counts[0]).toBeLessThanOrEqual(DETAIL_BUDGET.low);
    expect(counts[1]).toBeLessThanOrEqual(DETAIL_BUDGET.medium);
    expect(counts[2]).toBeLessThanOrEqual(DETAIL_BUDGET.high);
    expect(low.length).toBeLessThanOrEqual(6);
    expect(high.length).toBeLessThanOrEqual(6);
  });

  it("never emits negative scales, nonfinite matrices or nondeterministic plans", () => {
    for (const quality of ["low", "medium", "high"] as const) {
      const plan = buildArtDirectionPlan(quality);
      expect(buildArtDirectionPlan(quality)).toEqual(plan);
      for (const family of plan) {
        expect(family.pieces.length).toBeGreaterThan(0);
        for (const item of family.pieces) {
          expect([...item.position, ...item.size].every(Number.isFinite)).toBe(true);
          expect(item.size.every((value) => value > 0)).toBe(true);
        }
      }
    }
  });

  it("preserves the original P0 logo and physical passage implementation", () => {
    expect(worldBoxes.some((box) => box.id.startsWith("hq"))).toBe(true);
    expect(worldBoxes.some((box) => box.id.startsWith("stair"))).toBe(true);
    expect(buildArtDirectionPlan("medium").every((family) => !("collision" in family))).toBe(true);
  });
});
