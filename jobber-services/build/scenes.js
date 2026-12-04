// Flat-style SVG illustrations, one per scene key. Canvas 800x600.
const C = {
  black: '#1A1817', lime: '#F2EBDF', terra: '#D9785A', deep: '#B4532F', sand: '#B9AE9C',
  brick: '#B4532F', brick2: '#C4633F', brick3: '#A44A2A', mortar: '#D8CFC0', sky: '#F2EBDF',
  grass: '#8F9A6B', soil: '#7A5F48', gravel: '#A69C8C', stone1: '#B9AE9C', stone2: '#9E9382', stone3: '#CFC5B4',
  steel: '#5B5550', fire: '#E9A23B',
};

// deterministic pseudo-random
function rng(seed) { let s = seed; return () => ((s = (s * 9301 + 49297) % 233280) / 233280); }

function brickWall(x, y, w, h, o = {}) {
  const bw = o.bw || 60, bh = o.bh || 22, j = o.j || 5;
  const r = rng(o.seed || 7);
  const cols = [C.brick, C.brick2, C.brick3];
  let s = `<g><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${o.mortar || C.mortar}"/>`;
  s += `<clipPath id="c${x}${y}"><rect x="${x}" y="${y}" width="${w}" height="${h}"/></clipPath><g clip-path="url(#c${x}${y})">`;
  let row = 0;
  for (let yy = y + j / 2; yy < y + h; yy += bh + j, row++) {
    const off = row % 2 ? -(bw + j) / 2 : 0;
    for (let xx = x + off + j / 2; xx < x + w; xx += bw + j) {
      let fill = cols[Math.floor(r() * 3)];
      if (o.mark && o.mark(xx - x, yy - y, row)) fill = o.markFill || C.lime;
      s += `<rect x="${xx}" y="${yy}" width="${bw}" height="${bh}" rx="2" fill="${fill}"/>`;
    }
  }
  return s + '</g></g>';
}

function stoneWall(x, y, w, h, seed = 3, mortar = C.mortar) {
  const r = rng(seed);
  let s = `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${mortar}"/>`;
  s += `<clipPath id="s${x}${y}"><rect x="${x}" y="${y}" width="${w}" height="${h}"/></clipPath><g clip-path="url(#s${x}${y})">`;
  const cols = [C.stone1, C.stone2, C.stone3, '#A89D8A'];
  for (let yy = y + 4; yy < y + h; ) {
    const rh = 34 + r() * 30;
    for (let xx = x - 20 * r(); xx < x + w; ) {
      const sw = 50 + r() * 70;
      const p = [[xx + 4 + r() * 6, yy + 3 + r() * 4], [xx + sw - 4 - r() * 6, yy + 3 + r() * 4], [xx + sw - 3 - r() * 4, yy + rh - 3 - r() * 4], [xx + 3 + r() * 6, yy + rh - 4 - r() * 4]];
      s += `<polygon points="${p.map((q) => q.join(',')).join(' ')}" fill="${cols[Math.floor(r() * 4)]}" stroke="${C.black}" stroke-opacity=".15"/>`;
      xx += sw;
    }
    yy += rh;
  }
  return s + '</g>';
}

const bg = (fill = C.sky) => `<rect width="800" height="600" fill="${fill}"/>`;
const ground = (y = 520) => `<rect x="0" y="${y}" width="800" height="${600 - y}" fill="${C.sand}"/><rect x="0" y="${y}" width="800" height="6" fill="${C.black}" opacity=".12"/>`;
const sun = `<circle cx="690" cy="90" r="38" fill="${C.terra}" opacity=".35"/>`;

function trowel(x, y, rot = -30, sc = 1) {
  return `<g transform="translate(${x},${y}) rotate(${rot}) scale(${sc})">
    <polygon points="0,0 90,-30 90,30" fill="${C.terra}" stroke="${C.black}" stroke-width="3"/>
    <rect x="88" y="-5" width="30" height="10" fill="${C.steel}"/>
    <rect x="116" y="-11" width="60" height="22" rx="10" fill="${C.black}"/></g>`;
}
function house(x, y, w, h) {
  return brickWall(x, y, w, h, { seed: 11 }) +
    `<polygon points="${x - 30},${y} ${x + w / 2},${y - 130} ${x + w + 30},${y}" fill="${C.black}"/>`;
}

