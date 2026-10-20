import { beforeEach, expect, it } from "vitest";
import {
  clearInput,
  joystickAxis,
  keys,
  movementIntent,
  touchInput,
} from "../src/game/input-state";
beforeEach(clearInput);
it("uses a radial dead zone and clamps diagonal joystick input", () => {
  expect(joystickAxis(3, 0, 45).right).toBe(0);
  const a = joystickAxis(100, -100, 45);
  expect(Math.hypot(a.forward, a.right)).toBeCloseTo(1);
  expect(Math.hypot(a.knobX, a.knobY)).toBeCloseTo(45);
});
it("combines keyboard/touch without extra diagonal speed and remains camera relative", () => {
  keys.add("KeyW");
  touchInput.right = 1;
  const intent = movementIntent(0, true);
  expect(Math.hypot(intent.x, intent.z)).toBeCloseTo(1);
  clearInput();
  touchInput.forward = 0.5;
  expect(movementIntent(Math.PI / 2, true).x).toBeCloseTo(0.5);
});
it("pause suppresses all movement and clearing input releases sprint and stick", () => {
  keys.add("KeyW");
  touchInput.sprint = true;
  touchInput.forward = 1;
  expect(movementIntent(0, false)).toEqual({ x: 0, z: 0, run: false });
  clearInput();
  expect(movementIntent(0, true)).toEqual({ x: 0, z: 0, run: false });
});
