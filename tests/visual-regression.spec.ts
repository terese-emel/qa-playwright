import { expect, test } from "@playwright/test";

const baseURL = process.env.DEMO_BASE_URL ?? "http://127.0.0.1:3000";

test.describe("Visual regression", () => {
  test("home page matches baseline", async ({ page }) => {
    await page.goto(baseURL);
    await expect(page).toHaveScreenshot("home.png");
  });

  test("login page matches baseline", async ({ page }) => {
    await page.goto(`${baseURL}/login`);
    await page.waitForSelector("form", { state: "visible" });
    await expect(page).toHaveScreenshot("login.png");
  });
});
