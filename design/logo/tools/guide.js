// Print the usage guide to A4 PDF and a 2x PNG. Usage: node guide.js <usage-guide.html>
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const f = path.resolve(process.argv[2]); const base = f.replace(/\.html$/, '');
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
  await p.goto('file://' + f); await p.waitForTimeout(400);
  await p.screenshot({ path: base + '.png', clip: { x: 0, y: 0, width: 794, height: 1123 } });
  await p.pdf({ path: base + '.pdf', format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  await b.close();
})();
