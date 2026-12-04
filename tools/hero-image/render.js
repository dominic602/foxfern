// Renders arch.html to a JPEG. Usage: node render.js out.jpg w h cx cy vh
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [out, w, h, cx, cy, vh] = process.argv.slice(2);
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 800, height: 600 } });
  p.on('pageerror', e => { console.error(e.message); process.exit(1); });
  await p.goto('file://' + path.resolve(__dirname, 'arch.html') + `?w=${w}&h=${h}&cx=${cx}&cy=${cy}&vh=${vh}`);
  await p.waitForFunction(() => window.ready === true, null, { timeout: 300000 });
  const url = await p.evaluate(() => window.shot());
  fs.writeFileSync(out, Buffer.from(url.split(',')[1], 'base64'));
  await b.close();
})();
