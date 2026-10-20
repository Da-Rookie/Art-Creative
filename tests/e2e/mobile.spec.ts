import { expect, test, type CDPSession, type Page } from "@playwright/test";
import { mkdirSync, writeFileSync } from "node:fs";
import { route } from "../../src/world/layout";

test.use({
  hasTouch: true,
  isMobile: true,
  deviceScaleFactor: 1,
  viewport: { width: 390, height: 844 },
});
const capture = "production/evidence/mobile";
const snapshot = (page: Page) =>
  page.evaluate(() => window.__DEDDROP__.snapshot());
class Fingers {
  points = new Map<number, { x: number; y: number; id: number }>();
  constructor(private cdp: CDPSession) {}
  async move(id: number, x: number, y: number) {
    const type = this.points.has(id) ? "touchMove" : "touchStart";
    this.points.set(id, { x, y, id });
    await this.cdp.send("Input.dispatchTouchEvent", {
      type,
      touchPoints: [...this.points.values()],
    });
  }
  async up(id: number) {
    this.points.delete(id);
    await this.cdp.send("Input.dispatchTouchEvent", {
      type: "touchEnd",
      touchPoints: [...this.points.values()],
    });
  }
  async cancel() {
    this.points.clear();
    await this.cdp.send("Input.dispatchTouchEvent", {
      type: "touchCancel",
      touchPoints: [],
    });
  }
}
async function enter(page: Page) {
  await page.goto("/");
  await expect(
    page.getByRole("button", { name: "Enter the street →" }),
  ).toBeEnabled({ timeout: 45000 });
  await expect(
    page.getByLabel("Touch controls", { exact: true }),
  ).toBeChecked();
  await expect(page.getByLabel("Graphics quality")).toHaveValue("low");
  await page.getByRole("button", { name: "Enter the street →" }).tap();
  await expect(
    page.getByRole("group", { name: "Movement joystick" }),
  ).toBeVisible();
  mkdirSync(capture, { recursive: true });
}
async function stickGeometry(page: Page) {
  const rect = await page
    .getByRole("group", { name: "Movement joystick" })
    .boundingBox();
  if (!rect) throw new Error("No joystick");
  return {
    x: rect.x + rect.width / 2,
    y: rect.y + rect.height / 2,
    radius: rect.width * 0.32,
  };
}
test("mobile simultaneous fingers, cancellation, zoom, focus and orientation", async ({
  page,
}) => {
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await enter(page);
  const fingers = new Fingers(await page.context().newCDPSession(page));
  const stick = await stickGeometry(page);
  const initial = await snapshot(page);
  await fingers.move(1, stick.x, stick.y);
  await fingers.move(1, stick.x, stick.y - stick.radius);
  await page.waitForTimeout(900);
  const beforeLook = await snapshot(page);
  expect(beforeLook.position.z).toBeGreaterThan(initial.position.z + 0.5);
  const look = await page
    .getByRole("group", { name: "Camera look area" })
    .boundingBox();
  if (!look) throw new Error("No look area");
  await fingers.move(2, look.x + 30, look.y + 50);
  await fingers.move(2, look.x + 100, look.y + 70);
  await page.waitForTimeout(400);
  const simultaneous = await snapshot(page);
  expect(Math.abs(simultaneous.yaw - beforeLook.yaw)).toBeGreaterThan(0.2);
  expect(
    Math.hypot(
      simultaneous.position.x - beforeLook.position.x,
      simultaneous.position.z - beforeLook.position.z,
    ),
  ).toBeGreaterThan(0.2);
  await fingers.up(2);
  await page.waitForTimeout(400);
  const oneFinger = await snapshot(page);
  expect(oneFinger.yaw).toBeCloseTo(simultaneous.yaw, 3);
  expect(
    Math.hypot(
      oneFinger.position.x - simultaneous.position.x,
      oneFinger.position.z - simultaneous.position.z,
    ),
  ).toBeGreaterThan(0.2);
  await fingers.cancel();
  await page.waitForTimeout(500);
  const stopped = await snapshot(page);
  await page.waitForTimeout(500);
  const still = await snapshot(page);
  expect(
    Math.hypot(
      stopped.position.x - still.position.x,
      stopped.position.z - still.position.z,
    ),
  ).toBeLessThan(0.02);
  await page.screenshot({ path: capture + "/portrait-controls.png" });
  await page.getByRole("button", { name: "Zoom camera in" }).tap();
  await page.waitForTimeout(300);
  expect((await snapshot(page)).cameraDistance).toBeLessThan(
    still.cameraDistance,
  );
  await page.getByRole("button", { name: "Toggle running" }).tap();
  await expect(
    page.getByRole("button", { name: "Toggle running" }),
  ).toHaveAttribute("aria-pressed", "true");
  await fingers.move(1, stick.x, stick.y - stick.radius);
  await page.evaluate(() => window.dispatchEvent(new Event("blur")));
  await fingers.cancel();
  await expect(
    page.getByRole("button", { name: "Resume exploration →" }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Resume exploration →" }).tap();
  await expect(
    page.getByRole("button", { name: "Toggle running" }),
  ).toHaveAttribute("aria-pressed", "false");
  await page.waitForTimeout(400);
  const resumed = await snapshot(page);
  await page.waitForTimeout(400);
  const afterResume = await snapshot(page);
  expect(
    Math.hypot(
      afterResume.position.x - resumed.position.x,
      afterResume.position.z - resumed.position.z,
    ),
  ).toBeLessThan(0.02);
  await page.setViewportSize({ width: 844, height: 390 });
  await page.evaluate(() =>
    window.dispatchEvent(new Event("orientationchange")),
  );
  await page.getByRole("button", { name: "Resume exploration →" }).tap();
  await page.screenshot({ path: capture + "/landscape-controls.png" });
  for (const name of [
    "Toggle running",
    "Zoom camera in",
    "Pause exploration",
  ]) {
    const box = await page.getByRole("button", { name }).boundingBox();
    expect(box).not.toBeNull();
    expect(box!.y).toBeGreaterThanOrEqual(0);
    expect(box!.y + box!.height).toBeLessThanOrEqual(390);
  }
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth,
    ),
  ).toBe(true);
  expect(errors).toEqual([]);
});