const S = {};

S.inspection = () => bg() + sun + brickWall(60, 120, 520, 400, { seed: 5 }) + ground() +
  `<line x1="300" y1="160" x2="340" y2="230" stroke="${C.black}" stroke-width="4"/><line x1="340" y1="230" x2="320" y2="300" stroke="${C.black}" stroke-width="4"/>
   <circle cx="330" cy="235" r="85" fill="${C.lime}" fill-opacity=".35" stroke="${C.black}" stroke-width="12"/>
   <rect x="380" y="300" width="34" height="130" rx="12" transform="rotate(-40 397 365)" fill="${C.black}"/>
   <g transform="translate(560,250)"><rect width="190" height="250" rx="10" fill="#fff" stroke="${C.black}" stroke-width="5"/>
   <rect x="60" y="-16" width="70" height="30" rx="6" fill="${C.black}"/>
   ${[0, 1, 2, 3, 4].map((i) => `<rect x="24" y="${40 + i * 40}" width="22" height="22" rx="3" fill="none" stroke="${C.black}" stroke-width="3"/><polyline points="${28},${51 + i * 40} ${34},${58 + i * 40} ${44},${44 + i * 40}" fill="none" stroke="${C.deep}" stroke-width="4" ${i > 2 ? 'opacity="0"' : ''}/><rect x="58" y="${46 + i * 40}" width="${100 - i * 8}" height="8" rx="4" fill="${C.sand}"/>`).join('')}</g>
   <g transform="translate(600,90)"><rect width="150" height="70" rx="35" fill="${C.deep}"/><text x="75" y="48" text-anchor="middle" font-family="Inter" font-weight="800" font-size="34" fill="#fff">FREE</text></g>`;

S.repoint = () => bg() + brickWall(0, 0, 800, 600, { seed: 2, bh: 30, bw: 80, j: 10,
  mortar: C.mortar }) +
  `<rect x="0" y="0" width="420" height="600" fill="${C.black}" opacity=".0"/>
   <g>${brickWall(420, 0, 380, 600, { seed: 2, bh: 30, bw: 80, j: 10, mortar: '#5E544B' })}</g>
   <line x1="420" y1="0" x2="420" y2="600" stroke="${C.lime}" stroke-width="6" stroke-dasharray="14 10"/>
   <g font-family="Inter" font-weight="800" font-size="26"><rect x="150" y="430" width="140" height="44" rx="22" fill="${C.black}"/><text x="220" y="460" text-anchor="middle" fill="#fff">AFTER</text>
   <rect x="540" y="430" width="150" height="44" rx="22" fill="#fff"/><text x="615" y="460" text-anchor="middle" fill="${C.black}">BEFORE</text></g>` + trowel(330, 260, -20, 1.3);

S.stonewall = () => bg() + stoneWall(0, 0, 800, 600, 9) + trowel(500, 380, -25, 1.3);

S.brickreplace = () => bg() + brickWall(0, 0, 800, 600, { seed: 4, bw: 90, bh: 34, j: 10,
  mark: (x, y, r) => (r === 7 && x > 260 && x < 360) }) +
  `<rect x="370" y="250" width="90" height="34" fill="${C.black}" opacity=".85"/>` +
  `<g transform="translate(410,120) rotate(-12)"><rect width="90" height="34" rx="2" fill="${C.brick2}" stroke="${C.black}" stroke-width="3"/></g>
   <path d="M455 175 C 470 210, 440 220, 430 240" fill="none" stroke="${C.black}" stroke-width="4" stroke-dasharray="8 6"/>`;

S.crack = () => bg() + brickWall(0, 0, 800, 600, { seed: 6, bw: 90, bh: 34, j: 10 }) +
  `<polyline points="200,0 200,44 245,44 245,88 290,88 290,132 335,132 335,176 380,176 380,220 425,220 425,264 470,264 470,308 515,308 515,352 560,352 560,396 605,396 605,440 650,440 650,484 695,484 695,528 740,528 740,600" fill="none" stroke="${C.black}" stroke-width="7"/>
   <circle cx="470" cy="290" r="80" fill="none" stroke="${C.lime}" stroke-width="8" stroke-dasharray="18 10"/>`;

