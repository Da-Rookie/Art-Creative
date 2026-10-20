import { useEffect, useMemo } from "react";
import { useFrame, useThree } from "@react-three/fiber";
import { useRapier } from "@react-three/rapier";
import { Vector3 } from "three";
import { cameraConfig } from "./config";
import { runtime, useSession } from "./runtime";

export function FollowCamera() {
  const { camera, gl } = useThree(),
    { world, rapier } = useRapier();
  const math = useMemo(
    () => ({
      target: new Vector3(),
      direction: new Vector3(),
      probe: new rapier.Ball(0.18),
    }),
    [rapier],
  );
  useEffect(() => {
    const canvas = gl.domElement;
    let dragging = false;
    const down = (e: PointerEvent) => {
      if (useSession.getState().mode === "playing") {
        dragging = true;
        canvas.setPointerCapture(e.pointerId);
      }
    };
    const up = () => {
      dragging = false;
    };
    const move = (e: PointerEvent) => {
      if (!dragging || useSession.getState().mode !== "playing") return;
      runtime.yaw -= e.movementX * 0.004;
      runtime.pitch = Math.max(
        -0.35,
        Math.min(1.1, runtime.pitch + e.movementY * 0.003),
      );
    };
    const wheel = (e: WheelEvent) => {
      if (useSession.getState().mode !== "playing") return;
      e.preventDefault();
      runtime.distance = Math.max(
        cameraConfig.min,
        Math.min(cameraConfig.max, runtime.distance + e.deltaY * 0.002),
      );
    };
    canvas.addEventListener("pointerdown", down);
    canvas.addEventListener("pointermove", move);
    canvas.addEventListener("pointerup", up);
    canvas.addEventListener("lostpointercapture", up);
    canvas.addEventListener("wheel", wheel, { passive: false });
    return () => {
      canvas.removeEventListener("pointerdown", down);
      canvas.removeEventListener("pointermove", move);
      canvas.removeEventListener("pointerup", up);
      canvas.removeEventListener("lostpointercapture", up);
      canvas.removeEventListener("wheel", wheel);
    };
  }, [gl]);
  useFrame((_, dt) => {
    const p = runtime.position;
    math.target.set(p.x, p.y - 0.9 + cameraConfig.anchorHeight, p.z);
    math.direction.set(
      -Math.sin(runtime.yaw) * Math.cos(runtime.pitch),
      Math.sin(runtime.pitch),
      -Math.cos(runtime.yaw) * Math.cos(runtime.pitch),
    );
    const hit = world.castShape(
      math.target,
      { x: 0, y: 0, z: 0, w: 1 },
      math.direction,
      math.probe,
      0,
      runtime.distance,
      true,
      undefined,
      undefined,
      undefined,
      undefined,
      (col) =>
        col.parent()?.userData !== undefined
          ? (col.parent()?.userData as { kind?: string })?.kind !== "player"
          : true,
    );
    // Exclude player through collider parent userData; every structural collider remains queryable.
    const safe = hit
      ? Math.max(0.04, hit.time_of_impact - 0.04)
      : runtime.distance;
    runtime.cameraBlocked = !!hit;
    const alpha = 1 - Math.exp(-8 * Math.min(dt, 0.1));
    runtime.cameraDistance =
      safe < runtime.cameraDistance
        ? safe
        : runtime.cameraDistance + (safe - runtime.cameraDistance) * alpha;
    camera.position
      .copy(math.target)
      .addScaledVector(math.direction, runtime.cameraDistance);
    camera.lookAt(math.target);
    Object.assign(runtime.cameraPosition, {
      x: camera.position.x,
      y: camera.position.y,
      z: camera.position.z,
    });
  }, 1);
  // Positive render priority would disable automatic rendering; render explicitly after the solve.
  useFrame(({ gl, scene, camera }) => gl.render(scene, camera), 2);
  return null;
}
