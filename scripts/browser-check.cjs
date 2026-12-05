const { chromium } = require("playwright");
const path = require("node:path");
const axe = require.resolve("axe-core/axe.min.js");

const base = process.env.FAILURELENS_BROWSER_URL || "http://localhost:3000";
const screenshots = process.env.FAILURELENS_SCREENSHOTS;
const viewports = [
  ["desktop", { width: 1440, height: 1000 }],
  ["tablet", { width: 820, height: 1080 }],
  ["mobile", { width: 390, height: 844 }],
];

async function verifyPage(page, label) {
  if (await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)) {
    throw new Error(label + " has horizontal overflow");
  }
  const violations = await page.evaluate(async () => {
    const result = await window.axe.run();
    return result.violations.map(({ id, nodes }) => ({ id, targets: nodes.map((node) => node.target) }));
  });
  if (violations.length) {
    throw new Error(label + " has accessibility violations: " + JSON.stringify(violations));
  }
}

async function run() {
  const browser = await chromium.launch({ channel: "chrome" });
  try {
    for (const [name, viewport] of viewports) {
      const page = await browser.newPage({ viewport, reducedMotion: "reduce" });
      const errors = [];
      page.on("pageerror", (error) => errors.push(error.message));
      try {
        await page.goto(base, { waitUntil: "networkidle" });
        await page.getByRole("heading", { level: 1 }).waitFor();
        await page.addScriptTag({ path: axe });
        await verifyPage(page, name + " overview");
        if (screenshots) {
          await page.screenshot({ path: path.join(screenshots, "final-" + name + ".png") });
        }
        const citation = page.getByRole("button", { name: /^E-\d+$/ }).first();
        await citation.focus();
        await page.keyboard.press("Enter");
        const dialog = page.getByRole("dialog", { name: "Evidence details" });
        await dialog.waitFor();
        await page.keyboard.press("Escape");
        await dialog.waitFor({ state: "hidden" });
        if (!await citation.evaluate((element) => element === document.activeElement)) {
          throw new Error(name + " evidence dialog did not restore focus");
        }
        await page.getByRole("button", { name: "Failure analysis" }).click();
        await verifyPage(page, name + " analysis");
        await page.getByRole("button", { name: "Final report" }).click();
        await verifyPage(page, name + " report");
        if (errors.length) throw new Error(name + ": " + errors.join("; "));
        console.log(name + ": dashboard views, evidence modal and axe checks passed");
      } finally {
        await page.close();
      }
    }
  } finally {
    await browser.close();
  }
}

run().catch((error) => {
  process.exitCode = 1;
  console.error(error);
});
