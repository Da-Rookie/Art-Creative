import { preview } from "vite";
import { chromium } from "@playwright/test";
import assert from "node:assert/strict";
import { mkdirSync, writeFileSync } from "node:fs";

const server = await preview({
  preview: { host: "127.0.0.1", port: 4179, strictPort: true },
});
let browser;
try {
  browser = await chromium.launch({
    executablePath: process.env.BROWSER_EXECUTABLE_PATH,
    args: [
      "--no-sandbox",
      "--disable-dev-shm-usage",
      "--use-gl=angle",
      "--use-angle=swiftshader",
      "--enable-unsafe-swiftshader",
    ],
  });
  const page = await browser.newPage({ viewport: { width: 960, height: 640 } });
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => {
    if (m.type() === "error") errors.push(m.text());
  });
  await page.goto("http://127.0.0.1:4179");
  const enter = page.getByRole("button", { name: "Enter the street →" });
  await enter.waitFor({ state: "visible", timeout: 45000 });
  await page.waitForFunction(
    () => !document.querySelector("button.primary")?.disabled,
  );
  await page.getByLabel("Graphics quality").selectOption("low");
  await enter.click();
  await page.mouse.click(700, 400);
  await page.keyboard.down("w");
  await page.waitForTimeout(1200);
  await page.keyboard.up("w");
  await page.keyboard.press("Escape");
  await page.getByRole("button", { name: "Resume exploration →" }).waitFor();
  const observed = await page.evaluate(() => ({
    debugHookPresent: "__DEDDROP__" in window,
    canvasCount: document.querySelectorAll("canvas").length,
  }));
  assert.equal(observed.debugHookPresent, false);
  assert.equal(observed.canvasCount, 1);
  assert.deepEqual(errors, []);
  mkdirSync("production/evidence/runtime", { recursive: true });
  const report = {
    status: "PASS",
    build: "Vite production dist",
    browser: browser.version(),
    ...observed,
    errors,
    checks: [
      "dist loads critical assets",
      "enter/movement input/pause/resume UI",
      "one canvas",
      "development telemetry absent",
    ],
    limitations:
      "Full traversal measured separately against the development build. This smoke test does not assert displacement because the production build exposes no telemetry.",
  };
  writeFileSync(
    "production/evidence/runtime/production-smoke.json",
    JSON.stringify(report, null, 2),
  );
  console.log(JSON.stringify(report, null, 2));
} finally {
  await browser?.close();
  await new Promise((resolve) => server.httpServer.close(resolve));
}