S.lintel = () => bg() + brickWall(0, 0, 800, 600, { seed: 8 }) +
  `<rect x="250" y="210" width="300" height="300" fill="${C.lime}" stroke="${C.black}" stroke-width="6"/>
   <line x1="400" y1="210" x2="400" y2="510" stroke="${C.black}" stroke-width="6"/><line x1="250" y1="360" x2="550" y2="360" stroke="${C.black}" stroke-width="6"/>
   <rect x="220" y="190" width="360" height="20" fill="${C.steel}" stroke="${C.black}" stroke-width="3"/>
   <rect x="230" y="510" width="340" height="18" fill="${C.sand}" stroke="${C.black}" stroke-width="3"/>
   <path d="M210 160 L210 120 L590 120 L590 160" fill="none" stroke="${C.terra}" stroke-width="6" stroke-dasharray="14 8"/>
   <polygon points="400,90 385,116 415,116" fill="${C.terra}"/>`;

S.parging = () => bg() + `<rect x="0" y="0" width="800" height="260" fill="#E6DCCB"/>` +
  `<rect x="0" y="230" width="800" height="22" fill="${C.black}" opacity=".7"/>` +
  `<rect x="0" y="252" width="800" height="230" fill="#BDB3A3"/>` +
  `<rect x="430" y="252" width="370" height="230" fill="#CFC6B6"/>` +
  `<path d="M60 300 q30 30 70 0 q40 -20 70 20 M100 380 q40 20 80 -10" stroke="#8E8475" stroke-width="5" fill="none"/>` +
  `<rect x="0" y="482" width="800" height="118" fill="${C.soil}"/><rect x="0" y="470" width="800" height="18" fill="${C.grass}"/>` +
  `<g transform="translate(470,300)"><rect width="200" height="70" rx="6" fill="${C.steel}" stroke="${C.black}" stroke-width="4"/><rect x="80" y="-60" width="40" height="60" rx="14" fill="${C.black}"/></g>`;

S.clean = () => bg() + brickWall(0, 0, 800, 600, { seed: 12, bw: 90, bh: 34, j: 10 }) +
  `<rect x="0" y="0" width="420" height="600" fill="#fff" opacity=".45"/>` +
  `<g transform="translate(470,260)"><rect width="230" height="60" rx="30" fill="${C.black}"/><rect x="-140" y="22" width="150" height="16" fill="${C.steel}"/></g>` +
  [0, 1, 2, 3, 4, 5, 6].map((i) => `<line x1="330" y1="290" x2="${80 + i * 18}" y2="${170 + i * 40}" stroke="#7FB2C8" stroke-width="6" stroke-linecap="round" opacity=".8"/>`).join('');

S.seal = () => bg() + brickWall(0, 0, 800, 600, { seed: 13, bw: 90, bh: 34, j: 10 }) +
  [[120, 150], [220, 260], [160, 400], [330, 330], [260, 120], [90, 520], [380, 470]].map(([x, y]) =>
    `<path d="M${x} ${y} q-22 34 0 48 q22 -14 0 -48z" fill="#9CC6D8" stroke="${C.black}" stroke-width="3"/>`).join('') +
  `<g transform="translate(500,180)"><rect width="140" height="200" rx="20" fill="${C.terra}" stroke="${C.black}" stroke-width="5"/><rect x="40" y="-40" width="60" height="40" fill="${C.black}"/><rect x="60" y="-110" width="16" height="74" fill="${C.black}"/><rect x="-60" y="-118" width="136" height="16" rx="8" fill="${C.black}"/><text x="70" y="115" text-anchor="middle" font-family="Inter" font-weight="800" font-size="30" fill="#fff">SEAL</text></g>`;

