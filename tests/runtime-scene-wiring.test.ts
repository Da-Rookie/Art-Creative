import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";

const readSource = (path: string): string =>
  readFileSync(new URL(path, import.meta.url), "utf8");

const worldSource = readSource("../src/world/World.tsx");
const runtimeAssetsSource = readSource("../src/world/RuntimeGlbAssets.tsx");
const shelfSource = readSource("../src/world/SecretShelf.tsx");

describe("runtime scene visual/physics wiring", () => {
  it("uses the reviewed GLB scene without mounting the temporary art overlay", () => {
    expect(worldSource).toContain('<RuntimeGlbAssets quality={quality} />');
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

  it("keeps HQ practical lighting localized and avoids a broad magenta wash", () => {
    expect(worldSource).not.toContain('color="#d693c3"');
    expect(worldSource).not.toContain("intensity={95}");
    expect(worldSource).not.toContain("intensity={75}");
    expect(worldSource).toContain('color="#caa979"');
    expect(worldSource).toContain('color="#91b5ba"');
    expect(worldSource).toContain("emissiveIntensity={0.25}");
  });
});
