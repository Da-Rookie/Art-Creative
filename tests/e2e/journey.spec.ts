import { test, expect, type Page } from "@playwright/test";
import { mkdirSync, writeFileSync } from "node:fs";
import { route, worldBoxes } from "../../src/world/layout";
interface Snapshot {
  position: { x: number; y: number; z: number };
  yaw: number;
  motion: { vx: number; vz: number; speed: number };
  simulationTicks: number;
  canvasMounts: number;
  recoveries: number;
  cameraDistance: number;
  cameraPosition: { x: number; y: number; z: number };
  mechanism: { state: string; progress: number; accepted: number };
  shelfColliderX: number;
  shelfVisualX: number;
  stats: {
    fps: number;
    p50: number;
    p95: number;
    drawCalls: number;
    triangles: number;
  };
  session: { mode: string; zone: string; prompt: boolean; quality: string };
}
declare global {
  interface Window {
    __DEDDROP__: { snapshot: () => Snapshot };
  }
}
const snapshot = (page: Page) =>
  page.evaluate(() => window.__DEDDROP__.snapshot());
function assertCameraOutsideShell(s: Snapshot) {
  const collisions = worldBoxes
    .filter((b) => {
      if (!b.collision) return false;
      const p = [s.cameraPosition.x, s.cameraPosition.y, s.cameraPosition.z];
      return b.size.every(
        (size, i) => Math.abs(p[i] - b.position[i]) < size / 2 - 0.015,
      );
    })
    .map((b) => b.id);
  expect(
    collisions,
    "Camera collision at " + JSON.stringify(s.cameraPosition),
  ).toEqual([]);
}
async function go(page: Page, x: number, z: number, run = true) {
  const started = Date.now();
  const active = new Set<string>();
  while (Date.now() - started < 25000) {
    const s = await snapshot(page),
      dx = x - s.position.x,
      dz = z - s.position.z;
    const distance = Math.hypot(dx, dz);
    if (distance < 0.18) break;
    const forward = dx * Math.sin(s.yaw) + dz * Math.cos(s.yaw);
    const right = -dx * Math.cos(s.yaw) + dz * Math.sin(s.yaw);
    const held: string[] = [];
    if (Math.abs(forward) > 0.08) held.push(forward > 0 ? "w" : "s");
    if (Math.abs(right) > 0.08) held.push(right > 0 ? "d" : "a");
    if (run && distance > 1.2) held.push("Shift");
    for (const k of active)
      if (!held.includes(k)) {
        await page.keyboard.up(k);
        active.delete(k);
      }
    for (const k of held)
      if (!active.has(k)) {
        await page.keyboard.down(k);
        active.add(k);
      }
    // Let real browser frames advance; no direct state setters or teleport API.
    await page.waitForTimeout(75);
    if (s.position.y < -7) throw new Error("Fall-through " + JSON.stringify(s));
    assertCameraOutsideShell(s);
  }
  for (const k of active) await page.keyboard.up(k);
  await page.waitForTimeout(250);
  const end = await snapshot(page);
  expect(
    Math.hypot(end.position.x - x, end.position.z - z),
    JSON.stringify(end),
  ).toBeLessThan(0.45);
  expect(end.recoveries).toBe(0);
  return end;
}
test("real keyboard journey, shelf pause/idempotency, stairs, HQ and return", async ({
  page,
}, info) => {
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => {
    if (m.type() === "error") errors.push(m.text());
  });
  const captures =
    process.env.DEDDROP_RUNTIME_EVIDENCE_DIR ?? "production/evidence/runtime";
  mkdirSync(captures, { recursive: true });
  await page.goto("/");
  await expect(
    page.getByRole("button", { name: "Enter the street →" }),
  ).toBeEnabled({ timeout: 45000 });
  await page.getByLabel("Graphics quality").selectOption("low");
  await page.getByRole("button", { name: "Enter the street →" }).click();
  await page.mouse.click(700, 400);
  await page.screenshot({ path: captures + "/01-street.png" });
  const initial = await snapshot(page),
    trace: Snapshot[] = [];
  // Walk and run, using the exact route shared by measured geometry evidence.
  trace.push(await go(page, 0, 3, false));
  trace.push(await go(page, 0, 14.8));
  trace.push(await go(page, -4.55, 14.8));
  trace.push(await go(page, -4.55, 15.7, false));
  await expect
    .poll(async () => (await snapshot(page)).session.prompt)
    .toBe(true);
  await page.screenshot({ path: captures + "/02-hidden-book.png" });
  await page.keyboard.down("e");
  await page.keyboard.down("e");
  await page.keyboard.up("e");
  await expect
    .poll(async () => (await snapshot(page)).mechanism.state)
    .toBe("opening");
  await expect
    .poll(async () => (await snapshot(page)).mechanism.progress)
    .toBeGreaterThan(0.2);
  const moving = await snapshot(page);
  expect(Math.abs(moving.shelfColliderX - moving.shelfVisualX)).toBeLessThan(
    0.08,
  );
  await page.keyboard.press("Escape");
  const paused = await snapshot(page);
  await page.keyboard.press("e");
  await page.waitForTimeout(400);
  expect((await snapshot(page)).mechanism.progress).toBe(
    paused.mechanism.progress,
  );
  await page.getByRole("button", { name: "Resume exploration →" }).click();
  await page.mouse.click(700, 400);
  await expect
    .poll(async () => (await snapshot(page)).mechanism.state, {
      timeout: 10000,
    })
    .toBe("open");
  const opened = await snapshot(page);
  expect(opened.mechanism.accepted).toBe(1);
  expect(Math.abs(opened.shelfColliderX - opened.shelfVisualX)).toBeLessThan(
    0.05,
  );
  await page.screenshot({ path: captures + "/03-passage-open.png" });
  for (const [x, y, z] of route.slice(4)) {
    const s = await go(page, x, z);
    trace.push(s);
    expect(Math.abs(s.position.y - 0.9 - y)).toBeLessThan(0.12);
    if (z === 24.65) {
      await page.screenshot({
        path:
          captures + (x < -3 ? "/04-upper-stair.png" : "/05-turn-landing.png"),
      });
      if (x < 3) {
        await page.mouse.move(800, 340);
        await page.mouse.down();
        await page.mouse.move(15, 340, { steps: 24 });
        await page.mouse.up();
      }
    }
    if (z === 15.5)
      await page.screenshot({ path: captures + "/06a-hq-arrival.png" });
  }
  expect((await snapshot(page)).session.zone).toBe("hq");
  // Orbit to face the logo with actual pointer input.
  await page.waitForTimeout(350);
  await page.screenshot({ path: captures + "/06-hq-logo.png" });
  // Separate raw RAF windows avoid mixing quality modes in the rolling HUD statistics.
  const benchmarks = [];
  await page.setViewportSize({ width: 1440, height: 900 });
  // Quality changes preserve world, position, mechanism and physics.
  for (const quality of ["medium", "high", "low"]) {
    await page.keyboard.press("Escape");
    await page.getByLabel("Graphics quality").selectOption(quality);
    await page.getByRole("button", { name: "Resume exploration →" }).click();
    await page.mouse.click(700, 400);
    await page.waitForTimeout(500);
    expect((await snapshot(page)).mechanism.state).toBe("open");
    const raw = await page.evaluate(
      () =>
        new Promise<number[]>((resolve) => {
          const samples: number[] = [];
          const started = performance.now();
          let last = started;
          const frame = (now: number) => {
            if (samples.length || now - started > 0) samples.push(now - last);
            last = now;
            if (now - started >= 6000) resolve(samples);
            else requestAnimationFrame(frame);
          };
          requestAnimationFrame(frame);
        }),
    );
    const samples = raw.slice(1).sort((a, b) => a - b);
    benchmarks.push({
      quality,
      viewport: page.viewportSize(),
      durationMs: raw.reduce((a, b) => a + b, 0),
      sampleCount: samples.length,
      meanFps: 1000 / (samples.reduce((a, b) => a + b, 0) / samples.length),
      p50Ms: samples[Math.floor(samples.length * 0.5)],
      p95Ms: samples[Math.floor(samples.length * 0.95)],
      render: (await snapshot(page)).stats,
      rawFrameTimesMs: raw,
      limitations:
        "Headless Chromium SwiftShader software renderer; short stationary HQ sample, not a representative device or production FPS guarantee.",
    });
  }
  await page.setViewportSize({ width: 1920, height: 1080 });
  await page.screenshot({ path: captures + "/08-hq-1920.png" });
  await page.setViewportSize({ width: 960, height: 640 });
  await page.evaluate(() => window.dispatchEvent(new Event("blur")));
  await expect(
    page.getByRole("button", { name: "Resume exploration →" }),
  ).toBeVisible();
  await page.getByRole("button", { name: "Resume exploration →" }).click();
  await page.mouse.click(700, 400);
  for (const [x, y, z] of [...route].reverse().slice(1)) {
    const s = await go(page, x, z);
    trace.push(s);
    expect(Math.abs(s.position.y - 0.9 - y)).toBeLessThan(0.12);
  }
  const end = await snapshot(page);
  expect(end.session.zone).toBe("street");
  expect(end.canvasMounts).toBe(initial.canvasMounts);
  expect(end.recoveries).toBe(0);
  expect(end.mechanism.accepted).toBe(1);
  expect(errors).toEqual([]);
  await page.screenshot({ path: captures + "/07-return-street.png" });
  const evidence = {
    status: "PROTOTYPE_BROWSER_TRAVERSAL_VERIFIED_NOT_GATE_APPROVAL",
    browser: await page.context().browser()?.version(),
    viewport: page.viewportSize(),
    renderer: await page.evaluate(() => {
      const gl = document.querySelector("canvas")?.getContext("webgl2");
      const ext = gl?.getExtension("WEBGL_debug_renderer_info");
      return ext
        ? gl?.getParameter(ext.UNMASKED_RENDERER_WEBGL)
        : "unavailable";
    }),
    initial,
    end,
    trace,
    errors,
    benchmarks,
  };
  writeFileSync(captures + "/journey.json", JSON.stringify(evidence, null, 2));
  await info.attach("journey", {
    body: JSON.stringify(evidence, null, 2),
    contentType: "application/json",
  });
});
