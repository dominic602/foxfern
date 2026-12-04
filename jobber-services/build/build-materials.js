// Builds the materials CSV for Jobber and the Materials Price List & Takeoff Guide PDF.
// Run: node jobber-services/build/build-materials.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { list, MARKUP } = require('./materials');
const { JOBBER_HEADER, docCss, lockup, csvCell, esc } = require('./build');

const OUT = path.resolve(__dirname, '..');
const PREFIX = {
  'Mortar & Cement': 'Mortar', 'Sand & Aggregates': 'Aggregate', 'Concrete & Reinforcement': 'Concrete',
  'Brick & Block': 'Brick-Block', 'Natural Stone': 'Stone', 'Manufactured Stone': 'Mfg Stone',
  'Pavers & Hardscape': 'Paver', 'Retaining & Garden Walls': 'Wall Block', Chimney: 'Chimney',
  'Steel, Ties & Flashing': 'Steel-Flashing', 'Cleaning & Sealing': 'Clean-Seal', 'Rentals & Disposal': 'Rental-Disposal',
};
const fmt = (n) => '$' + (n < 1 ? n.toFixed(2) : n.toLocaleString(undefined, { minimumFractionDigits: n % 1 ? 2 : 0, maximumFractionDigits: 2 }));

// ── CSV ──
const rows = list.map((m) => {
  const name = `${PREFIX[m.group]} - ${m.name} (${m.unit})`;
  const desc = [m.name + '.', m.note, `Priced per ${m.unit}. Material only, labor quoted separately.`].filter(Boolean).join('\n');
  return [name, desc, 'Material', m.price.toFixed(2), m.cost.toFixed(2), 15, 'FALSE', '', '', 'TRUE'];
});
fs.writeFileSync(path.join(OUT, 'lomonaco-masonry-jobber-materials.csv'), [JOBBER_HEADER, ...rows].map((r) => r.map(csvCell).join(',')).join('\n') + '\n');

// ── Takeoff recipes: material per typical job size ──
const recipes = [
  ['Brick Repointing', 'per 100 sq ft', [
    ['Type S or N mortar mix, 80 lb', '3 bags'], ['Diamond blade / grinder wear', '1/3'], ['Plastic sheeting', '1/2 roll'], ['Masonry cleaner', '1/4 gal']]],
  ['Brick Veneer Wall', 'per 100 sq ft', [
    ['Face brick (675 + 5% waste)', '710 brick'], ['Type N or S mortar mix, 80 lb', '20 bags', 'or 6 bags masonry cement + 0.75 ton mason sand'],
    ['Brick ties (1 per 2.67 sq ft)', '38 ties'], ['Through-wall flashing + weeps', 'base length, weep every 24"']]],
  ['CMU Block Wall', 'per 100 sq ft', [
    ['8x8x16 block (112.5 + 3%)', '116 block'], ['Type S mortar mix, 80 lb', '9 bags'], ['Ladder reinforcement, 10 ft (every other course)', '8 pcs'], ['Core fill grout, 80 lb (if fully grouted)', '28 bags']]],
  ['Natural Thin Stone Veneer', 'per 100 sq ft', [
    ['Stone flats (+10–15%)', '112 sq ft', 'subtract 0.5 sq ft per lin ft of corners'], ['Metal lath (16 sq ft per sheet)', '7 sheets'],
    ['WRB, 2 layers', '1.3 rolls'], ['Type S mix for scratch coat 1/2"', '6 bags'], ['Veneer mortar for setting + grout', '11 bags'], ['Weep screed (along base)', 'base length ÷ 10']]],
  ['Manufactured Stone Veneer', 'per 100 sq ft', [
    ['Stone flats (+10%)', '110 sq ft', 'subtract 0.5 sq ft per lin ft of corners'], ['Metal lath', '7 sheets'], ['WRB, 2 layers', '1.3 rolls'],
    ['Type S mix scratch coat', '6 bags'], ['Polymer-modified veneer mortar', '11 bags'], ['Weep screed', 'base length ÷ 10']]],
  ['Paver Patio / Walk', 'per 100 sq ft', [
    ['Pavers (+5%; +10% herringbone/curves)', '105 sq ft'], ['Crushed stone base, 6" compacted', '2.7 tons', '4" for walks: 1.8 tons'], ['Concrete sand, 1" bedding', '0.5 ton'],
    ['Polymeric sand, 50 lb', '2 bags'], ['Geotextile fabric', '110 sq ft'], ['Edge restraint + spikes', 'perimeter ÷ 8 pcs, 1 spike per ft']]],
  ['Mortar-Set Flagstone', 'per 100 sq ft (on slab)', [
    ['Irregular flagstone', '1 ton'], ['Type S mortar mix (1" bed + joints)', '14 bags'], ['Bonding agent', '1/2 gal']]],
  ['Segmental Retaining Wall', 'per 30 face sq ft (10 ft long x 3 ft)', [
    ['Wall block, ~1 face sq ft each (+3%)', '31 block'], ['Wall cap', '10 lin ft'], ['Crushed stone leveling pad 24" x 6"', '0.75 ton'],
    ['Drainage stone (12" zone)', '1.5 tons'], ['Perforated drain pipe', '10 ft'], ['Cap adhesive', '1 tube']]],
  ['Chimney Crown Rebuild', 'per average crown (to 3 x 4 ft)', [
    ['Crack-resistant concrete, 80 lb', '3–4 bags'], ['Bond break foam', '1'], ['Masonry flashing sealant', '1 tube'], ['Crown coating', '1/2 gal']]],
  ['Steel Lintel Replacement', 'per opening up to 5 ft', [
    ['Steel angle (opening + 16")', '6.5 lin ft'], ['Through-wall flashing', '7 lin ft'], ['Weep vents', '3'], ['Type N mortar mix', '1–2 bags'], ['Matching brick (10% breakage)', '~20 brick']]],
  ['Fire Pit (round, 3 courses)', 'each', [
    ['Fire pit wall block', '36–48 block'], ['Steel ring insert', '1'], ['Crushed stone base', '0.5 ton'], ['Cap adhesive', '2 tubes'], ['Cap block / stone', 'pit circumference']]],
];
const waste = [
  ['Brick, block', '5%'], ['Retaining wall block', '3%'], ['Stone veneer, flats and corners', '10–15%'], ['Pavers, straight patterns', '5%'],
  ['Pavers, herringbone or curves', '10%'], ['Flagstone', '10–15%'], ['Mortar, sand, base', '10%'],
];

