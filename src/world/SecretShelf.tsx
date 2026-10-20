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
import { Group } from "three";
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
      undefined,
      undefined,
      (col) =>
        (col.parent()?.userData as { kind?: string })?.kind !== "player" &&
        col.parent()?.handle !== body.current?.handle,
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
        <mesh castShadow receiveShadow>
          <boxGeometry args={shelf.size} />
          <meshStandardMaterial color="#443025" roughness={0.85} />
        </mesh>
        {[0, 1, 2, 3].map((row) => (
          <group key={row} position={[0, -0.85 + row * 0.55, -0.39]}>
            <mesh position={[0, -0.18, 0]}>
              <boxGeometry args={[1.84, 0.055, 0.16]} />
              <meshStandardMaterial color="#9b7953" />
            </mesh>
            {Array.from({ length: 11 }, (_, i) => (
              <mesh key={i} position={[-0.78 + i * 0.15, 0, 0]}>
                <boxGeometry args={[0.11, 0.28 + (i % 3) * 0.04, 0.12]} />
                <meshStandardMaterial
                  color={["#716448", "#7a463d", "#465d4d", "#5b5350"][i % 4]}
                />
              </mesh>
            ))}
          </group>
        ))}
        <mesh position={[0, 0.15, -0.39]}>
          <boxGeometry args={[0.1, 0.39, 0.15]} />
          <meshStandardMaterial color="#c5a975" roughness={0.65} />
        </mesh>
      </group>
    </RigidBody>
  );
}
