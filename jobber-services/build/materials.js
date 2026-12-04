// Lomonaco Masonry — material price list for Jobber.
// cost = typical US contractor cost, Dec 2026, before tax and delivery.
// Prices vary by region and supplier: replace with your supplier's numbers.
// Unit Price in Jobber = cost x (1 + MARKUP), rounded.

const MARKUP = 0.30;

// [name, unit, cost, coverage / note]
const M = {
  'Mortar & Cement': [
    ['Type S Mortar Mix, 80 lb (pre-blended)', 'bag', 11.5, 'Lays ~35 modular brick or ~13 CMU block. Repoints ~35–45 sq ft at 3/4" joint depth.'],
    ['Type N Mortar Mix, 80 lb (pre-blended)', 'bag', 10.75, 'Softer mortar for above-grade veneer and older brick. Lays ~35 modular brick.'],
    ['Masonry Cement Type S, 70 lb (mix with sand)', 'bag', 17.5, '1 bag + ~2.5 cu ft sand lays ~125 modular brick (about 8 bags per 1,000 brick).'],
    ['Masonry Cement Type N, 70 lb (mix with sand)', 'bag', 16.5, '1 bag + ~2.5 cu ft sand lays ~125 modular brick.'],
    ['Portland Cement Type I/II, 94 lb', 'bag', 18.5, 'For job-mixed mortar, parging and crowns.'],
    ['Hydrated Lime Type S, 50 lb', 'bag', 17, 'For lime-rich or historic repointing mortars and parging.'],
    ['Natural Hydraulic Lime NHL 3.5, 55 lb', 'bag', 62, 'Historic and soft brick/stone repointing. Mix 1 part NHL : 2.5 parts sand.'],
    ['Mortar Color Pigment', 'bag', 22, 'One bag colors one batch (~1 bag cement). Order a sample first.'],
    ['Veneer Stone Mortar, 80 lb', 'bag', 16.5, 'Sets and grouts ~8–10 sq ft of stone veneer.'],
    ['Polymer-Modified Veneer Mortar, 80 lb', 'bag', 23, 'Required by some manufactured-stone warranties. Sets ~8–10 sq ft.'],
    ['Refractory Mortar (Heat Stop), 50 lb', 'bag', 85, 'For firebrick and flue tile. Lays ~100 firebrick.'],
    ['Fast-Setting Cement Patch, 20 lb', 'bag', 14, 'Spot repairs, setting posts and anchors.'],
    ['Tuckpointing / Grout Bag', 'each', 9, 'Consumable.'],
  ],
  'Sand & Aggregates': [
    ['Mason Sand', 'ton', 52, '~1 ton per 1,000 brick when job-mixing mortar.'],
    ['Concrete Sand (Paver Bedding)', 'ton', 46, 'Covers ~200 sq ft at 1" bedding depth.'],
    ['Crushed Stone Base 3/4" (QP / Crusher Run)', 'ton', 42, 'Covers ~55 sq ft at 4" or ~38 sq ft at 6" compacted.'],
    ['Clean Drainage Stone 3/4"', 'ton', 55, 'Retaining wall backfill: ~0.05 ton per face sq ft (12" zone behind wall).'],
    ['Polymeric Joint Sand, 50 lb', 'bag', 38, 'Covers ~40–60 sq ft of standard pavers (narrow joints). Less on wide joints.'],
    ['Bagged All-Purpose Sand, 50 lb', 'bag', 6.5, 'Small jobs and touch-ups.'],
  ],
  'Concrete & Reinforcement': [
    ['Concrete Mix 4000 psi, 80 lb', 'bag', 7.25, '0.6 cu ft per bag. 45 bags = 1 cu yd.'],
    ['Crack-Resistant / High-Strength Concrete, 80 lb', 'bag', 9.5, 'For chimney crowns and caps.'],
    ['Ready-Mix Concrete', 'cu yd', 185, 'Add short-load fee for small orders.'],
    ['Short-Load Fee (Ready-Mix)', 'each', 125, 'Typical charge for orders under 5 yd.'],
    ['Core Fill Grout, 80 lb', 'bag', 13.5, 'Fills ~4 cores of 8" CMU, full height 8".'],
    ['Rebar #4 (1/2") x 20 ft', 'each', 14, ''],
    ['Rebar #3 (3/8") x 20 ft', 'each', 9, ''],
    ['Ladder Joint Reinforcement, 10 ft', 'each', 6.5, 'Every other course (16" o.c.) on CMU.'],
    ['Concrete Form Board 2x10 x 12 ft', 'each', 18, 'Footing and step forms.'],
    ['Bonding Agent / Acrylic Fortifier, 1 gal', 'each', 28, 'For parging and patching over old concrete.'],
  ],
  'Brick & Block': [
    ['Face Brick, Modular (standard)', 'brick', 0.85, '6.75 brick per sq ft of wall. Add 5% waste.'],
    ['Face Brick, Premium / Tumbled', 'brick', 1.4, '6.75 brick per sq ft. Add 5% waste.'],
    ['Common / Salvage Brick (repair match)', 'brick', 1.25, 'Price varies widely for antique matches.'],
    ['Thin Brick Veneer, Flats', 'sq ft', 10, 'Add 10% waste.'],
    ['Thin Brick Veneer, Corners', 'linear ft', 16, '1 lin ft of corner ≈ 0.5 sq ft of flats.'],
    ['Firebrick, 9 x 4.5 x 2.5', 'brick', 3.75, 'Fireboxes and fire pits.'],
    ['Concrete Block (CMU) 8x8x16', 'block', 2.6, '1.125 block per sq ft of wall.'],
    ['Concrete Block (CMU) 8x8x16 Half', 'block', 2.4, 'Wall ends and openings.'],
    ['Concrete Block (CMU) 12x8x16', 'block', 3.9, '1.125 block per sq ft.'],
    ['Concrete Block (CMU) 6x8x16', 'block', 2.3, '1.125 block per sq ft.'],
    ['Concrete Block (CMU) 4x8x16 Solid', 'block', 2.1, 'Step cores, veneer backing.'],
    ['Concrete Cap Block 2x8x16', 'block', 2.25, ''],
  ],
  'Natural Stone': [
    ['Natural Thin Stone Veneer, Flats', 'sq ft', 18, 'Add 10–15% waste. Full crate ≈ 150–170 sq ft.'],
    ['Natural Thin Stone Veneer, Corners', 'linear ft', 30, '1 lin ft of corner ≈ 0.5 sq ft of flats (subtract from flats).'],
    ['Full-Bed Building / Wall Stone', 'ton', 380, '1 ton covers ~35–45 sq ft of wall face.'],
    ['Fieldstone (Dry-Stack / Garden Wall)', 'ton', 300, '1 ton covers ~25–35 sq ft of wall face.'],
    ['Irregular Flagstone, 1.5"–2"', 'ton', 425, '1 ton covers ~90–120 sq ft.'],
    ['Bluestone Pattern (Dimensional) 1.5"', 'sq ft', 9.5, 'Add 5% waste.'],
    ['Bluestone Step Tread 2" x 14" x 5 ft', 'each', 135, 'Thermal finish, bullnose extra.'],
    ['Bluestone / Limestone Wall Cap 2" x 12"', 'linear ft', 26, ''],
    ['Stone Sill / Lintel (custom cut)', 'linear ft', 45, 'Get supplier quote for length.'],
    ['Natural Stone Mailbox / Column Cap 24" x 24"', 'each', 95, ''],
  ],
  'Manufactured Stone': [
    ['Manufactured Stone Veneer, Flats (standard)', 'sq ft', 9.5, 'Add 10–15% waste. Typical box ≈ 10 sq ft.'],
    ['Manufactured Stone Veneer, Flats (premium)', 'sq ft', 14, 'Add 10–15% waste.'],
    ['Manufactured Stone Veneer, Corners', 'linear ft', 17, '1 lin ft of corner ≈ 0.5 sq ft of flats (subtract from flats).'],
    ['Manufactured Stone Sill / Watertable', 'linear ft', 15, ''],
    ['Galvanized Metal Lath 2.5 lb, 27" x 97"', 'sheet', 13.5, 'Covers ~16 sq ft with laps.'],
    ['Water-Resistive Barrier (2 layers Grade D paper)', 'roll', 32, 'One roll ≈ 160 sq ft per layer.'],
    ['Weep Screed, 10 ft', 'each', 9, 'Base of every veneer wall.'],
    ['Galvanized Lath Fasteners (staples/screws)', 'box', 28, '~1 box per 300 sq ft.'],
  ],
  'Pavers & Hardscape': [
    ['Concrete Pavers, Standard', 'sq ft', 4.75, 'Add 5% waste (10% for herringbone or curves).'],
    ['Concrete Pavers, Premium / Textured', 'sq ft', 8.5, 'Add 5–10% waste.'],
    ['Permeable Pavers', 'sq ft', 9, 'Requires open-graded base (no sand bedding).'],
    ['Clay Brick Pavers', 'sq ft', 6.5, '4.5 pavers per sq ft. Add 5% waste.'],
    ['Paver Edge Restraint, 8 ft', 'each', 14, 'Plus spikes every 12".'],
    ['Edge Restraint Spikes 10"', 'each', 0.95, ''],
    ['Geotextile Fabric', 'sq ft', 0.3, 'Under base on clay or wet soil.'],
    ['Paver / Wall Block Adhesive, 28 oz', 'tube', 10, 'One tube per ~12 lin ft of cap.'],
    ['Paver Sealer, 5 gal', 'pail', 175, 'Covers ~500–750 sq ft (2 coats).'],
  ],
  'Retaining & Garden Walls': [
    ['Segmental Retaining Wall Block (pro, ~1 face sq ft)', 'block', 11.5, '1 block per face sq ft. Add 3% waste.'],
    ['Small Retaining Wall Block 4" x 12"', 'block', 3.25, '~3 blocks per face sq ft. Garden walls under 2 ft.'],
    ['Retaining Wall Cap', 'linear ft', 13, ''],
    ['Geogrid', 'sq ft', 1.1, 'Walls over 3 ft or per manufacturer chart.'],
    ['Perforated Drain Pipe 4" with Sock, 100 ft', 'roll', 85, 'Behind every retaining wall.'],
    ['Fire Pit Steel Ring Insert', 'each', 165, ''],
    ['Fire Pit Wall Block', 'block', 6.5, '~36–48 block for a 3-course round pit.'],
  ],
  'Chimney': [
    ['Clay Flue Tile 8" x 13" x 24"', 'each', 32, ''],
    ['Clay Flue Tile 13" x 13" x 24"', 'each', 48, ''],
    ['Chimney Cap, Single Flue (stainless)', 'each', 115, ''],
    ['Chimney Cap, Multi-Flue (stainless, custom)', 'each', 425, 'Get supplier quote with measurements.'],
    ['Chimney Crown Sealant / Coating, 1 gal', 'each', 95, 'Covers 1–2 average crowns.'],
    ['Bond Break / Flue Expansion Foam', 'each', 15, ''],
    ['Chimney Counter-Flashing Kit (aluminum/steel)', 'each', 95, ''],
    ['Masonry Flashing Sealant, 10 oz', 'tube', 12, 'NP1 or equal.'],
  ],
  'Steel, Ties & Flashing': [
    ['Steel Angle Lintel 3.5" x 3.5" x 1/4" (primed)', 'linear ft', 11, 'Min. 8" bearing each side of opening.'],
    ['Steel Angle Lintel 4" x 3.5" x 5/16" (primed)', 'linear ft', 15, 'Openings over 6 ft or heavier loads.'],
    ['Corrugated Brick Ties, box of 250', 'box', 42, '1 tie per ~2.67 sq ft (16" x 24").'],
    ['Through-Wall Flashing (copper fabric/rubberized)', 'linear ft', 4.5, 'At base, lintels and sills.'],
    ['Stainless Drip Edge for Flashing, 10 ft', 'each', 28, ''],
    ['Weep Vents', 'each', 0.75, 'Every 24"–33" along flashing.'],
    ['Mortar Drop Mesh, 10 ft', 'each', 48, 'Keeps cavity weeps open.'],
    ['Stainless Helical Tie Bar 6 mm', 'linear ft', 5.5, 'Crack stitching.'],
    ['Helical Grout Cartridge', 'tube', 24, '~8–10 lin ft of bar per tube.'],
    ['Masonry Anchors / Tapcons, box of 100', 'box', 38, ''],
  ],
  'Cleaning & Sealing': [
    ['Masonry Cleaner (new brick, Sure Klean 600 or equal), 1 gal', 'each', 42, 'Diluted, cleans ~300–500 sq ft.'],
    ['Efflorescence & Restoration Cleaner, 1 gal', 'each', 48, 'Diluted, cleans ~200–400 sq ft.'],
    ['Muriatic Acid, 1 gal', 'each', 13, 'Use diluted. Not for colored mortar.'],
    ['Silane/Siloxane Water Repellent, 5 gal', 'pail', 225, 'Covers ~500–1,000 sq ft depending on porosity.'],
    ['Plastic Sheeting / Drop Cloth 10 x 100 ft', 'roll', 48, 'Protection.'],
    ['Painter\'s & Masking Tape', 'roll', 8, ''],
  ],
  'Rentals & Disposal': [
    ['Dumpster Rental, 10 yd', 'each', 525, 'Masonry debris is heavy: watch weight limits.'],
    ['Dump / Disposal Fee', 'ton', 85, ''],
    ['Scaffold Frame Set Rental (5 ft section)', 'week', 45, 'Per section per week, plus planks.'],
    ['Scaffold Plank Rental', 'week', 12, ''],
    ['Plate Compactor Rental', 'day', 115, ''],
    ['Mortar Mixer Rental', 'day', 95, ''],
    ['Masonry / Cut-Off Saw Rental', 'day', 105, ''],
    ['Mini Excavator / Skid Steer Rental', 'day', 425, 'Plus delivery.'],
    ['Diamond Blade / Grinder Wear (repointing)', 'each', 65, 'Per ~300 sq ft repointed.'],
    ['Material Delivery Fee', 'each', 95, 'Supplier boom/flatbed delivery.'],
  ],
};

const list = [];
for (const [group, rows] of Object.entries(M)) for (const [name, unit, cost, note] of rows) list.push({ group, name, unit, cost, note });

// Round sell price: under $5 → cents; under $100 → nearest $0.25; else nearest $1
function sell(cost) {
  const p = cost * (1 + MARKUP);
  if (p < 5) return Math.round(p * 100) / 100;
  if (p < 100) return Math.round(p * 4) / 4;
  return Math.round(p);
}
list.forEach((m) => (m.price = sell(m.cost)));

module.exports = { list, MARKUP };