function chimneyBase(extra = '', o = {}) {
  return bg() + sun +
    brickWall(470, o.top || 120, 140, 480 - (o.top || 120), { seed: 3, bw: 40, bh: 16, j: 4 }) +
    `<polygon points="0,600 0,420 400,250 800,420 800,600" fill="${C.black}"/>` +
    `<polygon points="0,600 0,440 400,272 800,440 800,600" fill="#3A3532"/>` +
    `<polygon points="470,0 610,0 610,339 470,280" fill="none"/>` + extra;
}
S.chimney = () => chimneyBase(`<rect x="460" y="100" width="160" height="22" fill="#9E9382" stroke="${C.black}" stroke-width="3"/><rect x="500" y="70" width="80" height="32" fill="${C.sand}" stroke="${C.black}" stroke-width="3"/>`) + trowel(250, 200, -15, 1.1);
S.chimneycrown = () => chimneyBase(`<polygon points="450,122 630,122 610,96 470,96" fill="${C.lime}" stroke="${C.black}" stroke-width="4"/><rect x="505" y="56" width="70" height="42" fill="${C.sand}" stroke="${C.black}" stroke-width="3"/><circle cx="540" cy="110" r="70" fill="none" stroke="${C.terra}" stroke-width="7" stroke-dasharray="16 10"/>`);
S.chimneyrebuild = () => chimneyBase(`<rect x="460" y="40" width="160" height="80" fill="none" stroke="${C.terra}" stroke-width="5" stroke-dasharray="12 8"/><g transform="translate(200,120)"><polygon points="0,30 40,0 80,30 60,30 60,90 20,90 20,30" fill="${C.terra}"/></g>`, { top: 120 }) ;
S.chimneycap = () => chimneyBase(`<rect x="460" y="100" width="160" height="22" fill="#9E9382" stroke="${C.black}" stroke-width="3"/><g><rect x="490" y="50" width="100" height="50" fill="none" stroke="${C.black}" stroke-width="4"/>${[0, 1, 2, 3, 4, 5].map((i) => `<line x1="${500 + i * 16}" y1="50" x2="${500 + i * 16}" y2="100" stroke="${C.black}" stroke-width="2"/>`).join('')}<polygon points="470,52 610,52 580,24 500,24" fill="${C.steel}" stroke="${C.black}" stroke-width="4"/></g>`);
S.chimneyflash = () => chimneyBase(`<rect x="460" y="100" width="160" height="22" fill="#9E9382" stroke="${C.black}" stroke-width="3"/><polygon points="456,320 470,316 610,374 624,380 624,400 456,340" fill="#C9CFD3" stroke="${C.black}" stroke-width="3"/><circle cx="540" cy="350" r="70" fill="none" stroke="${C.terra}" stroke-width="7" stroke-dasharray="16 10"/>`);

S.steps = () => bg() + brickWall(0, 0, 800, 230, { seed: 15 }) +
  `<rect x="250" y="40" width="220" height="190" fill="${C.black}"/><rect x="265" y="55" width="190" height="175" fill="#4A2F22"/><circle cx="430" cy="150" r="7" fill="${C.terra}"/>` +
  [0, 1, 2, 3].map((i) => brickWall(160 - i * 40, 230 + i * 70, 400 + i * 80, 70, { seed: 20 + i, bw: 44, bh: 18, j: 4 }) +
    `<rect x="${150 - i * 40}" y="${226 + i * 70}" width="${420 + i * 80}" height="16" fill="${C.stone3}" stroke="${C.black}" stroke-width="2"/>`).join('') ;

function paverField(x, y, w, h, seed = 1) {
  let s = `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#CFC5B4"/>`;
  const r = rng(seed); const cols = ['#9E9382', '#B9AE9C', '#8C8172', '#A89D8A'];
  const pw = 70, ph = 35;
  for (let yy = y, row = 0; yy < y + h; yy += ph + 4, row++)
    for (let xx = x - (row % 2 ? pw / 2 : 0); xx < x + w; xx += pw + 4)
      s += `<rect x="${xx}" y="${yy}" width="${pw}" height="${ph}" rx="3" fill="${cols[Math.floor(r() * 4)]}"/>`;
  return s;
}
S.pavers = () => bg() + `<rect width="800" height="600" fill="${C.grass}"/>` +
  `<g transform="translate(400,330) scale(1,0.55) rotate(45) translate(-400,-330)">${paverField(80, 20, 640, 620, 4)}<rect x="80" y="20" width="640" height="620" fill="none" stroke="${C.black}" stroke-width="10"/></g>`;

S.flagstone = () => bg('#CFC5B4') + (() => {
  const r = rng(21); let s = ''; const cols = ['#B9AE9C', '#9E9382', '#C7B9A0', '#A3876B'];
  for (let y = -20; y < 620; y += 110) for (let x = -20; x < 820; x += 140) {
    const pts = []; const n = 6;
    for (let k = 0; k < n; k++) { const a = (k / n) * Math.PI * 2; const rr = 52 + r() * 18; pts.push([x + 70 + Math.cos(a) * rr * 1.2 + r() * 10, y + 55 + Math.sin(a) * rr * 0.9]); }
    s += `<polygon points="${pts.map((p) => p.join(',')).join(' ')}" fill="${cols[Math.floor(r() * 4)]}" stroke="${C.black}" stroke-opacity=".25" stroke-width="2"/>`;
  }
  return s;
})();

