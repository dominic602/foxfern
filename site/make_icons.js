// Redraws favicon.ico (16, 32 and 48 px) and assets/img/apple-touch-icon.png (180 px) from assets/img/favicon.svg,
// which build.py writes from favicon_svg(). Run from site/ after changing that drawing, then build again:
//   node make_icons.js        (needs Playwright and its Chromium)
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const HERE = __dirname;
const svg = fs.readFileSync(path.join(HERE, 'assets/img/favicon.svg'));

async function render(page, n) {
  await page.setViewportSize({ width: n, height: n });
  await page.setContent(`<html><body style="margin:0"><img src="data:image/svg+xml;base64,${svg.toString('base64')}" width="${n}" height="${n}" style="display:block"></body></html>`);
  await page.waitForFunction(() => document.images[0].complete);
  return page.screenshot({ clip: { x: 0, y: 0, width: n, height: n } });
}

// An .ico file holding PNG images, which every current browser and Windows reads.
function ico(images) {
  const head = Buffer.alloc(6 + 16 * images.length);
  head.writeUInt16LE(0, 0);
  head.writeUInt16LE(1, 2);
  head.writeUInt16LE(images.length, 4);
  let offset = head.length;
  images.forEach(([n, png], i) => {
    const e = 6 + 16 * i;
    head.writeUInt8(n, e);
    head.writeUInt8(n, e + 1);
    head.writeUInt16LE(1, e + 4);
    head.writeUInt16LE(32, e + 6);
    head.writeUInt32LE(png.length, e + 8);
    head.writeUInt32LE(offset, e + 12);
    offset += png.length;
  });
  return Buffer.concat([head, ...images.map(([, png]) => png)]);
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: 1 });
  const small = [];
  for (const n of [16, 32, 48]) small.push([n, await render(page, n)]);
  fs.writeFileSync(path.join(HERE, 'favicon.ico'), ico(small));
  fs.writeFileSync(path.join(HERE, 'assets/img/apple-touch-icon.png'), await render(page, 180));
  await browser.close();
  console.log('Wrote favicon.ico (16, 32, 48 px) and assets/img/apple-touch-icon.png (180 px).');
})();
