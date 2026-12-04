// Builds: Jobber CSV, one JPG per service, Service Menu PDF, Estimating Guide PDF.
// Run: node jobber-services/build/build.js  (needs Playwright + Chromium)
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const services = require('./services');
const { LABOR_NOTE } = require('./services');
const { scenes, C } = require('./scenes');

const OUT = path.resolve(__dirname, '..');
const IMG = path.join(OUT, 'images');
const FONT_DIR = process.env.CINZEL_DIR || path.join(__dirname, 'fonts');
fs.mkdirSync(IMG, { recursive: true });

const fontCss = `
@font-face{font-family:Cinzel;font-weight:600;src:url(file://${FONT_DIR}/Cinzel-600.ttf)}
@font-face{font-family:Cinzel;font-weight:700;src:url(file://${FONT_DIR}/Cinzel-700.ttf)}
`;

const slug = (s) => s.toLowerCase().replace(/&/g, 'and').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const money = (n) => (n === 0 ? 'FREE' : '$' + (Number.isInteger(n) ? n.toLocaleString() : n.toFixed(2)));
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');

const GROUPS = {
  Inspection: 'Inspection', Repair: 'Repair & Restoration', Chimney: 'Chimney', Steps: 'Steps & Stoops',
  Hardscape: 'Patios & Walkways', Walls: 'Walls & Veneer', Outdoor: 'Outdoor Living', Site: 'Site Prep & Demo', Labor: 'General Labor',
};

services.forEach((s, i) => {
  s.num = String(i + 1).padStart(2, '0');
  s.jobberName = `${s.group} - ${s.name} (per ${s.unit.replace(/^per /, '').replace(/^each$/, 'each')})`.replace('(per each)', '(each)');
  s.file = `${s.num}-${slug(s.name)}.jpg`;
});

// ── Logo: stone arch, terracotta trowel keystone ──
function archIcon(size = 60, stone = C.black, key = C.terra) {
  const cx = 50, cy = 62, ro = 44, ri = 26;
  const segs = [];
  const n = 7; // 6 voussoirs + keystone slot
  for (let k = 0; k < n; k++) {
    const a0 = Math.PI - (k / n) * Math.PI + 0.025, a1 = Math.PI - ((k + 1) / n) * Math.PI - 0.025;
    if (k === 3) continue;
    const p = (r, a) => `${(cx + r * Math.cos(a)).toFixed(1)},${(cy - r * Math.sin(a)).toFixed(1)}`;
    segs.push(`<path d="M${p(ri, a0)} L${p(ro, a0)} A${ro} ${ro} 0 0 1 ${p(ro, a1)} L${p(ri, a1)} A${ri} ${ri} 0 0 0 ${p(ri, a0)}Z" fill="${stone}"/>`);
  }
  return `<svg width="${size}" height="${size}" viewBox="0 0 100 100"><g>${segs.join('')}
    <polygon points="44,12 56,12 53,44 50,50 47,44" fill="${key}"/><rect x="47.5" y="2" width="5" height="11" rx="2" fill="${stone}"/>
    <rect x="2" y="64" width="44" height="9" fill="${stone}"/><rect x="54" y="64" width="44" height="9" fill="${stone}"/></g></svg>`;
}

// ── CSV ──
function csvCell(v) {
  const s = String(v ?? '');
  return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
}
function description(s) {
  const lines = [s.scope, ''];
  if (s.includes.length) lines.push('INCLUDES:', ...s.includes.map((x) => '• ' + x), '');
  if (s.excludes.length) lines.push('NOT INCLUDED:', ...s.excludes.map((x) => '• ' + x), '');
  lines.push(s.price === 0 ? 'No cost, no obligation.' : `Priced ${s.unit === 'each' ? 'each' : 'per ' + s.unit.replace(/^per /, '')}. ${LABOR_NOTE}`);
  return lines.join('\n');
}
// Matches Jobber's own sample file (product-and-services-import-example.csv)
const JOBBER_HEADER = ['Name', 'Description', 'Category', 'Unit Price', 'Unit Cost', 'Duration Minutes', 'Quantity Enabled', 'Minimum Quantity', 'Maximum Quantity', 'Taxable'];
const rows = services.map((s) => [s.jobberName, description(s), 'Service', s.price.toFixed(2), '', s.duration || 60, 'FALSE', '', '', 'FALSE']);
fs.writeFileSync(path.join(OUT, 'lomonaco-masonry-jobber-services.csv'), [JOBBER_HEADER, ...rows].map((r) => r.map(csvCell).join(',')).join('\n') + '\n');

