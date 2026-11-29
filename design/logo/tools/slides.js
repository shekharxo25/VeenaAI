// Export each <section class="slide"> of board.html to <outDir>/<data-name>.png at 1920x1080.
// Usage: node slides.js board.html outDir [scale]
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [inp, outDir, s = '1'] = process.argv.slice(2);
  fs.mkdirSync(outDir, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: +s });
  await p.route(/fonts\.(googleapis|gstatic)\.com/, r => r.abort());   // render with the local @font-face files
  await p.goto('file://' + path.resolve(inp), { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  const els = await p.$$('section.slide');
  for (const el of els) {
    const name = await el.getAttribute('data-name');
    await el.screenshot({ path: path.join(outDir, name + '.png') });
  }
  await b.close(); console.log('exported', els.length, 'slides to', outDir);
})();
