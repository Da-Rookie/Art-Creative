import { beforeAll, describe, it, expect } from "vitest";
import RAPIER from "@dimforge/rapier3d-compat";
import {
  worldBoxes,
  route,
  shelf,
  spawn,
  openings,
  logo,
} from "../src/world/layout";
import {
  configureController,
  moveCharacter,
  newMotion,
} from "../src/game/movement";
import { controllerConfig as c } from "../src/game/config";
import { shelfX } from "../src/game/mechanism";
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";

beforeAll(async () => {
  await RAPIER.init();
});
function setup(open = true) {
  const world = new RAPIER.World({ x: 0, y: -9.81, z: 0 });
  world.timestep = c.dt;
  for (const b of worldBoxes.filter((b) => b.collision))
    world.createCollider(
      RAPIER.ColliderDesc.cuboid(
        b.size[0] / 2,
        b.size[1] / 2,
        b.size[2] / 2,
      ).setTranslation(...b.position),
    );
  const door = world.createRigidBody(
    RAPIER.RigidBodyDesc.kinematicPositionBased().setTranslation(
      open ? shelfX(1) : shelfX(0),
      shelf.closed[1],
      shelf.closed[2],
    ),
  );
  world.createCollider(
    RAPIER.ColliderDesc.cuboid(
      shelf.size[0] / 2,
      shelf.size[1] / 2,
      shelf.size[2] / 2,
    ),
    door,
  );
  const body = world.createRigidBody(
    RAPIER.RigidBodyDesc.kinematicPositionBased().setTranslation(...spawn),
  );
  const collider = world.createCollider(
    RAPIER.ColliderDesc.capsule(c.halfHeight, c.radius),
    body,
  );
  const controller = configureController(world),
    motion = newMotion();
  world.step();
  function tick(x: number, z: number, run = false) {
    moveCharacter(body, collider, controller, motion, { x, z, run });
    world.step();
  }
  function go(x: number, z: number, run = false) {
    let steps = 0;
    while (
      Math.hypot(body.translation().x - x, body.translation().z - z) > 0.09 &&
      steps < 2400
    ) {
      const p = body.translation(),
        dx = x - p.x,
        dz = z - p.z,
        len = Math.hypot(dx, dz);
      // Slow near each corner; all movement still passes through the shared KCC.
      const strength = Math.min(1, len / 0.45);
      tick((dx / len) * strength, (dz / len) * strength, run);
      steps++;
      if (body.translation().y < -7)
        throw new Error(
          "Fall through at " + JSON.stringify(body.translation()),
        );
    }
    if (steps >= 2400)
      throw new Error(
        "Blocked targeting " +
          JSON.stringify({ x, z, actual: body.translation() }),
      );
    for (let i = 0; i < 30; i++) tick(0, 0);
    return { ...body.translation() };
  }
  return { world, body, collider, controller, motion, door, tick, go };
}
describe("Bookstore floor contact regression", () => {
  it.each([
    [-5.5, 0.5], [-3, 0.5], [0, 0.5], [3, 0.5], [5.5, 0.5],
    [-5.5, 5], [-3, 5], [0, 5], [3, 5], [5.5, 5],
    [-5.5, 9], [-3, 9], [0, 9], [3, 9], [5.5, 9],
    [-5.5, 13], [-3, 13], [0, 13], [3, 13], [5.5, 13],
    [-5.5, 17.5], [-3, 17.5], [0, 17.5], [3, 17.5], [5.5, 17.5],
  ])("supports the operative at x=%s z=%s", (x, z) => {
    const world = new RAPIER.World({ x: 0, y: -9.81, z: 0 });
    world.timestep = c.dt;
    const floor = worldBoxes.find((b) => b.id === "shop.floor");
    expect(floor, "Bookstore structural floor must exist").toBeTruthy();
    expect(floor!.collision, "Bookstore floor must be physical").toBe(true);
    world.createCollider(
      RAPIER.ColliderDesc.cuboid(
        floor!.size[0] / 2,
        floor!.size[1] / 2,
        floor!.size[2] / 2,
      ).setTranslation(...floor!.position),
    );
    const body = world.createRigidBody(
      RAPIER.RigidBodyDesc.kinematicPositionBased().setTranslation(x, 3, z),
    );
    const collider = world.createCollider(
      RAPIER.ColliderDesc.capsule(c.halfHeight, c.radius),
      body,
    );
    const controller = configureController(world);
    const motion = newMotion();
    try {
      for (let i = 0; i < 180; i++) {
        moveCharacter(body, collider, controller, motion, { x: 0, z: 0, run: false });
        world.step();
      }
      expect(body.translation().y, "capsule must settle on the floor").toBeCloseTo(0.915, 1);
      expect(motion.grounded, "character controller must report grounded").toBe(true);
    } finally {
      world.removeCharacterController(controller);
      world.free();
    }
  });
});