// ── HTML pieces ──
function cardHtml(s) {
  return `<!DOCTYPE html><html><head><style>${fontCss}
  *{margin:0;padding:0;box-sizing:border-box} body{width:1200px;height:900px;overflow:hidden;font-family:Inter}
  .art{width:1200px;height:900px;position:absolute;inset:0}
  .band{position:absolute;left:0;right:0;bottom:0;height:150px;background:${C.black};display:flex;align-items:center;padding:0 44px;gap:28px}
  .t{font-family:Cinzel;font-weight:700;color:#fff;font-size:${s.name.length > 34 ? 38 : 46}px;line-height:1.1;letter-spacing:.5px}
  .g{color:${C.terra};font-weight:700;font-size:20px;letter-spacing:3px;text-transform:uppercase;margin-bottom:8px}
  .brand{margin-left:auto;text-align:center;color:${C.lime};font-family:Cinzel;font-weight:700;font-size:17px;letter-spacing:2px;line-height:1.2}
  .brand small{display:block;color:${C.terra};font-weight:600;font-size:13px;letter-spacing:3px}
  </style></head><body>
  <svg class="art" viewBox="0 0 800 600" preserveAspectRatio="xMidYMid slice">${scenes[s.scene]()}</svg>
  <div class="band"><div><div class="g">${esc(GROUPS[s.group])}</div><div class="t">${esc(s.name)}</div></div>
  <div class="brand">${archIcon(54, C.lime, C.terra)}<br>LOMONACO<small>MASONRY</small></div></div></body></html>`;
}

const docCss = `${fontCss}
@page{size:Letter;margin:0.55in 0.6in}
*{box-sizing:border-box} body{font-family:Inter;color:${C.black};font-size:10.5pt;line-height:1.45;margin:0;background:#fff}
h1,h2,h3{font-family:Cinzel;font-weight:700;margin:0} h1{font-size:28pt;letter-spacing:1px} h2{font-size:16pt;margin:18px 0 8px;border-bottom:2px solid ${C.deep};padding-bottom:4px}
h3{font-size:11.5pt} .accent{color:${C.deep}} .muted{color:#6b635c}
table{border-collapse:collapse;width:100%} td,th{border-bottom:1px solid #ddd5c8;padding:5px 6px;text-align:left;vertical-align:top} th{font-size:8.5pt;letter-spacing:1px;text-transform:uppercase;color:${C.deep}}
.lockup{display:flex;align-items:center;gap:14px} .wm{font-family:Cinzel;font-weight:700;font-size:20pt;letter-spacing:1px;line-height:1}
.wm small{display:block;font-weight:600;color:${C.deep};font-size:10.5pt;letter-spacing:4px;margin-top:3px}
.pb{page-break-before:always} .box{border:1.5px solid ${C.sand};border-radius:8px;padding:10px 14px;margin:10px 0}
ul{margin:4px 0 4px 18px;padding:0} li{margin:1px 0}
`;
const lockup = (sub) => `<div class="lockup">${archIcon(56)}<div class="wm">LOMONACO<small>— MASONRY —</small></div><div style="margin-left:auto;text-align:right" class="muted">${sub}</div></div>`;

