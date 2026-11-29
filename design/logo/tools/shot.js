// Screenshot an HTML file (full page). Usage: node shot.js in.html out.png [width] [scale]
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [inp, out, w = '1600', s = '1'] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: 800 }, deviceScaleFactor: +s });
  await p.goto('file://' + path.resolve(inp)); await p.waitForTimeout(300);
  await p.screenshot({ path: out, fullPage: true }); await b.close();
})();
