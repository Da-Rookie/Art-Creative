import { test, expect } from "@playwright/test";

test("camera zoom, keyboard stop, paused input and manual recovery", async ({
  page,
}) => {
  await page.goto("/");
  await expect(
    page.getByRole("button", { name: "Enter the street →" }),
  ).toBeEnabled({ timeout: 45000 });
  await page.getByLabel("Graphics quality").selectOption("low");
  await page.getByRole("button", { name: "Enter the street →" }).click();
  await page.mouse.click(700, 400);
  await page.mouse.wheel(0, -1000);
  await page.waitForTimeout(400);
  const near = await page.evaluate(
    () => window.__DEDDROP__.snapshot().cameraDistance,
  );
  expect(near).toBeLessThanOrEqual(1.51);
  await page.keyboard.down("w");
  await page.waitForTimeout(1500);
  await page.keyboard.up("w");
  await page.waitForTimeout(400);
  await page.keyboard.press("Escape");
  const paused = await page.evaluate(() => window.__DEDDROP__.snapshot());
  await page.keyboard.down("w");
  await page.keyboard.press("e");
  await page.waitForTimeout(400);
  await page.keyboard.up("w");
  expect(
    (await page.evaluate(() => window.__DEDDROP__.snapshot())).position,
  ).toEqual(paused.position);
  await page.getByRole("button", { name: "Recover to street" }).click();
  await expect
    .poll(
      async () =>
        (await page.evaluate(() => window.__DEDDROP__.snapshot())).recoveries,
    )
    .toBe(1);
  const recovered = await page.evaluate(() => window.__DEDDROP__.snapshot());
  expect(recovered.position.z).toBeCloseTo(-6, 1);
  expect(recovered.mechanism.accepted).toBe(0);
});

test("missing critical original image produces a recoverable error instead of playable void", async ({
  page,
}) => {
  await page.route("**/deddrop-logo-original.jpeg", (route) =>
    route.abort("failed"),
  );
  await page.goto("/");
  await expect(page.getByRole("button", { name: "Reload safely" })).toBeVisible(
    { timeout: 45000 },
  );
  await expect(
    page.getByRole("button", { name: "Enter the street →" }),
  ).not.toBeVisible();
});