function menuHtml() {
  let body = `${lockup('Labor Service Menu<br>Updated Dec 2026')}
  <h1 style="margin-top:22px">Service Menu &amp; <span class="accent">Scopes of Work</span></h1>
  <p class="muted" style="margin:6px 0 0">Labor-only rates as loaded in Jobber. Materials are quoted separately. Internal use: starting prices, adjust per job.</p>`;
  let last = '';
  for (const s of services) {
    if (s.group !== last) { body += `<h2>${GROUPS[s.group]}</h2>`; last = s.group; }
    body += `<div style="display:flex;gap:14px;padding:9px 0;border-bottom:1px solid #e6dfd3;break-inside:avoid">
      <img src="file://${IMG}/${s.file}" style="width:150px;height:112px;object-fit:cover;border-radius:6px;flex:none">
      <div style="flex:1"><div style="display:flex;align-items:baseline"><h3>${esc(s.name)}</h3><div style="margin-left:auto;font-weight:700;white-space:nowrap">${money(s.price)} <span class="muted" style="font-weight:400">/ ${esc(s.unit.replace(/^per /, ''))}</span></div></div>
      <div style="margin:2px 0 3px">${esc(s.scope)}</div>
      <div style="font-size:9pt"><b class="accent">Includes:</b> ${s.includes.map(esc).join(' · ')}${s.excludes.length ? `<br><b class="muted">Not included:</b> <span class="muted">${s.excludes.map(esc).join(' · ')}</span>` : ''}</div>
      <div class="muted" style="font-size:8pt;margin-top:2px">Photo: images/${s.file}</div></div></div>`;
  }
  return `<!DOCTYPE html><html><head><style>${docCss}</style></head><body>${body}</body></html>`;
}

