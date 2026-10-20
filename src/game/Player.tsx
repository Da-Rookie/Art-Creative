import { useEffect, useRef } from "react";
import {
  CapsuleCollider,
  RigidBody,
  useAfterPhysicsStep,
  useBeforePhysicsStep,
  useRapier,
  type RapierRigidBody,
} from "@react-three/rapier";
import type { KinematicCharacterController } from "@dimforge/rapier3d-compat";
import { useFrame } from "@react-three/fiber";
import { Group } from "three";
import { controllerConfig as c } from "./config";
import { configureController, moveCharacter, newMotion } from "./movement";
import { keys, runtime, useSession } from "./runtime";
import { spawn, zoneAt } from "../world/layout";
import { OperativeProxy } from "./OperativeProxy";

export function Player() {
  const body = useRef<RapierRigidBody>(null),
    controller = useRef<KinematicCharacterController | null>(null);
  const visual = useRef<Group>(null);
  const { world } = useRapier();
  useEffect(() => {
    controller.current = configureController(world);
    return () => {
      if (controller.current)
        world.removeCharacterController(controller.current);
      controller.current = null;
      runtime.playerHandle = null;
    };
  }, [world]);
  useBeforePhysicsStep(() => {
    if (!body.current || !controller.current) return;
    runtime.playerHandle = body.current.handle;
    if (runtime.resetRequested || body.current.translation().y < -12) {
      body.current.setTranslation(
        { x: spawn[0], y: spawn[1], z: spawn[2] },
        true,
      );
      body.current.setNextKinematicTranslation({
        x: spawn[0],
        y: spawn[1],
        z: spawn[2],
      });
      runtime.motion = newMotion();
      runtime.yaw = 0;
      runtime.pitch = 0.25;
      runtime.resetRequested = false;
      runtime.recoveries++;
      return;
    }
    const playing = useSession.getState().mode === "playing";
    const forward = playing
      ? Number(keys.has("KeyW")) - Number(keys.has("KeyS"))
      : 0;
    const right = playing
      ? Number(keys.has("KeyD")) - Number(keys.has("KeyA"))
      : 0;
    const x = forward * Math.sin(runtime.yaw) - right * Math.cos(runtime.yaw);
    const z = forward * Math.cos(runtime.yaw) + right * Math.sin(runtime.yaw);
    moveCharacter(
      body.current,
      body.current.collider(0),
      controller.current,
      runtime.motion,
      { x, z, run: keys.has("ShiftLeft") || keys.has("ShiftRight") },
    );
    runtime.simulationTicks++;
  });
  useAfterPhysicsStep(() => {
    if (!body.current) return;
    const p = body.current.translation();
    Object.assign(runtime.position, p);
    const zone = zoneAt(p);
    if (useSession.getState().zone !== zone) useSession.setState({ zone });
  });
  useFrame(() => {
    if (visual.current) visual.current.rotation.y = runtime.motion.heading;
  });
  return (
    <RigidBody
      ref={body}
      type="kinematicPosition"
      colliders={false}
      position={spawn}
      name="player"
      userData={{ kind: "player" }}
      enabledRotations={[false, false, false]}
    >
      <CapsuleCollider args={[c.halfHeight, c.radius]} />
      <group ref={visual} position={[0, -c.height / 2, 0]}>
        <OperativeProxy />
      </group>
    </RigidBody>
  );
}