function html() {
  let t = `${lockup('Materials Price List<br>Dec 2026')}
  <h1 style="margin-top:22px">Materials &amp; <span class="accent">Takeoff Guide</span></h1>
  <p class="muted" style="margin:6px 0 0">Material prices loaded in Jobber. <b>Cost</b> = typical US contractor price before tax and delivery (Dec 2026). <b>Sell</b> = cost + ${Math.round(MARKUP * 100)}% markup. Prices vary by region and supplier: update them from your supplier's price sheet.</p>`;

  t += `<h2>How to Use It on a Quote</h2><ol style="margin:4px 0 0 18px;padding:0">
  <li>Add the labor line (e.g. <i>Walls - Natural Stone Veneer Installation</i>) with your measured quantity.</li>
  <li>Find the matching recipe below and multiply by your size (e.g. 240 sq ft = 2.4 × the "per 100 sq ft" amounts).</li>
  <li>Add each material from Jobber by typing its prefix (<i>Mortar</i>, <i>Stone</i>, <i>Paver</i>...). Round bags, pieces and tons <b>up</b>.</li>
  <li>Add delivery, dumpster and rentals if needed. Materials are set <b>Taxable</b>; labor is not.</li></ol>
  <div class="box"><b>Example: 240 sq ft natural stone veneer.</b> Flats 112 × 2.4 = 269 sq ft (minus corners) · Lath 7 × 2.4 = 17 sheets · WRB 3.1 → 4 rolls · Scratch mix 15 bags · Veneer mortar 27 bags · Weep screed for the base run.</div>`;

  t += `<h2>Takeoff Recipes</h2><div style="columns:2;column-gap:22px">`;
  for (const [name, per, items] of recipes) {
    t += `<div style="break-inside:avoid;margin-bottom:10px"><h3>${esc(name)} <span class="muted" style="font-family:Inter;font-weight:400;font-size:9pt">${esc(per)}</span></h3>
    <table style="font-size:9pt">${items.map((i) => `<tr><td>${esc(i[0])}${i[2] ? `<br><span class="muted" style="font-size:8pt">${esc(i[2])}</span>` : ''}</td><td style="text-align:right;white-space:nowrap"><b>${esc(i[1])}</b></td></tr>`).join('')}</table></div>`;
  }
  t += `<div style="break-inside:avoid"><h3>Waste Factors</h3><table style="font-size:9pt">${waste.map((w) => `<tr><td>${w[0]}</td><td style="text-align:right"><b>${w[1]}</b></td></tr>`).join('')}</table></div></div>`;

  t += `<h2 class="pb">Price List</h2>`;
  let last = '';
  let rowsHtml = '';
  const flush = () => { if (rowsHtml) t += `<table style="font-size:8.6pt;margin-bottom:6px"><tr><th style="width:38%">Item</th><th style="width:8%">Unit</th><th style="width:8%;text-align:right">Cost</th><th style="width:8%;text-align:right">Sell</th><th>Coverage / notes</th></tr>${rowsHtml}</table>`; rowsHtml = ''; };
  for (const m of list) {
    if (m.group !== last) { flush(); t += `<h3 style="margin-top:10px;color:#B4532F;break-after:avoid">${esc(m.group)}</h3>`; last = m.group; }
    rowsHtml += `<tr style="break-inside:avoid"><td>${esc(m.name)}</td><td>${esc(m.unit)}</td><td style="text-align:right">${fmt(m.cost)}</td><td style="text-align:right"><b>${fmt(m.price)}</b></td><td class="muted">${esc(m.note)}</td></tr>`;
  }
  flush();
  t += `<p class="muted" style="margin-top:14px;text-align:center;font-family:Cinzel;font-weight:600;letter-spacing:2px">MADE TO BE LEANED ON</p>`;
  return `<!DOCTYPE html><html><head><style>${docCss}</style></head><body>${t}</body></html>`;
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const tmp = path.join(__dirname, '.mat.html');
  fs.writeFileSync(tmp, html());
  await page.goto('file://' + tmp, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: path.join(OUT, 'Lomonaco-Masonry-Materials-Takeoff-Guide.pdf'), format: 'Letter', printBackground: true, preferCSSPageSize: true });
  fs.unlinkSync(tmp);
  await browser.close();
  console.log(`Built ${list.length} materials`);
})();
