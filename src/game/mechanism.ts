import { shelf } from "../world/layout";
export type ShelfState = "locked" | "available" | "opening" | "open";
export interface Mechanism {
  state: ShelfState;
  progress: number;
  accepted: number;
  lastRequest: number;
}
export interface InteractionGuard {
  playing: boolean;
  ready: boolean;
  distance: number;
  lineOfSight: boolean;
  facing: boolean;
}
export function newMechanism(): Mechanism {
  return { state: "locked", progress: 0, accepted: 0, lastRequest: -1 };
}
export function discover(m: Mechanism, near: boolean, ready: boolean) {
  if (m.state === "locked" && near && ready) m.state = "available";
}
export function requestOpen(
  m: Mechanism,
  request: number,
  g: InteractionGuard,
): boolean {
  if (request <= m.lastRequest) return false;
  m.lastRequest = request;
  if (
    m.state !== "available" ||
    !g.playing ||
    !g.ready ||
    g.distance > 1.6 ||
    !g.lineOfSight ||
    !g.facing
  )
    return false;
  m.state = "opening";
  m.accepted++;
  return true;
}
export function shelfX(progress: number) {
  const p = Math.max(0, Math.min(1, progress));
  return shelf.closed[0] + shelf.travel * (p * p * (3 - 2 * p));
}
/** Opening progress does not itself authorize OPEN; physical pose clearance must confirm. */
export function tickMechanism(m: Mechanism, dt: number) {
  if (m.state === "opening")
    m.progress = Math.min(1, m.progress + dt / shelf.duration);
}
export function confirmClearance(m: Mechanism, colliderX: number) {
  const apertureLeft = 4.55 - 0.8;
  if (
    m.state === "opening" &&
    m.progress >= 1 &&
    colliderX + shelf.size[0] / 2 < apertureLeft - 0.05
  )
    m.state = "open";
}
