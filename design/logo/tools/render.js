// Render SVG files to transparent PNGs at exact pixel sizes (the logo skill's render_png.py equivalent).
// Usage: node render.js <outDir> <size[,size...]> <file.svg> [more.svg]   size: 512 (height) or 1200w (width)
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
(async () => {
  const [outDir, sizesArg, ...files] = process.argv.slice(2);
  const sizes = sizesArg.split(',');  // '512' = height in px, '1200w' = width in px
  fs.mkdirSync(outDir, { recursive: true });
  const b = await chromium.launch();
  for (const f of files) {
    const svg = fs.readFileSync(f, 'utf8');
    const m = svg.match(/viewBox="([\d.\s-]+)"/); const vb = m ? m[1].split(/\s+/).map(Number) : [0, 0, 256, 256];
    for (const s of sizes) {
      const byW = String(s).endsWith('w'); const n = parseFloat(s);
      const w = byW ? n : Math.round(n * vb[2] / vb[3]); const h = byW ? Math.round(n * vb[3] / vb[2]) : n;
      const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
      await p.setContent(`<html><body style="margin:0;background:transparent"><img src="data:image/svg+xml;base64,${Buffer.from(svg).toString('base64')}" width="${w}" height="${h}" style="display:block"></body></html>`);
      await p.waitForTimeout(50);
      const out = path.join(outDir, path.basename(f, '.svg') + `-${s}.png`);
      await p.screenshot({ path: out, omitBackground: true, clip: { x: 0, y: 0, width: w, height: h } });
      await p.close();
    }
  }
  await b.close();
  console.log('rendered', files.length, 'files at', sizes.join(','));
})();
