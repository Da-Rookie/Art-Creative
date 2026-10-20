import type {
  Collider,
  KinematicCharacterController,
  RigidBody,
  World,
} from "@dimforge/rapier3d-compat";
import { controllerConfig as c } from "./config";
export interface MoveIntent {
  x: number;
  z: number;
  run: boolean;
}
export interface Motion {
  vx: number;
  vz: number;
  vy: number;
  grounded: boolean;
  speed: number;
  heading: number;
}
export function newMotion(): Motion {
  return { vx: 0, vz: 0, vy: 0, grounded: false, speed: 0, heading: 0 };
}
export function configureController(world: World) {
  const cc = world.createCharacterController(c.offset);
  cc.enableAutostep(c.stepHeight, c.stepWidth, false);
  cc.enableSnapToGround(c.groundSnap);
  cc.setMaxSlopeClimbAngle(Math.PI / 4);
  cc.setMinSlopeSlideAngle(Math.PI / 3);
  cc.setSlideEnabled(true);
  return cc;
}
function approach(a: number, b: number, d: number) {
  return a < b ? Math.min(b, a + d) : Math.max(b, a - d);
}
/** Shared by browser and Rapier integration tests. No render delta or position teleport. */
export function moveCharacter(
  body: RigidBody,
  collider: Collider,
  cc: KinematicCharacterController,
  motion: Motion,
  input: MoveIntent,
  dt = c.dt,
) {
  const len = Math.hypot(input.x, input.z),
    speed = input.run ? c.runSpeed : c.walkSpeed;
  const nx = len > 0 ? input.x / Math.max(1, len) : 0,
    nz = len > 0 ? input.z / Math.max(1, len) : 0;
  const accel = (len > 0 ? c.acceleration : c.deceleration) * dt;
  // Vector acceleration preserves camera-direction symmetry and diagonal speed.
  const tx = nx * speed,
    tz = nz * speed,
    diff = Math.hypot(tx - motion.vx, tz - motion.vz);
  if (diff <= accel) {
    motion.vx = tx;
    motion.vz = tz;
  } else {
    motion.vx += ((tx - motion.vx) / diff) * accel;
    motion.vz += ((tz - motion.vz) / diff) * accel;
  }
  motion.vy = motion.grounded
    ? -0.5
    : Math.max(-20, motion.vy - c.gravity * dt);
  cc.computeColliderMovement(
    collider,
    { x: motion.vx * dt, y: motion.vy * dt, z: motion.vz * dt },
    undefined,
    undefined,
    (col) => col.parent()?.handle !== body.handle && !col.isSensor(),
  );
  const delta = cc.computedMovement(),
    p = body.translation();
  body.setNextKinematicTranslation({
    x: p.x + delta.x,
    y: p.y + delta.y,
    z: p.z + delta.z,
  });
  motion.grounded = cc.computedGrounded();
  motion.speed = Math.hypot(delta.x, delta.z) / dt;
  if (motion.speed > 0.05) {
    const heading = Math.atan2(delta.x, delta.z);
    const difference = Math.atan2(
      Math.sin(heading - motion.heading),
      Math.cos(heading - motion.heading),
    );
    motion.heading += approach(0, difference, Math.PI * 3 * dt);
  }
  return delta;
}
