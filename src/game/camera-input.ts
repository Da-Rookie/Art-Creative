import { cameraConfig } from "./config";
import { runtime, useSession } from "./runtime";
export function orbitCamera(dx: number, dy: number) {
  if (useSession.getState().mode !== "playing") return;
  runtime.yaw -= dx * 0.004;
  runtime.pitch = Math.max(-0.35, Math.min(1.1, runtime.pitch + dy * 0.003));
}
export function zoomCamera(delta: number) {
  if (useSession.getState().mode !== "playing") return;
  runtime.distance = Math.max(
    cameraConfig.min,
    Math.min(cameraConfig.max, runtime.distance + delta),
  );
}