describe("actual Rapier geometry and shared movement controller", () => {
  it.each([false, true])("traverses street → HQ → street, run=%s", (run) => {
    const sim = setup();
    try {
      for (let i = 0; i < 60; i++) sim.tick(0, 0);
      expect(sim.body.translation().y).toBeCloseTo(0.915, 1);
      const trace = [];
      for (const [x, y, z] of route.slice(1)) {
        const p = sim.go(x, z, run);
        trace.push(p);
        expect(p.y - 0.9).toBeCloseTo(y, 1);
      }
      expect(trace.at(-1)!.y).toBeLessThan(-4);
      for (const [x, y, z] of [...route].reverse().slice(1)) {
        const p = sim.go(x, z, run);
        expect(p.y - 0.9).toBeCloseTo(y, 1);
      }
      // Keyboard release has a physical braking distance; arrival tolerance includes it.
      expect(Math.abs(sim.body.translation().z + 6)).toBeLessThan(0.4);
    } catch (e) {
      console.error("Physics failure", e);
      throw e;
    } finally {
      sim.world.removeCharacterController(sim.controller);
      sim.world.free();
    }
  });
  it("closed shelf blocks; same collider translated open restores passage", () => {
    const sim = setup(false);
    try {
      sim.go(0, 14.8);
      sim.go(-4.55, 15.7);
      for (let i = 0; i < 180; i++) sim.tick(0, 1, true);
      expect(sim.body.translation().z).toBeLessThan(16.9);
      sim.door.setNextKinematicTranslation({
        x: shelfX(1),
        y: shelf.closed[1],
        z: shelf.closed[2],
      });
      sim.world.step();
      const p = sim.go(-4.55, 19.2);
      expect(p.z).toBeGreaterThan(19);
    } catch (e) {
      console.error("Physics failure", e);
      throw e;
    } finally {
      sim.world.removeCharacterController(sim.controller);
      sim.world.free();
    }
  });
  it("bounds contain the operative and stop motion against a side wall", () => {
    const sim = setup();
    try {
      for (let i = 0; i < 500; i++) sim.tick(1, 0, true);
      expect(sim.body.translation().x).toBeLessThan(8.71);
      const x = sim.body.translation().x;
      for (let i = 0; i < 60; i++) sim.tick(0, 0);
      expect(Math.abs(sim.body.translation().x - x)).toBeLessThan(0.01);
    } catch (e) {
      console.error("Physics failure", e);
      throw e;
    } finally {
      sim.world.removeCharacterController(sim.controller);
      sim.world.free();
    }
  });
  it.each([-0.35, 0, 0.35])(
    "HQ return lane has capsule clearance at x=%s",
    (x) => {
      const sim = setup();
      try {
        // Reach HQ through the actual stairs before probing near-centre parallel routes.
        for (const [rx, , rz] of route.slice(1, 9)) sim.go(rx, rz);
        sim.go(x, 13);
        sim.go(x, 3);
        const back = sim.go(x, 13);
        expect(back.z).toBeGreaterThan(12.5);
      } finally {
        sim.world.removeCharacterController(sim.controller);
        sim.world.free();
      }
    },
  );
  it("Patch A prevents the player escaping under the upper stair at the lower HQ landing", () => {
    const sim = setup();
    try {
      // Real third-person KCC, real world cuboids, and real 30-riser route.
      // No direct player teleport or collider/snapshot mocking.
      for (const [x, , z] of route.slice(1, 8)) sim.go(x, z);
      const onLanding = sim.body.translation();
      expect(onLanding.z).toBeGreaterThan(18);
      expect(onLanding.y).toBeGreaterThan(-4.7);
      for (let i = 0; i < 180; i++) sim.tick(-1, 0, true);
      const blocked = sim.body.translation();
      // Infill's accessible face is x=-3.35. A 0.3m capsule must stop near x=-3.05.
      expect(blocked.x).toBeGreaterThan(-3.16);
      expect(blocked.y).toBeGreaterThan(-4.9);
      // Both doors and the intentional route still work after the impact.
      const insideHq = sim.go(-2.45, 16.85);
      expect(insideHq.z).toBeLessThan(17);
      expect(insideHq.y).toBeGreaterThan(-4.9);
      const returned = sim.go(-2.45, 18.9);
      expect(returned.z).toBeGreaterThan(18.7);
      expect(returned.y).toBeGreaterThan(-4.9);
    } finally {
      sim.world.removeCharacterController(sim.controller);
      sim.world.free();
    }
  });
  it("wall apertures and full original image are traceable", () => {
    expect(openings.find((o) => o.id === "OP-SEC-01")?.width).toBe(1.6);
    expect(logo.width / logo.height).toBeCloseTo(1.79020979);
    expect(
      createHash("sha256")
        .update(readFileSync("public" + logo.url))
        .digest("hex"),
    ).toBe(logo.sha256);
    const shop = worldBoxes.find((b) => b.id === "shop.floor")!,
      hq = worldBoxes.find((b) => b.id === "hq.floor")!;
    expect(hq.position[0] - hq.size[0] / 2).toBeLessThan(
      shop.position[0] - shop.size[0] / 2,
    );
    expect(hq.position[2] + hq.size[2] / 2).toBeGreaterThanOrEqual(
      shop.position[2] + shop.size[2] / 2,
    );
    expect(hq.position[1]).toBeLessThan(shop.position[1] - 5);
  });
});
