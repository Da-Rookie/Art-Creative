import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { spawn, worldBoxes } from "../src/world/layout";
import { runtimeAssetManifest } from "../src/world/RuntimeGlbAssets";
import { structuralShellBoxes, structuralShellSummary } from "../src/world/structural-shell";

const readSource = (path: string): string =>
  readFileSync(new URL(path, import.meta.url), "utf8");

const worldSource = readSource("../src/world/World.tsx");
const runtimeAssetsSource = readSource("../src/world/RuntimeGlbAssets.tsx");
const shelfSource = readSource("../src/world/SecretShelf.tsx");
const structuralShellSource = readSource("../src/world/StructuralShell.tsx");

describe("runtime scene visual/physics wiring", () => {
  it("uses the reviewed GLB scene without mounting the temporary art overlay", () => {
    expect(worldSource).toContain('<RuntimeGlbAssets quality={assetQuality} />');
    expect(worldSource).toContain('const assetQuality = fullDetailReview ? "high" : quality;');
    expect(worldSource).not.toContain("ArtDirectionPass");
    for (const asset of [
      "bookstore",
      "facade",
      "stairs",
      "hq",
    ]) {
      expect(runtimeAssetsSource).toContain(
        `/assets/deddrop/runtime/${asset}-high.glb`,
      );
    }
  });

  it("keeps full-detail asset review separate from the GPU graphics preset", () => {
    const sessionSource = readSource("../src/game/runtime.ts");
    const appSource = readSource("../src/app/App.tsx");
    expect(sessionSource).toContain("fullDetailReview: true");
    expect(appSource).toContain("Full-detail asset review");
    expect(appSource).toContain("fullDetailReview: e.target.checked");
    expect(worldSource).toContain("const preset = qualityPresets[quality];");
    expect(worldSource).toContain("const assetQuality = fullDetailReview ? \"high\" : quality;");
    expect(shelfSource).toContain("const assetQuality = fullDetailReview ? \"high\" : quality;");
    expect(shelfSource).toContain("<RuntimeShelfGlb quality={assetQuality} />");
  });

  it("renders the accepted Bookstore and Stair structural substrate beside detail GLBs", () => {
    expect(worldSource).toContain("<StructuralShell />");
    expect(structuralShellSource).toContain("plaster-v2-base.png");
    expect(structuralShellSource).toContain("parquet-base.png");
    expect(structuralShellSource).toContain("concrete-v2-base.png");
    expect(structuralShellSummary.zones).toEqual(["street", "bookshop", "passage"]);
    expect(structuralShellBoxes.length).toBeGreaterThan(20);
    expect(structuralShellBoxes.every((box) =>
      ["floor", "wall", "ceiling"].includes(box.role),
    )).toBe(true);
    expect(structuralShellBoxes.some((box) => box.id === "shop.floor")).toBe(true);
    expect(structuralShellBoxes.some((box) => box.id === "shop.ceiling")).toBe(true);
    expect(structuralShellBoxes.some((box) => box.zone === "passage" && box.role === "wall")).toBe(true);
    expect(structuralShellBoxes.some((box) => box.zone === "passage" && box.role === "ceiling")).toBe(true);
    // HQ High already includes its concrete substrate; avoid double-rendering it.
    expect(structuralShellBoxes.some((box) => box.zone === "hq")).toBe(false);
  });

  it("mounts world colliders directly on the fixed Rapier body from layout data", () => {
    expect(worldSource).toContain(
      '<RigidBody type="fixed" colliders={false} name="deddrop-world-colliders">',
    );
    expect(worldSource).toContain("<CuboidCollider");
    expect(worldSource).toContain("position={box.position}");
    expect(worldSource).toContain("box.size[0] / 2");
    expect(worldSource).toContain("box.size[1] / 2");
    expect(worldSource).toContain("box.size[2] / 2");
  });

  it("keeps the sliding shelf GLB and its collider under the same kinematic body", () => {
    expect(shelfSource).toContain('type="kinematicPosition"');
    expect(shelfSource).toContain("<CuboidCollider");
    expect(shelfSource).toContain("shelf.size[0] / 2");
    expect(shelfSource).toContain('<RuntimeShelfGlb quality={quality} />');
  });


  it("keeps the Bookstore floor at the approved world elevation with a live collision contract", () => {
    const floor = worldBoxes.find((box) => box.id === "shop.floor");
    expect(floor).toBeDefined();
    expect(floor!.role).toBe("floor");
    expect(floor!.collision).toBe(true);
    expect(floor!.size[0]).toBe(12);
    expect(floor!.size[2]).toBe(18);
    expect(floor!.position[1] + floor!.size[1] / 2).toBeCloseTo(0, 6);
    // Capsule half-height + radius = 0.90m; spawn is slightly above the floor.
    expect(spawn[1]).toBeGreaterThan(0.9);
    expect(spawn[2]).toBeLessThan(0);
  });

  it("verifies every runtime GLB tier against the committed manifest and SHA-256", () => {
    const manifest = JSON.parse(
      readFileSync(new URL("../public/assets/deddrop/runtime/manifest.json", import.meta.url), "utf8"),
    ) as {
      assets: Array<{ uri: string; bytes: number; sha256: string; id: string; tier: string }>;
    };
    const runtimeUrls = new Set<string>(
      Object.values(runtimeAssetManifest).flatMap((tiers) => Object.values(tiers)),
    );
    expect(manifest.assets).toHaveLength(15);
    for (const asset of manifest.assets) {
      expect(runtimeUrls.has(asset.uri)).toBe(true);
      const bytes = readFileSync(new URL(`../public${asset.uri}`, import.meta.url));
      expect(bytes.byteLength).toBe(asset.bytes);
      expect(createHash("sha256").update(bytes).digest("hex")).toBe(asset.sha256);
    }
  });

  it("keeps HQ practical lighting localized and avoids a broad magenta wash", () => {
    expect(worldSource).not.toContain('color="#d693c3"');
    expect(worldSource).not.toContain("intensity={95}");
    expect(worldSource).not.toContain("intensity={75}");
    expect(worldSource).toContain('color="#caa979"');
    expect(worldSource).toContain('color="#91b5ba"');
    expect(worldSource).toContain("emissiveIntensity={0.25}");
  });
});
