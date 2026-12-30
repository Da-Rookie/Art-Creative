import { useEffect, useMemo } from "react";
import { useFrame, useThree } from "@react-three/fiber";
import { useRapier } from "@react-three/rapier";
import { Vector3 } from "three";
import { cameraConfig } from "./config";
import { orbitCamera, zoomCamera } from "./camera-input";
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
    let pointer: { id: number; x: number; y: number } | null = null;
    const down = (e: PointerEvent) => {
      if (pointer || (e.pointerType === "mouse" && e.button !== 0)) return;
      if (e.pointerType === "touch" && useSession.getState().touchControls)
        return;
      if (useSession.getState().mode === "playing") {
        pointer = { id: e.pointerId, x: e.clientX, y: e.clientY };
        canvas.setPointerCapture(e.pointerId);
      }
    };
    const up = (e: PointerEvent) => {
      if (pointer?.id === e.pointerId) pointer = null;
    };
    const unsubscribe = useSession.subscribe((state) => {
      if (state.mode !== "playing") pointer = null;
    });
    const move = (e: PointerEvent) => {
      if (!pointer || pointer.id !== e.pointerId) return;
      orbitCamera(e.clientX - pointer.x, e.clientY - pointer.y);
      pointer.x = e.clientX;
      pointer.y = e.clientY;
    };
    const wheel = (e: WheelEvent) => {
      if (useSession.getState().mode !== "playing") return;
      e.preventDefault();
      zoomCamera(e.deltaY * 0.002);
    };
    canvas.addEventListener("pointerdown", down);
    canvas.addEventListener("pointermove", move);
    canvas.addEventListener("pointerup", up);
    canvas.addEventListener("pointercancel", up);
    canvas.addEventListener("lostpointercapture", up);
    canvas.addEventListener("wheel", wheel, { passive: false });
    return () => {
      canvas.removeEventListener("pointerdown", down);
      canvas.removeEventListener("pointermove", move);
      canvas.removeEventListener("pointerup", up);
      canvas.removeEventListener("pointercancel", up);
      unsubscribe();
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
      runtime.playerHandle === null
        ? undefined
        : world.getRigidBody(runtime.playerHandle),
    );
    // Native body exclusion avoids re-entrant WASM queries in a JS filter callback.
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
