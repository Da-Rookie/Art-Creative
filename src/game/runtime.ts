import { create } from "zustand";
import { clearInput, prefersTouchControls } from "./input-state";
import { newMechanism, type ShelfState } from "./mechanism";
import { newMotion } from "./movement";
import { spawn, shelf, type Zone } from "../world/layout";
import type { Quality } from "./config";
export type Mode = "loading" | "ready" | "playing" | "paused" | "error";
interface Session {
  mode: Mode;
  quality: Quality;
  zone: Zone;
  prompt: boolean;
  door: ShelfState;
  reducedMotion: boolean;
  error: string;
  debug: boolean;
  touchControls: boolean;
  /** Preview-only owner override: load High GLB tiers without changing GPU quality settings. */
  fullDetailReview: boolean;
}
export const useSession = create<Session>(() => ({
  mode: "loading",
  quality: prefersTouchControls() ? "low" : "medium",
  touchControls: prefersTouchControls(),
  fullDetailReview: true,
  zone: "street",
  prompt: false,
  door: "locked",
  reducedMotion:
    typeof matchMedia !== "undefined" &&
    matchMedia("(prefers-reduced-motion: reduce)").matches,
  error: "",
  debug: false,
}));
export const runtime = {
  playerHandle: null as number | null,
  position: { x: spawn[0], y: spawn[1], z: spawn[2] },
  motion: newMotion(),
  mechanism: newMechanism(),
  yaw: 0,
  pitch: 0.25,
  distance: 3.25,
  cameraPosition: { x: 0, y: 2, z: -9 },
  cameraDistance: 3.25,
  cameraBlocked: false,
  requestedInteraction: 0,
  consumedInteraction: 0,
  resetRequested: false,
  simulationTicks: 0,
  recoveries: 0,
  ready: false,
  canvasMounts: 0,
  shelfColliderX: shelf.closed[0],
  shelfVisualX: shelf.closed[0],
  stats: {
    fps: 0,
    p50: 0,
    p95: 0,
    drawCalls: 0,
    triangles: 0,
    geometries: 0,
    textures: 0,
  },
};
export function pause() {
  clearInput();
  if (useSession.getState().mode === "playing")
    useSession.setState({ mode: "paused" });
}
export function resume() {
  clearInput();
  if (runtime.ready) useSession.setState({ mode: "playing" });
}
export function fatal(message: string) {
  clearInput();
  useSession.setState({ mode: "error", error: message });
}
