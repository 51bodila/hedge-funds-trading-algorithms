// Saves every picture to assets/<name>-dark.png and assets/<name>-light.png at 2x.
const path = require("path");
const { chromium } = require("playwright");

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1000, height: 800 }, deviceScaleFactor: 2 });
  for (const name of ["flow", "fee-trap", "chart-speed", "chart-winners"]) {
    for (const theme of ["dark", "light"]) {
      await page.goto(`file://${path.join(__dirname, name + ".html")}?theme=${theme}`);
      await page.evaluate(() => document.fonts.ready);
      await page.locator("#picture").screenshot({ path: path.join(__dirname, "..", "assets", `${name}-${theme}.png`) });
    }
  }
  await browser.close();
})();