function guideHtml() {
  const prod = [
    ['Brick repointing', 'sq ft', '40–60 per mason', '$12'],
    ['Stone repointing', 'sq ft', '30–45 per mason', '$15'],
    ['Chimney repointing', 'sq ft', '30–40 per mason', '$16'],
    ['Brick veneer', 'sq ft', '60–90 per mason', '$16'],
    ['Natural stone veneer', 'sq ft', '25–40 per mason', '$22'],
    ['CMU block wall', 'sq ft', '90–130 per mason', '$10'],
    ['Paver install (base done)', 'sq ft', '150–250 per 2-man crew', '$12'],
    ['Segmental retaining wall', 'face sq ft', '50–80 per 2-man crew', '$25'],
    ['Chimney crown rebuild', 'each', '1 per mason + helper', '$650'],
    ['Step rebuild', 'step', '1–2 per mason + helper', '$450'],
  ];
  const adj = [
    ['Second-story work (ladder / staging)', '+15–25%'],
    ['Third story or steep roof', '+30–40%'],
    ['Historic brick / lime mortar / color match', '+20–30%'],
    ['Tight access, hand-carry everything', '+10–15%'],
    ['Cold-weather work (heaters, blankets)', '+15–20%'],
    ['Very small quantity (under ~50 sq ft)', 'Use Small Job Minimum'],
  ];
  const checklist = [
    ['Mortar joints', 'Recessed, crumbling, sandy, missing, hard cement on soft brick'],
    ['Brick / stone faces', 'Spalling, cracks, missing units, efflorescence, staining'],
    ['Cracks', 'Step cracks, vertical, horizontal. Width, length, active or old?'],
    ['Chimney', 'Crown cracks, cap, flashing, leaning, spalled brick, white staining'],
    ['Steps & stoops', 'Loose treads, settling, riser heights, trip hazards, rail posts'],
    ['Walls', 'Leaning, bulging, drainage, weep holes, cap stones'],
    ['Lintels / openings', 'Rust jacking, sagging, cracks at corners'],
    ['Foundation', 'Parging, cracks, moisture, grading toward house'],
    ['Patios / walks', 'Sunken or heaved areas, joint sand, edging, drainage'],
    ['Access', 'Height, roof pitch, ladder/scaffold, parking, hand-carry distance'],
  ];
  return `<!DOCTYPE html><html><head><style>${docCss}</style></head><body>
  ${lockup('Estimating Guide<br>Dec 2026')}
  <h1 style="margin-top:22px">Estimate <span class="accent">Fast</span>. Price It Right.</h1>
  <p class="muted" style="margin:6px 0 0">How to use the Lomonaco Masonry service menu in Jobber, from first call to sent quote.</p>

  <h2>1 · The Flow</h2>
  <table><tr><th style="width:26%">Step</th><th>What you do in Jobber</th></tr>
  <tr><td><b>Request comes in</b></td><td>Customer books the <b>FREE Masonry Inspection &amp; Estimate</b> online, by phone or by text. Create a <b>Request</b> and schedule the assessment.</td></tr>
  <tr><td><b>Site visit</b></td><td>Walk the property with the checklist on page 3. Measure everything and take photos in the Jobber app on the assessment.</td></tr>
  <tr><td><b>Build the quote</b></td><td>Convert the request to a <b>Quote</b>. Type part of a service name (e.g. "Chimney", "Repair") to pull the line item: scope, unit and price fill in automatically. Enter your measured quantity.</td></tr>
  <tr><td><b>Adjust</b></td><td>Edit the unit price on that quote for height, access or historic work (see adjusters below). Add <b>Small Job Minimum</b> if the total is low.</td></tr>
  <tr><td><b>Materials</b></td><td>Add material lines (coming next). Every labor line already says "Materials quoted separately."</td></tr>
  <tr><td><b>Send</b></td><td>Attach your site photos and send. Turn on <b>optional line items</b> to offer upgrades like sealing or a chimney cap.</td></tr></table>

  <h2>2 · One-Time Setup in Jobber</h2>
  <ol style="margin:4px 0 0 18px;padding:0">
  <li><b>Import the CSV.</b> Gear icon → Settings → <b>Products &amp; Services</b> → Import. The file uses the same columns as Jobber's own sample file. Upload <b>lomonaco-masonry-jobber-services.csv</b>.</li>
  <li><b>Add the photos.</b> Open each service and upload its image from the <b>images</b> folder. File names start with the same number as the menu, e.g. <i>01-free-masonry-inspection-and-estimate.jpg</i>. Swap in your own job photos as you finish jobs: real work sells better.</li>
  <li><b>Unit cost.</b> Left blank on purpose. Enter your wage cost per unit to see job profit on quotes.</li>
  <li><b>Taxable.</b> Labor is set to not taxable; materials are set to taxable. Check your state's rules: some states tax labor on real property.</li>
  <li><b>Free inspection booking.</b> Settings → <b>Requests</b> / <b>Online Booking</b>: turn on the request form, name it "Free Masonry Inspection," and add questions: <i>What needs work? (brick, chimney, steps, walls, patio)</i> · <i>Photos</i> · <i>Best time for a visit</i>. Put the booking link on your website, Google Business Profile and texts.</li>
  <li><b>Quote template.</b> Save a quote with your intro, warranty and payment terms (e.g. deposit, balance on completion) so every quote looks the same.</li></ol>

  <h2 class="pb">3 · Measuring Cheat Sheet</h2>
  <table><tr><th style="width:28%">Unit</th><th>How to measure</th></tr>
  <tr><td><b>sq ft</b> (walls, repointing)</td><td>Length × height. Subtract openings bigger than 10 sq ft. Round up to the next 5.</td></tr>
  <tr><td><b>sq ft</b> (chimney)</td><td>Add up all four sides: (width + depth) × 2 × exposed height.</td></tr>
  <tr><td><b>sq ft</b> (patio)</td><td>Length × width. Odd shapes: break into rectangles and triangles. Add 5–10% for curves and cuts.</td></tr>
  <tr><td><b>face sq ft</b> (retaining)</td><td>Length × total height, including the buried base course.</td></tr>
  <tr><td><b>linear ft</b></td><td>Crack length along the stepped joint, or wall / footing length.</td></tr>
  <tr><td><b>vertical ft</b></td><td>Chimney height from the roofline (high side) to the top of the stack.</td></tr>
  <tr><td><b>each / per step</b></td><td>Count them. One step = one tread + riser.</td></tr></table>

  <h2>4 · Price Adjusters</h2>
  <p style="margin:2px 0 6px">Raise the unit price on the quote line instead of adding a separate line, so the customer sees one clean number.</p>
  <table><tr><th>Condition</th><th style="width:28%">Add to unit price</th></tr>${adj.map((a) => `<tr><td>${a[0]}</td><td><b>${a[1]}</b></td></tr>`).join('')}</table>

  <h2>5 · Check Your Numbers</h2>
  <p style="margin:2px 0 6px">Typical output to sanity-check a price: <b>labor cost per unit = (crew days × crew day cost) ÷ quantity</b>. Your unit price should be at least <b>1.5–2×</b> that cost to cover overhead and profit.</p>
  <table style="break-inside:avoid"><tr><th>Work</th><th>Unit</th><th>Typical output / day</th><th>Menu rate</th></tr>${prod.map((p) => `<tr><td>${p[0]}</td><td>${p[1]}</td><td>${p[2]}</td><td>${p[3]}</td></tr>`).join('')}</table>
  <div class="box"><b>Example.</b> 300 sq ft of brick repointing at about 50 sq ft/day = 6 mason-days. At $480/day wage + burden that's $2,880 cost, or $9.60/sq ft. Menu price $12 → $3,600 labor. If your costs are higher, raise the menu price in Jobber once and every future quote updates.</div>

  <h2 class="pb">6 · Free Inspection Checklist</h2>
  <p class="muted" style="margin:2px 0 8px">Customer: ______________________________ &nbsp; Address: ______________________________ &nbsp; Date: __________</p>
  <table><tr><th style="width:4%"></th><th style="width:20%">Area</th><th style="width:36%">Look for</th><th>Notes / measurements</th></tr>
  ${checklist.map((c) => `<tr style="height:44px"><td>☐</td><td><b>${c[0]}</b></td><td style="font-size:9pt">${c[1]}</td><td></td></tr>`).join('')}</table>
  <div class="box" style="margin-top:12px"><b>Before you leave:</b> ☐ Photos of every area &nbsp; ☐ All measurements written down &nbsp; ☐ Told the customer what's urgent vs. what can wait &nbsp; ☐ Said when the quote is coming (48 hrs)</div>
  <p class="muted" style="margin-top:14px;text-align:center;font-family:Cinzel;font-weight:600;letter-spacing:2px">MADE TO BE LEANED ON</p>
  </body></html>`;
}

module.exports = { JOBBER_HEADER, archIcon, docCss, lockup, fontCss, csvCell, slug, esc };
if (require.main === module) (async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 900 } });
  for (const s of services) {
    const tmpc = path.join(__dirname, '.card.html');
    fs.writeFileSync(tmpc, cardHtml(s));
    await page.goto('file://' + tmpc, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(IMG, s.file), type: 'jpeg', quality: 88 });
  }
  fs.rmSync(path.join(__dirname, '.card.html'), { force: true });
  for (const [file, html] of [['Lomonaco-Masonry-Service-Menu.pdf', menuHtml()], ['Lomonaco-Masonry-Estimating-Guide.pdf', guideHtml()]]) {
    const tmp = path.join(__dirname, '.tmp.html');
    fs.writeFileSync(tmp, html);
    await page.goto('file://' + tmp, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.pdf({ path: path.join(OUT, file), format: 'Letter', printBackground: true, preferCSSPageSize: true });
    fs.unlinkSync(tmp);
  }
  await browser.close();
  console.log(`Built ${services.length} services`);
})();
