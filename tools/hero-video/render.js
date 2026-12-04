// Renders scene.html to numbered JPEG frames with headless Chromium.
// Usage: node render.js <outDir> [width] [height] [fps] [onlyTimes,comma,separated]
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const [outDir = 'frames', w = '1600', h = '900', fps = '24', only] = process.argv.slice(2);
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: +w, height: +h } });
  page.on('pageerror', e => { console.error('PAGE ERROR', e.message); process.exit(1); });
  await page.goto('file://' + path.resolve(__dirname, 'scene.html') + `?w=${w}&h=${h}`);
  await page.waitForFunction(() => window.ready === true);
  const T = 16;
  const times = only ? only.split(',').map(Number) : Array.from({ length: T * +fps }, (_, i) => i / +fps);
  let i = 0;
  for (const t of times) {
    const t0 = Date.now();
    const url = await page.evaluate(tt => window.renderFrame(tt), t);
    fs.writeFileSync(path.join(outDir, `f${String(i).padStart(4, '0')}.jpg`), Buffer.from(url.split(',')[1], 'base64'));
    if (i % 24 === 0 || only) console.log(`frame ${i} t=${t.toFixed(2)} ${Date.now() - t0}ms`);
    i++;
  }
  await browser.close();
})();
