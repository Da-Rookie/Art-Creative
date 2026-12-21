import { useRef } from "react";
import {
  CuboidCollider,
  RigidBody,
  useAfterPhysicsStep,
  useBeforePhysicsStep,
  useRapier,
  type RapierRigidBody,
} from "@react-three/rapier";
import { useFrame } from "@react-three/fiber";
import type { Group } from "three";
import { RuntimeShelfGlb } from "./RuntimeGlbAssets";
import { runtime, useSession } from "../game/runtime";
import {
  confirmClearance,
  discover,
  requestOpen,
  shelfX,
  tickMechanism,
} from "../game/mechanism";
import { shelf } from "./layout";
import { controllerConfig } from "../game/config";

export function SecretShelf() {
  const body = useRef<RapierRigidBody>(null),
    visual = useRef<Group>(null);
  const quality = useSession((s) => s.quality);
  const fullDetailReview = useSession((s) => s.fullDetailReview);
  const assetQuality = fullDetailReview ? "high" : quality;
  const { world, rapier } = useRapier();
  useBeforePhysicsStep(() => {
    if (!body.current) return;
    const m = runtime.mechanism,
      p = runtime.position;
    const dx = shelf.target[0] - p.x,
      dy = shelf.target[1] - (p.y + 0.4),
      dz = shelf.target[2] - p.z;
    const distance = Math.hypot(dx, dy, dz);
    const playing = useSession.getState().mode === "playing";
    const facing =
      (dx * Math.sin(runtime.motion.heading) +
        dz * Math.cos(runtime.motion.heading)) /
        Math.max(0.001, Math.hypot(dx, dz)) >
      0.55;
    const ray = new rapier.Ray(
      { x: p.x, y: p.y + 0.4, z: p.z },
      {
        x: dx / Math.max(distance, 0.001),
        y: dy / Math.max(distance, 0.001),
        z: dz / Math.max(distance, 0.001),
      },
    );
    const hit = world.castRay(
      ray,
      Math.max(0, distance - 0.05),
      true,
      undefined,
      undefined,
      body.current.collider(0),
      runtime.playerHandle === null
        ? undefined
        : world.getRigidBody(runtime.playerHandle),
    );
    const lineOfSight = !hit;
    discover(m, distance < 3 && p.z < 18 && p.y > -1, runtime.ready);
    const prompt =
      playing &&
      m.state === "available" &&
      distance <= 1.6 &&
      facing &&
      lineOfSight;
    if (prompt !== useSession.getState().prompt)
      useSession.setState({ prompt });
    if (runtime.requestedInteraction !== runtime.consumedInteraction) {
      runtime.consumedInteraction = runtime.requestedInteraction;
      requestOpen(m, runtime.consumedInteraction, {
        playing,
        ready: runtime.ready,
        distance,
        lineOfSight,
        facing,
      });
    }
    if (playing) tickMechanism(m, controllerConfig.dt);
    body.current.setNextKinematicTranslation({
      x: shelfX(m.progress),
      y: shelf.closed[1],
      z: shelf.closed[2],
    });
  });
  useAfterPhysicsStep(() => {
    if (!body.current) return;
    runtime.shelfColliderX = body.current.translation().x;
    confirmClearance(runtime.mechanism, runtime.shelfColliderX);
    if (useSession.getState().door !== runtime.mechanism.state)
      useSession.setState({ door: runtime.mechanism.state });
  });
  useFrame(() => {
    if (visual.current)
      runtime.shelfVisualX = visual.current.getWorldPosition(
        visual.current.position.clone(),
      ).x;
  });
  return (
    <RigidBody
      ref={body}
      type="kinematicPosition"
      colliders={false}
      position={shelf.closed}
    >
      <CuboidCollider
        args={[shelf.size[0] / 2, shelf.size[1] / 2, shelf.size[2] / 2]}
      />
      <group ref={visual}>
        {/* GLB coordinates are world-authored; offset into the moving body frame. */}
        <group
          position={[-shelf.closed[0], -shelf.closed[1], -shelf.closed[2]]}
        >
          <RuntimeShelfGlb quality={assetQuality} />
        </group>
      </group>
    </RigidBody>
  );
}