test("full mobile joystick journey and touch shelf interaction, HQ and return", async ({
  page,
}) => {
  await page.setViewportSize({ width: 844, height: 390 });
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => {
    if (m.type() === "error") errors.push(m.text());
  });
  await enter(page);
  await page.getByRole("button", { name: "Toggle running" }).tap();
  const fingers = new Fingers(await page.context().newCDPSession(page));
  const stick = await stickGeometry(page);
  const initial = await snapshot(page);
  const trace: Awaited<ReturnType<typeof snapshot>>[] = [];
  async function go(x: number, z: number) {
    const start = Date.now();
    await fingers.move(1, stick.x, stick.y);
    while (Date.now() - start < 20000) {
      const s = await snapshot(page),
        dx = x - s.position.x,
        dz = z - s.position.z;
      const length = Math.hypot(dx, dz);
      if (length < 0.12 && Math.hypot(s.motion.vx, s.motion.vz) < 0.3) break;
      if (length < 0.12) {
        await fingers.move(1, stick.x, stick.y);
        await page.waitForTimeout(90);
        continue;
      }
      const forward = (dx * Math.sin(s.yaw) + dz * Math.cos(s.yaw)) / length;
      const right = (-dx * Math.cos(s.yaw) + dz * Math.sin(s.yaw)) / length;
      const radius = stick.radius * (0.12 + 0.88 * Math.min(1, length / 3));
      await fingers.move(
        1,
        stick.x + right * radius,
        stick.y - forward * radius,
      );
      await page.waitForTimeout(90);
    }
    await fingers.up(1);
    await page.waitForTimeout(250);
    const s = await snapshot(page);
    expect(
      Math.hypot(s.position.x - x, s.position.z - z),
      JSON.stringify(s),
    ).toBeLessThan(0.45);
    expect(s.recoveries).toBe(0);
    trace.push(s);
    return s;
  }
  await go(0, 3);
  await go(0, 14.8);
  await go(-4.55, 14.8);
  await go(-4.55, 15.7);
  await expect(
    page.getByRole("button", { name: "Inspect unusual book" }),
  ).toBeEnabled();
  await page.getByRole("button", { name: "Inspect unusual book" }).tap();
  await expect
    .poll(async () => (await snapshot(page)).mechanism.state)
    .toBe("open");
  // Patch B camera evidence from the same closed-shelf viewpoint that
  // previously showed the shaft roof and sidewalls bleeding through the shop.
  await page.screenshot({ path: capture + "/bookstore-secret-open-patch-b.png" });
  for (const [x, y, z] of route.slice(4)) {
    const s = await go(x, z);
    expect(Math.abs(s.position.y - 0.9 - y)).toBeLessThan(0.12);
    if (z === 24.65 && x < 3) {
      // Rotate through four real swipes before descending the return flight.
      for (let i = 0; i < 4; i++) {
        await fingers.move(2, 690, 140);
        await fingers.move(2, 493.65, 140);
        await fingers.up(2);
      }
    }
  }
  await page.screenshot({ path: capture + "/hq-touch-arrival.png" });
  for (const [x, y, z] of [...route].reverse().slice(1)) {
    const s = await go(x, z);
    expect(Math.abs(s.position.y - 0.9 - y)).toBeLessThan(0.12);
  }
  const end = await snapshot(page);
  expect(end.session.zone).toBe("street");
  expect(end.canvasMounts).toBe(initial.canvasMounts);
  expect(end.recoveries).toBe(0);
  expect(end.mechanism.accepted).toBe(1);
  expect(errors).toEqual([]);
  writeFileSync(
    capture + "/touch-journey.json",
    JSON.stringify(
      {
        status: "PASS_EMULATED_MOBILE_TOUCH",
        browser: page.context().browser()?.version(),
        viewport: page.viewportSize(),
        input:
          "Chromium CDP touch input through visible controls; no player/world setters",
        limitations:
          "Desktop headless mobile emulation with SwiftShader; not physical Android/iOS device or mobile FPS certification",
        initial,
        end,
        trace,
        errors,
      },
      null,
      2,
    ),
  );
});