S.brickwall = () => bg() + sun + brickWall(80, 130, 640, 390, { seed: 31 }) +
  `<rect x="80" y="110" width="640" height="20" fill="${C.stone3}" stroke="${C.black}" stroke-width="3"/>` + ground() +
  `<line x1="760" y1="80" x2="760" y2="520" stroke="${C.black}" stroke-width="2"/><polygon points="752,520 768,520 760,540" fill="${C.black}"/><circle cx="760" cy="80" r="8" fill="${C.terra}"/>`;

S.stoneveneer = () => bg() + `<rect x="0" y="0" width="800" height="600" fill="#DCD3C4"/>` + stoneWall(0, 0, 520, 600, 17) +
  `<rect x="520" y="0" width="280" height="600" fill="#6E6862"/>` +
  [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map((i) => `<line x1="520" y1="${i * 50}" x2="800" y2="${i * 50 + 50}" stroke="#4F4A45" stroke-width="3"/>`).join('') +
  `<line x1="520" y1="0" x2="520" y2="600" stroke="${C.terra}" stroke-width="6" stroke-dasharray="14 10"/>`;

S.block = () => bg() + brickWall(60, 100, 680, 420, { seed: 41, bw: 120, bh: 56, j: 8, mortar: '#B0A796' }).replace(/fill="#(B4532F|C4633F|A44A2A)"/g, (m, c) => `fill="${c === 'B4532F' ? '#A9A196' : c === 'C4633F' ? '#B6AEA2' : '#9D958A'}"`) + ground();

S.retaining = () => bg() + sun +
  `<polygon points="0,180 800,140 800,600 0,600" fill="${C.grass}"/>` +
  [0, 1, 2, 3, 4].map((i) => brickWall(60 + i * 8, 200 + i * 62, 680, 58, { seed: 50 + i, bw: 90, bh: 52, j: 6, mortar: '#7C7468' }).replace(/fill="#(B4532F|C4633F|A44A2A)"/g, (m, c) => `fill="${c === 'B4532F' ? '#A89D8A' : c === 'C4633F' ? '#B9AE9C' : '#958A78'}"`)).join('') +
  `<rect x="52" y="186" width="696" height="18" fill="#8C8172" stroke="${C.black}" stroke-width="3"/>` +
  `<rect x="0" y="508" width="800" height="92" fill="${C.sand}"/>`;

S.seatwall = () => bg() + `<rect width="800" height="600" fill="${C.grass}"/>` + paverField(0, 380, 800, 220, 7) +
  stoneWall(100, 230, 600, 150, 25) + `<rect x="88" y="214" width="624" height="22" fill="${C.stone3}" stroke="${C.black}" stroke-width="3"/>`;

S.column = () => bg() + sun + ground(500) +
  brickWall(310, 200, 180, 300, { seed: 61, bw: 50, bh: 18, j: 5 }) +
  `<rect x="295" y="182" width="210" height="22" fill="${C.stone3}" stroke="${C.black}" stroke-width="3"/>` +
  `<g transform="translate(330,100)"><rect width="140" height="82" rx="40" fill="${C.black}"/><rect x="118" y="-40" width="8" height="50" fill="${C.deep}"/><rect x="118" y="-40" width="30" height="20" fill="${C.deep}"/></g>` +
  `<rect x="355" y="290" width="90" height="40" rx="4" fill="${C.black}"/><text x="400" y="320" text-anchor="middle" font-family="Inter" font-weight="800" font-size="26" fill="#fff">26</text>`;

S.firepit = () => bg('#2E2A27') + `<ellipse cx="400" cy="470" rx="380" ry="120" fill="#3A3532"/>` +
  `<path d="M330 330 Q360 200 400 150 Q430 230 470 330Z" fill="${C.fire}"/><path d="M360 330 Q380 260 405 220 Q420 280 440 330Z" fill="${C.terra}"/>` +
  `<ellipse cx="400" cy="340" rx="240" ry="70" fill="#1E1B19"/>` +
  `<path d="M160 340 L160 430 A240 70 0 0 0 640 430 L640 340 A240 70 0 0 1 160 340Z" fill="${C.stone2}"/>` +
  [0, 1, 2].map((r) => [...Array(10)].map((_, i) => { const x = 170 + i * 48 + (r % 2) * 24; return `<line x1="${x}" y1="${350 + r * 28}" x2="${x}" y2="${374 + r * 28}" stroke="${C.black}" stroke-opacity=".35" stroke-width="3"/>`; }).join('')).join('') +
  `<ellipse cx="400" cy="340" rx="250" ry="74" fill="none" stroke="${C.stone3}" stroke-width="18"/>`;

S.kitchen = () => bg() + sun + ground(500) +
  stoneWall(100, 260, 600, 240, 33) +
  `<rect x="86" y="236" width="628" height="28" fill="${C.black}"/>` +
  `<rect x="340" y="290" width="200" height="150" fill="#B8BDC1" stroke="${C.black}" stroke-width="5"/><rect x="360" y="310" width="160" height="12" rx="6" fill="${C.black}"/>` +
  `<rect x="350" y="190" width="180" height="46" fill="#B8BDC1" stroke="${C.black}" stroke-width="5"/>`;

S.fireplace = () => bg() + sun + ground(520) + stoneWall(250, 60, 300, 460, 41) + stoneWall(160, 260, 480, 260, 43) +
  `<rect x="150" y="244" width="500" height="22" fill="${C.stone3}" stroke="${C.black}" stroke-width="3"/>` +
  `<path d="M290 520 L290 380 Q400 300 510 380 L510 520Z" fill="#1E1B19"/>` +
  `<path d="M350 500 Q380 400 400 370 Q420 420 450 500Z" fill="${C.fire}"/><path d="M375 500 Q395 440 405 420 Q420 460 430 500Z" fill="${C.terra}"/>`;

S.demo = () => bg() + brickWall(0, 0, 800, 330, { seed: 71 }) +
  `<polygon points="300,330 330,250 380,290 420,210 470,280 520,240 560,330" fill="${C.sky}"/>` + ground(470) +
  (() => { const r = rng(5); let s = ''; for (let i = 0; i < 26; i++) { const x = 230 + r() * 360, y = 380 + r() * 110; s += `<rect x="${x}" y="${y}" width="${40 + r() * 20}" height="18" rx="2" transform="rotate(${r() * 60 - 30} ${x} ${y})" fill="${[C.brick, C.brick2, C.brick3][i % 3]}"/>`; } return s; })() +
  `<g transform="translate(600,120) rotate(25)"><rect x="-8" y="0" width="16" height="200" fill="#7A5A3A"/><rect x="-40" y="-20" width="80" height="34" rx="4" fill="${C.black}"/></g>`;

S.excavate = () => bg() + `<rect x="0" y="160" width="800" height="40" fill="${C.grass}"/>` +
  `<rect x="0" y="200" width="800" height="400" fill="${C.soil}"/>` +
  `<rect x="140" y="200" width="520" height="70" fill="${C.sky}"/>` +
  `<rect x="140" y="270" width="520" height="16" fill="#E0D7C3"/><rect x="140" y="286" width="520" height="90" fill="${C.gravel}"/>` +
  (() => { const r = rng(9); let s = ''; for (let i = 0; i < 160; i++) s += `<circle cx="${145 + r() * 510}" cy="${290 + r() * 82}" r="${3 + r() * 4}" fill="${r() > .5 ? '#8C8172' : '#C2B8A6'}"/>`; return s; })() +
  `<line x1="140" y1="376" x2="660" y2="376" stroke="${C.black}" stroke-width="4" stroke-dasharray="10 8"/>` +
  `<g font-family="Inter" font-weight="700" font-size="22" fill="${C.black}"><text x="680" y="282">sand</text><text x="680" y="336">gravel base</text><text x="680" y="384">fabric</text></g>`;

S.footing = () => bg() + `<rect x="0" y="180" width="800" height="40" fill="${C.grass}"/><rect x="0" y="220" width="800" height="380" fill="${C.soil}"/>` +
  `<rect x="180" y="220" width="440" height="280" fill="#5E4936"/>` +
  `<rect x="200" y="400" width="400" height="90" fill="#BDB6AA" stroke="${C.black}" stroke-width="4"/>` +
  [0, 1, 2].map((i) => `<line x1="210" y1="${420 + i * 25}" x2="590" y2="${420 + i * 25}" stroke="${C.steel}" stroke-width="5"/>`).join('') +
  `<line x1="100" y1="360" x2="700" y2="360" stroke="${C.terra}" stroke-width="4" stroke-dasharray="14 8"/><text x="110" y="350" font-family="Inter" font-weight="700" font-size="22" fill="${C.lime}">frost line</text>`;

S.haul = () => bg() + sun + ground(480) +
  `<g transform="translate(120,250)"><rect x="0" y="40" width="380" height="150" fill="${C.terra}" stroke="${C.black}" stroke-width="5"/>
   <rect x="380" y="70" width="170" height="120" rx="10" fill="${C.black}"/><rect x="420" y="90" width="90" height="50" fill="${C.lime}"/>
   <circle cx="90" cy="210" r="42" fill="${C.black}"/><circle cx="90" cy="210" r="16" fill="${C.sand}"/><circle cx="460" cy="210" r="42" fill="${C.black}"/><circle cx="460" cy="210" r="16" fill="${C.sand}"/>
   ${(() => { const r = rng(3); let s = ''; for (let i = 0; i < 14; i++) { const x = 20 + r() * 330, y = 10 + r() * 30; s += `<rect x="${x}" y="${y}" width="44" height="18" rx="2" transform="rotate(${r() * 40 - 20} ${x} ${y})" fill="${[C.brick, C.brick2, C.stone2][i % 3]}"/>`; } return s; })()}</g>`;

S.scaffold = () => bg() + sun + house(120, 220, 560, 300) + ground() +
  [0, 1, 2].map((i) => `<rect x="${90 + i * 220}" y="140" width="10" height="380" fill="${C.steel}"/>`).join('') +
  [220, 360].map((y) => `<rect x="80" y="${y}" width="470" height="16" fill="#C9A26B" stroke="${C.black}" stroke-width="3"/><line x1="90" y1="${y - 40}" x2="550" y2="${y - 40}" stroke="${C.steel}" stroke-width="6"/>`).join('') +
  `<line x1="95" y1="360" x2="315" y2="220" stroke="${C.steel}" stroke-width="5"/><line x1="315" y1="360" x2="535" y2="220" stroke="${C.steel}" stroke-width="5"/>`;

S.tools = () => bg() + `<rect x="0" y="420" width="800" height="180" fill="${C.sand}"/>` +
  trowel(130, 300, -20, 1.6) +
  `<g transform="translate(470,170)"><rect x="0" y="0" width="240" height="40" rx="6" fill="${C.terra}" stroke="${C.black}" stroke-width="4"/><circle cx="120" cy="20" r="10" fill="${C.lime}" stroke="${C.black}" stroke-width="3"/></g>` +
  `<g transform="translate(520,260) rotate(15)"><rect x="0" y="0" width="22" height="200" fill="#7A5A3A"/><rect x="-30" y="-40" width="82" height="50" rx="4" fill="${C.steel}"/></g>` +
  `<g transform="translate(250,430)"><rect width="300" height="110" rx="10" fill="${C.black}"/><text x="150" y="72" text-anchor="middle" font-family="Inter" font-weight="800" font-size="44" fill="#fff">LABOR</text></g>`;

S.wheelbarrow = () => bg() + sun + ground(500) +
  `<g transform="translate(160,260)"><polygon points="0,40 340,40 300,170 60,170" fill="${C.terra}" stroke="${C.black}" stroke-width="5"/>
   <ellipse cx="170" cy="40" rx="170" ry="22" fill="#9E9382"/>
   <line x1="300" y1="140" x2="470" y2="60" stroke="${C.black}" stroke-width="10"/><line x1="290" y1="170" x2="460" y2="100" stroke="${C.black}" stroke-width="10" opacity="0"/>
   <circle cx="90" cy="220" r="48" fill="${C.black}"/><circle cx="90" cy="220" r="18" fill="${C.sand}"/>
   <line x1="240" y1="170" x2="250" y2="240" stroke="${C.black}" stroke-width="10"/></g>` + trowel(520, 190, -40, 0.9);

module.exports = { scenes: S, C };
