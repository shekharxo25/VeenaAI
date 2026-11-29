// Renders .dc.html boards locally for design review.
// Usage: node render.js <outDir> <theme light|dark|both> <scale 1|2> <board.dc.html> [more boards...]
// Replaces {{theme}} with '' or 'dark', drops the canvas support.js, waits for web fonts, screenshots at the board's $preview size.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const [outDir, themeArg, scaleArg, ...boards] = process.argv.slice(2);
  const themes = themeArg === 'both' ? ['light', 'dark'] : [themeArg];
  const scale = Number(scaleArg) || 1;
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  for (const b of boards) {
    const src = fs.readFileSync(b, 'utf8');
    const m = src.match(/"\$preview":\{"width":(\d+),"height":(\d+)\}/);
    const w = m ? Number(m[1]) : 390, h = m ? Number(m[2]) : 844;
    for (const theme of themes) {
      let html = src.replace(/<script src="\.\/support\.js"><\/script>/, '')
        .replace(/\{\{\s*theme\s*\}\}/g, theme === 'dark' ? 'dark' : '')
        .replace(/<script type="text\/x-dc"[\s\S]*?<\/script>/, '');
      const tmp = path.join(path.dirname(b), `.__render_${path.basename(b)}.html`);
      fs.writeFileSync(tmp, html);
      const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: scale });
      const errors = [];
      page.on('console', msg => { if (msg.type() === 'error') errors.push(msg.text()); });
      await page.goto('file://' + path.resolve(tmp), { waitUntil: 'networkidle', timeout: 30000 }).catch(e => errors.push(String(e)));
      await page.evaluate(() => document.fonts && document.fonts.ready);
      await page.waitForTimeout(900); // let once-only entrance animations finish
      const name = path.basename(b).replace('.dc.html', '') + (themes.length > 1 || theme === 'dark' ? `-${theme}` : '') + '.png';
      await page.screenshot({ path: path.join(outDir, name), clip: { x: 0, y: 0, width: w, height: h } });
      // overflow check: text that spills out of its box horizontally
      const over = await page.evaluate(() => {
        const out = [];
        document.querySelectorAll('.scr *').forEach(el => {
          const cs = getComputedStyle(el);
          if (el.children.length === 0 && el.scrollWidth > el.clientWidth + 1 && cs.overflow !== 'visible' && cs.display !== 'inline') out.push((el.className || el.tagName) + ': ' + (el.textContent || '').trim().slice(0, 40));
        });
        return out.slice(0, 8);
      });
      if (errors.length || over.length) console.log(name, errors.length ? 'ERRORS: ' + errors.join(' | ') : '', over.length ? 'OVERFLOW: ' + over.join(' | ') : '');
      else console.log(name, 'ok');
      await page.close();
      fs.unlinkSync(tmp);
    }
  }
  await browser.close();
})();
