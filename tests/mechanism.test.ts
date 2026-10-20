import { describe, it, expect } from "vitest";
import {
  confirmClearance,
  discover,
  newMechanism,
  requestOpen,
  shelfX,
  tickMechanism,
} from "../src/game/mechanism";
const valid = {
  playing: true,
  ready: true,
  distance: 1,
  lineOfSight: true,
  facing: true,
};
describe("secret shelf command and fixed-tick authority", () => {
  it("discovers once; repeated input cannot duplicate opening", () => {
    const m = newMechanism();
    discover(m, true, true);
    discover(m, true, true);
    expect(requestOpen(m, 1, valid)).toBe(true);
    expect(requestOpen(m, 1, valid)).toBe(false);
    expect(requestOpen(m, 2, valid)).toBe(false);
    expect(m.accepted).toBe(1);
    for (let i = 0; i < 160; i++) tickMechanism(m, 1 / 60);
    expect(m.state).toBe("opening");
    confirmClearance(m, shelfX(0));
    expect(m.state).toBe("opening");
    confirmClearance(m, shelfX(m.progress));
    expect(m.state).toBe("open");
    expect(requestOpen(m, 3, valid)).toBe(false);
  });
  it.each([
    { playing: false },
    { ready: false },
    { distance: 1.61 },
    { lineOfSight: false },
    { facing: false },
  ])("rejects guard %o without moving the shelf", (guard) => {
    const m = newMechanism();
    discover(m, true, true);
    expect(requestOpen(m, 1, { ...valid, ...guard })).toBe(false);
    expect(m.progress).toBe(0);
    expect(m.accepted).toBe(0);
  });
  it("cannot discover an unloaded passage", () => {
    const m = newMechanism();
    discover(m, true, false);
    expect(m.state).toBe("locked");
  });
});
