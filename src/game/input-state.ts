/** Input sources share the same physics intent; neither writes player transforms. */
export const keys = new Set<string>();
export const touchInput = { forward: 0, right: 0, sprint: false };
export function clearInput() {
  keys.clear();
  touchInput.forward = 0;
  touchInput.right = 0;
  touchInput.sprint = false;
}
export function prefersTouchControls() {
  return (
    (typeof navigator !== "undefined" && navigator.maxTouchPoints > 0) ||
    (typeof matchMedia !== "undefined" &&
      matchMedia("(pointer: coarse)").matches)
  );
}
export function joystickAxis(dx: number, dy: number, radius: number) {
  const length = Math.hypot(dx, dy);
  const strength = Math.min(1, length / radius);
  const amount = Math.max(0, (strength - 0.12) / 0.88);
  return {
    right: length ? (dx / length) * amount : 0,
    forward: length ? (-dy / length) * amount : 0,
    knobX: length ? (dx / length) * strength * radius : 0,
    knobY: length ? (dy / length) * strength * radius : 0,
  };
}
export function movementIntent(yaw: number, playing: boolean) {
  if (!playing) return { x: 0, z: 0, run: false };
  const forward =
    Number(keys.has("KeyW")) - Number(keys.has("KeyS")) + touchInput.forward;
  const right =
    Number(keys.has("KeyD")) - Number(keys.has("KeyA")) + touchInput.right;
  const length = Math.max(1, Math.hypot(forward, right));
  return {
    x: (forward * Math.sin(yaw) - right * Math.cos(yaw)) / length,
    z: (forward * Math.cos(yaw) + right * Math.sin(yaw)) / length,
    run: touchInput.sprint || keys.has("ShiftLeft") || keys.has("ShiftRight"),
  };
}
