// Film a board's timeline: pause every animation and seek to each time, then screenshot.
// Usage: node tools/film.js <board.dc.html> <outDir> <w> <h> <theme light|dark> <t1,t2,...ms> [--reduced]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const [board, out, w, h, theme, tsArg, flag] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  let html = fs.readFileSync(board, 'utf8').replace(/<script src="\.\/support\.js"><\/script>/, '')
    .replace(/\{\{\s*theme\s*\}\}/g, theme === 'dark' ? 'dark' : '').replace(/<script type="text\/x-dc"[\s\S]*?<\/script>/, '');
  const tmp = path.join(path.dirname(board), '.__film.html'); fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: +h } });
  if (flag === '--reduced') await p.emulateMedia({ reducedMotion: 'reduce' });
  await p.goto('file://' + path.resolve(tmp), { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  for (const t of tsArg.split(',')) {
    await p.evaluate(t => { document.getAnimations().forEach(a => { a.pause(); a.currentTime = Number(t); }); }, t);
    await p.waitForTimeout(30);
    await p.screenshot({ path: `${out}/f_${String(t).padStart(5, '0')}.png`, clip: { x: 0, y: 0, width: +w, height: +h } });
  }
  fs.unlinkSync(tmp); await b.close();
})();
