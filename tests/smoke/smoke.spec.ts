import { expect, test } from "../../src/fixtures/test";

test("TC-EXAMPLE-001 example domain loads", async ({ examplePage }) => {
  await examplePage.open();
  await expect(examplePage.heading).toHaveText("Example Domain");
});
