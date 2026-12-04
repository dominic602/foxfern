#!/usr/bin/env python3
"""Builds the Lomonaco Masonry static site into this folder.

Run:  python3 build.py
Edit CONFIG below before launch; the build warns about every placeholder still in use.
All copy lives in this file so header, footer, schema and SEO stay consistent across pages.
"""
import html, json, os, datetime

HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ CONFIG
CONFIG = {
    "brand": "Lomonaco Masonry",
    "site_url": "https://www.lomonacomasonry.com",   # TODO: final domain
    "phone": "(267) 555-0142",                         # TODO: real business number
    "email": "hello@lomonacomasonry.com",              # TODO: real inbox
    "hicpa": "PA000000",                               # TODO: PA HICPA registration number (required on ads)
    "base_region": "Montgomery County, PA",
    "hours": "Mon–Fri 7am–6pm · Sat by appointment",   # TODO: confirm
    "booking_url": "",   # TODO: Housecall Pro online-booking link; blank = use the site's inspection form
    "form_endpoint": "", # TODO: form backend (Formspree, Housecall Pro webhook, etc.); blank = form asks people to call
    "google_profile": "", # TODO: Google Business Profile URL (adds sameAs + review link)
}
PLACEHOLDERS = {"site_url": "lomonacomasonry.com", "phone": "555-", "email": "lomonacomasonry.com", "hicpa": "000000"}

C = CONFIG
TEL = "+1" + "".join(ch for ch in C["phone"] if ch.isdigit())
BOOK = C["booking_url"] or "free-masonry-inspection.html"
YEAR = datetime.date.today().year
esc = html.escape

# ------------------------------------------------------------------ BRAND MARKS
def mark(size=44, light=False, key=None):
    fg = "#2A2522" if light else "#F2EBDF"
    k = key or ("#B4532F" if light else "#D9785A")
    gap = "#F2EBDF" if light else "#1A1817"
    vous = [
        "M32 92L10 92A50 50 0 0 1 13.6 73.3L34 81.5A28 28 0 0 0 32 92Z",
        "M34.9 79.6L15.2 69.8A50 50 0 0 1 26.7 54.7L41.4 71.1A28 28 0 0 0 34.9 79.6Z",
        "M43 69.7L29.7 52.2A50 50 0 0 1 46.7 43.8L52.6 65A28 28 0 0 0 43 69.7Z",
        "M67.4 65L73.3 43.8A50 50 0 0 1 90.3 52.2L77 69.7A28 28 0 0 0 67.4 65Z",
        "M78.6 71.1L93.3 54.7A50 50 0 0 1 104.8 69.8L85.1 79.6A28 28 0 0 0 78.6 71.1Z",
        "M86 81.5L106.4 73.3A50 50 0 0 1 110 92L88 92A28 28 0 0 0 86 81.5Z",
    ]
    paths = "".join(f'<path d="{d}" fill="{fg}"/>' for d in vous)
    h = round(size * 102 / 108, 1)
    return (f'<svg class="mark" width="{size}" height="{h}" viewBox="6 6 108 102" aria-hidden="true">{paths}'
            f'<rect x="8" y="96" width="50" height="10" rx="1.5" fill="{fg}"/><rect x="62" y="96" width="50" height="10" rx="1.5" fill="{fg}"/>'
            f'<path d="M49 38L71 38L65.3 64.5L60 73L54.7 64.5Z" fill="{k}" stroke="{gap}" stroke-width="3" stroke-linejoin="round" paint-order="stroke"/>'
            f'<rect x="57" y="30" width="6" height="7" rx="1" fill="{fg}"/><rect x="55" y="8" width="10" height="21" rx="5" fill="{fg}"/></svg>')

def wordmark(light=False):
    fg = "#2A2522" if light else "#F2EBDF"
    k = "#B4532F" if light else "#D9785A"
    return (f'<svg class="word" viewBox="0 0 300 70" aria-hidden="true">'
            f'<text x="0" y="31" font-family="Cinzel, serif" font-weight="700" font-size="44" textLength="300" lengthAdjust="spacing" fill="{fg}">LOMONACO</text>'
            f'<rect x="0" y="56.8" width="33" height="2.2" fill="{k}"/><rect x="267" y="56.8" width="33" height="2.2" fill="{k}"/>'
            f'<text x="150" y="69.8" text-anchor="middle" font-family="Cinzel, serif" font-weight="600" font-size="34" textLength="210" lengthAdjust="spacing" fill="{k}">MASONRY</text></svg>')

ICON = {
    "report": '<svg viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><rect x="5" y="4" width="18" height="21" rx="2"/><path d="M10 4v3h8V4M9 13h10M9 17h10M9 21h6"/></svg>',
    "three": '<svg viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 22h20"/><rect x="5" y="15" width="5" height="7"/><rect x="11.5" y="10" width="5" height="12"/><rect x="18" y="5" width="5" height="17"/></svg>',
    "trowel": '<svg viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M8 11h12l-3 10-3 4-3-4z"/><path d="M14 11V7"/><rect x="12" y="2" width="4" height="5" rx="2"/></svg>',
}

# ------------------------------------------------------------------ IMAGES (renderings until project photos arrive)
IMG = {
    "chimney": "assets/img/brick-close.jpg",
    "repoint": "assets/img/brick-wide.jpg",
    "lime": "assets/img/relay.jpg",
    "veneer": "assets/img/stone-wide.jpg",
    "veneer-repair": "assets/img/stone-close.jpg",
    "steps": "assets/img/brick-raking.jpg",
}

# ------------------------------------------------------------------ SERVICES
SERVICES = [
  {
    "slug": "chimney-restoration", "img": IMG["chimney"], "name": "Chimney Restoration & Rebuilds",
    "nav": "Chimney restoration", "navsub": "Crowns, repointing, rebuilds above the roofline",
    "title": "Chimney Repair & Rebuilds in Montgomery & Bucks County, PA | Lomonaco Masonry",
    "desc": "Chimney crown replacement, chimney repointing and full rebuilds above the roofline in Lansdale, Doylestown and across Montgomery and Bucks County. Free photo inspection.",
    "h1": "Chimney restoration, from the crown down",
    "lede": "New crowns with real drip edges, repointed stacks and full rebuilds above the roofline. We work alongside your sweep: they handle the flue, we handle the masonry.",
    "card": "Crowns cast with drip edges, stacks repointed, and rebuilds done brick by brick above the roofline.",
    "from": ("Crown replacement", "$1,800–$3,500"),
    "prices": [("Chimney crown replacement", "Cast-in-place with drip edge and bond break", "$1,800–$3,500"),
               ("Chimney repointing", "Per sq ft; $1,200 minimum when staging is needed", "$15–$30 / sq ft"),
               ("Rebuild above the roofline", "Per linear ft of stack, $2,500 minimum", "$175–$275 / lin ft")],
    "body": """
<h2>Signs your chimney needs a mason</h2>
<p>Most chimney damage starts at the top, where the masonry takes the most weather. Look for:</p>
<ul>
<li>A cracked or crumbling crown, or a crown with no overhang, so water runs straight down the brick face.</li>
<li>Mortar joints you can scrape out with a key, or open joints you can see from the ground.</li>
<li>Spalled brick, where the face has popped off after freeze-thaw cycles.</li>
<li>White staining (efflorescence) on the stack or in the attic, or a leak around the flashing.</li>
<li>A stack that leans, or loose brick near the top.</li>
</ul>
<h2>Repair, restore or rebuild</h2>
<p>Every estimate gives you three written options with photos, so you can see exactly what you are paying for.</p>
<h3>Repair</h3>
<p>For sound stacks with localized damage: crown patching or sealing, replacing a few spalled brick, and repointing the worst joints.</p>
<h3>Restore</h3>
<p>For stacks that are structurally sound but tired: a new cast crown with a drip edge and a bond break around the flue, a full repoint of the stack, and new counter-flashing let into the joints.</p>
<h3>Rebuild</h3>
<p>When brick is loose, the stack leans, or the mortar has failed through the wall, we take it down to sound masonry and rebuild above the roofline with matched brick, new flue tile coordination and a proper crown.</p>
<h2>How we build a crown that lasts</h2>
<p>A crown is a roof for your chimney. Ours are cast in place, not troweled-on mortar caps. They slope away from the flue, overhang the brick by about two inches with a drip groove underneath, and sit on a bond break so the crown and flue can move without cracking each other.</p>
<h2>We work with your chimney sweep</h2>
<p>We do not sweep or reline. That keeps us on the masonry and makes us a safe referral for sweeps who do not rebuild. If your sweep found the problem, we can work from their report and hand flue and liner work back to them.</p>
""",
    "faqs": [
      ("How much does it cost to rebuild a chimney in Montgomery County?", "Rebuilds above the roofline usually run $175–$275 per linear foot of stack, with a $2,500 minimum. A typical two-flue chimney rebuilt from the roofline up lands between $4,000 and $15,000 depending on height, access and brick matching. Your written estimate is the price."),
      ("Can you repair my chimney crown instead of replacing it?", "Sometimes. Hairline cracks in a sound crown can be sealed. If the crown has no overhang, is breaking up, or was a thin mortar wash to begin with, replacement is the only fix that stops water getting into the stack."),
      ("Do you sweep chimneys or install liners?", "No. We are masons. We work alongside local sweeps, who handle cleaning, inspections and liners, while we handle crowns, repointing and rebuilds."),
      ("When is the best time to fix a chimney?", "Late summer and early fall are busiest. If you can, book chimney work in spring or early summer, when we have more open days and mortar cures in ideal conditions."),
    ],
  },
  {
    "slug": "brick-repointing", "img": IMG["repoint"], "name": "Brick & Stone Repointing",
    "nav": "Brick & stone repointing", "navsub": "Tuckpointing walls, foundations and stacks",
    "title": "Brick Repointing & Tuckpointing in Montgomery County, PA | Lomonaco Masonry",
    "desc": "Brick and stone repointing (tuckpointing) for homes in Montgomery, Bucks, Berks and Lehigh counties. Mortar matched for color, strength and texture. Free inspection.",
    "h1": "Brick and stone repointing, joint by joint",
    "lede": "We cut out failing mortar to a sound depth and pack new joints in layers, matched to your wall in color, strength and texture, so the repair disappears and the wall lasts.",
    "card": "Failing joints cut out by hand and repacked in layers, matched to your wall in color, strength and finish.",
    "from": ("Brick walls", "$10–$18 / sq ft"),
    "prices": [("Brick wall repointing", "Portland-lime mortar, per sq ft", "$10–$18 / sq ft"),
               ("Historic lime repointing", "Lime mortar with color matching, per sq ft", "$18–$30 / sq ft"),
               ("Stone foundation repointing", "Typical whole foundation", "$5,000–$12,000")],
    "body": """
<h2>What repointing is, and why it matters</h2>
<p>Mortar is meant to be the sacrificial part of a wall. Over decades it erodes so the brick does not. Repointing (often called tuckpointing) removes the worn mortar from the joints and replaces it, before water gets behind the face and starts damaging the brick itself.</p>
<p>Repoint too late and you are replacing brick. Repoint with the wrong mortar and you can damage a sound wall. That is why we treat the mortar as the most important material on the job.</p>
<h2>How we repoint</h2>
<ul>
<li><b>Assess.</b> We check the brick's hardness, the existing mortar and the joint profile, and photograph the wall before we start.</li>
<li><b>Cut out.</b> Joints are raked out to about two and a half times their width, or until we reach sound mortar, without widening the joint or chipping brick edges.</li>
<li><b>Match.</b> We mix mortar to match the original in color, sand and strength. On older, softer brick that means lime mortar (see <a href="historic-lime-repointing.html">historic lime repointing</a>).</li>
<li><b>Pack in lifts.</b> Deep joints are filled in layers, each one firmed up before the next, so the joint cures solid with no voids.</li>
<li><b>Tool and cure.</b> Joints are struck to match the original profile, then kept damp and protected from sun, wind and frost while they cure.</li>
</ul>
<h2>Walls, foundations and fieldstone</h2>
<p>We repoint brick facades, garden and retaining walls, stone foundations and fieldstone farmhouse walls. On rubble stone, the joints carry more of the wall, so we work them deep and dense and match the original texture rather than drawing neat lines the wall never had.</p>
""",
    "faqs": [
      ("How much does brick repointing cost in Montgomery County, PA?", "Most brick walls run $10–$18 per square foot with a Portland-lime mortar. Historic lime work with color matching runs $18–$30 per square foot. A whole-house repoint can range from $6,000 to $30,000 depending on height, access and how deep the joints have failed."),
      ("What is the difference between repointing and tuckpointing?", "People use the words interchangeably. Strictly, repointing means replacing the mortar in the joints. Tuckpointing is a decorative technique that adds a thin contrasting line of putty to make joints look finer. Most homeowners asking for tuckpointing need repointing."),
      ("How long does repointing last?", "A well-matched, properly cured repoint should last decades. Lime mortar on old brick typically goes 30 years or more before it needs attention, and it protects the brick while it wears."),
      ("Can you color-match my existing mortar?", "Yes. We match with sand selection and lime or pigment, then test small batches on the wall and let them dry before committing, because wet mortar always looks darker."),
    ],
  },
  {
    "slug": "historic-lime-repointing", "img": IMG["lime"], "name": "Historic Lime Mortar Repointing",
    "nav": "Historic lime repointing", "navsub": "For pre-1940 brick and fieldstone",
    "title": "Lime Mortar Repointing for Historic & Pre-1940 Homes, SE PA | Lomonaco Masonry",
    "desc": "Lime mortar repointing and mortar matching for pre-1940 brick and fieldstone homes in Bucks, Montgomery, Berks and Lehigh counties. The right mortar protects old brick.",
    "h1": "Lime mortar for the homes built before cement",
    "lede": "Roughly 142,000 homes in Montgomery, Berks and Lehigh counties were built in 1939 or earlier. Most were laid in lime. Repointing them with hard cement mortar can crack and spall the brick it is meant to protect.",
    "card": "Breathable lime mortar matched to pre-1940 brick and fieldstone, the way these walls were built to be cared for.",
    "from": ("Historic lime", "$18–$30 / sq ft"),
    "prices": [("Historic lime repointing", "Brick, with mortar and color matching", "$18–$30 / sq ft"),
               ("Fieldstone wall repointing", "Deep rubble joints, texture matched", "Priced after inspection"),
               ("Stone foundation repointing", "Typical whole foundation", "$5,000–$12,000")],
    "body": """
<h2>Why old brick needs soft mortar</h2>
<p>Before about 1930, most brick in this region was softer and more porous than modern brick, and it was laid in lime mortar. Lime stays slightly flexible and lets moisture move out through the joints. When an old wall is repointed with modern, cement-rich mortar, the joints become harder and less permeable than the brick. Water and stress then leave through the brick instead, and the faces start to crack and spall.</p>
<p>The U.S. National Park Service's guidance on repointing historic masonry (Preservation Brief 2) puts it simply: new mortar should match the old in appearance, and be softer and more permeable than the brick around it. That is the standard we work to.</p>
<h2>Our lime work</h2>
<ul>
<li><b>Mortar matching.</b> We look at the original binder, sand color and grain size and joint finish, and build test panels before the real work begins.</li>
<li><b>Natural hydraulic lime or lime putty</b>, chosen to suit the hardness of your brick or stone and how exposed the wall is.</li>
<li><b>Hand raking only</b> on soft historic brick, so the arrises (the brick edges) stay crisp.</li>
<li><b>Slow, protected curing.</b> Lime cures by taking carbon dioxide from the air. We mist and shade the work and do not lay lime when frost is forecast.</li>
</ul>
<h2>Fieldstone farmhouses and walls</h2>
<p>Bucks and Berks counties are full of fieldstone farmhouses, bank barns and walls. On these, joints are wide and irregular, and the mortar is a big part of the look. We match texture and recess, not just color, so the repair reads as part of the original wall.</p>
""",
    "faqs": [
      ("How do I know if my house needs lime mortar?", "If your home was built before about 1930, has soft, slightly irregular brick, or is fieldstone, it was very likely laid in lime. We test the existing mortar and brick during the free inspection and tell you what the wall needs."),
      ("Is lime mortar weaker than cement mortar?", "It is softer on purpose. Mortar should be the sacrificial part of the wall. Lime wears slowly and can be repointed again; damaged historic brick cannot be replaced with a perfect match."),
      ("Can you fix a previous repair done with the wrong mortar?", "Often, yes. Hard cement repointing can be carefully cut out and replaced with lime. It is slower work, and we assess the brick condition first so you know what to expect."),
      ("Does lime mortar cost more?", "Usually, yes: $18–$30 per square foot versus $10–$18 for standard repointing. The difference is slower hand raking, mortar matching and careful curing."),
    ],
  },
  {
    "slug": "stone-veneer", "img": IMG["veneer"], "name": "Stone Veneer Installation",
    "nav": "Stone veneer installation", "navsub": "Natural and manufactured, with a real drainage plane",
    "title": "Stone Veneer Installation in Bucks & Montgomery County, PA | Lomonaco Masonry",
    "desc": "Natural and manufactured stone veneer installed over a proper drainage plane with correct flashing and weep screed. Serving Doylestown, Collegeville and SE PA.",
    "h1": "Stone veneer, built over a wall that can drain",
    "lede": "Stone veneer looks permanent, but behind it is a wall that has to stay dry. We install natural and manufactured veneer over a real drainage plane, with the flashing and weep details most crews skip.",
    "card": "Natural and manufactured stone over a real drainage plane, flashed and weeped so the wall behind it stays dry.",
    "from": ("Installed", "$22–$40 / sq ft"),
    "prices": [("Manufactured stone veneer", "Installed with drainage plane and flashing", "$22–$32 / sq ft"),
               ("Natural thin stone veneer", "Installed with drainage plane and flashing", "$28–$40 / sq ft"),
               ("Accent walls and foundations", "Small areas, minimum job applies", "From $750")],
    "body": """
<h2>The part of a veneer job you never see</h2>
<p>Eastern Pennsylvania has a long history of stucco and adhered stone failing from trapped moisture. The stone is rarely the problem. The problem is what is behind it: missing water-resistive barriers, no drainage gap, no weep screed at the base, and no kick-out flashing where a roof meets the wall.</p>
<p>Home inspectors judge adhered veneer against the installation guidance from the National Concrete Masonry Association and the stone manufacturer. We build to that standard on every wall.</p>
<h2>How we install veneer</h2>
<ul>
<li><b>Water-resistive barrier.</b> Two layers over the sheathing, lapped shingle-style so water always runs out and down.</li>
<li><b>Drainage.</b> A drainage mat or gap so water that gets behind the stone has a path out.</li>
<li><b>Lath and scratch coat.</b> Corrosion-resistant metal lath fastened into framing, with a scratch coat that bonds the system.</li>
<li><b>Weep screed and clearances.</b> A weep screed at the base, held above grade and above hard surfaces such as patios, so the wall can drain and wick nothing up.</li>
<li><b>Flashing.</b> Kick-out flashing at roof-wall intersections and flashing over windows and doors, tied into the barrier.</li>
<li><b>Setting the stone.</b> Every stone back-buttered and pressed in for full contact, with joints sized and struck to suit the stone style.</li>
</ul>
<p>We photograph the barrier, lath and flashing before they are covered, so you have a record of what is inside your wall.</p>
<h2>Natural or manufactured?</h2>
<p>Natural thin stone is cut from real quarried stone and weathers like it. Manufactured stone is lighter and more uniform, and costs less. Both perform well when the wall behind them is built correctly. We will show you samples of each against your house.</p>
""",
    "faqs": [
      ("How much does stone veneer cost per square foot installed?", "With a proper drainage plane and flashing, expect $22–$32 per square foot for manufactured stone and $28–$40 for natural thin stone in southeastern Pennsylvania. Small accent areas carry a $750 minimum."),
      ("Is manufactured stone veneer a moisture risk?", "It can be when it is installed without a drainage plane, weep screed and flashing. Installed to the manufacturer's guide and NCMA practice, with clearance above grade and kick-out flashing, it performs well."),
      ("Can stone veneer go over my existing siding?", "No. Siding has to come off so we can inspect the sheathing and install the barrier, drainage and lath correctly. We never set veneer over wet or rotted sheathing."),
      ("Do you install stone on fireplaces and interior walls?", "Yes. Interior veneer is simpler because it does not face weather, and it makes good winter work, so it is often easier to schedule."),
    ],
  },
  {
    "slug": "stone-veneer-repair", "img": IMG["veneer-repair"], "name": "Failed Stone Veneer Repair",
    "nav": "Stone veneer repair", "navsub": "Tear-off and rebuild after failed moisture tests",
    "title": "Failed Stone Veneer Repair & Remediation in SE PA | Lomonaco Masonry",
    "desc": "Stone veneer tear-off and rebuild after failed moisture testing. Sheathing repair, new drainage plane and flashing, stone re-set. Bucks, Montgomery, Berks and Lehigh counties.",
    "h1": "When stone veneer fails a moisture test",
    "lede": "A failed moisture reading usually means water is trapped behind the stone. We open the wall, repair what is wet, rebuild the drainage plane properly and set the stone back, so the wall passes next time.",
    "card": "Tear-off after a failed moisture test, sheathing repaired, drainage rebuilt and the stone set back for good.",
    "from": ("Remediation", "$35–$60 / sq ft"),
    "prices": [("Veneer tear-off and rebuild", "Includes typical sheathing repair; priced after testing", "$35–$60 / sq ft"),
               ("Targeted repair", "Single elevation, window or roof-wall area", "Priced after inspection"),
               ("Kick-out flashing retrofit", "At roof-wall intersections", "Priced after inspection")],
    "body": """
<h2>Why veneer fails</h2>
<p>Most failures we see trace back to a handful of details: no weep screed, stone run tight to the ground or a patio, missing kick-out flashing where a roof meets the wall, and a single layer of barrier or none at all. Water gets in, has nowhere to go, and the sheathing behind the stone slowly rots.</p>
<p>Because the damage is hidden, it often surfaces during a pre-sale home inspection or a moisture test, when time is short.</p>
<h2>How remediation works</h2>
<ul>
<li><b>Read the test.</b> We start from your moisture-test report or our own probe readings, and map where the wet areas are.</li>
<li><b>Open the wall.</b> We remove stone from the affected areas, or the whole elevation if needed, and expose the sheathing.</li>
<li><b>Repair.</b> Wet or rotted sheathing is cut out and replaced. If framing damage is found, we stop and show you before going further.</li>
<li><b>Rebuild the system.</b> New two-layer barrier, drainage, lath, weep screed and flashing, built to the same standard as our new installs.</li>
<li><b>Re-set the stone.</b> We reuse sound natural stone where we can, or match new stone, and photograph every layer before it is covered.</li>
</ul>
<h2>Working with inspectors and realtors</h2>
<p>If you are selling or buying, we can turn around a written estimate within 48 hours of the inspection so it can go into negotiations. See our <a href="trade-partners.html">trade partner program</a>.</p>
""",
    "faqs": [
      ("How much does stone veneer remediation cost?", "Most tear-off and rebuild work runs $35–$60 per square foot including typical sheathing repair. The real number depends on how much of the wall is wet, which is why we price after moisture testing."),
      ("Can failed veneer be repaired without removing all of it?", "Sometimes. If moisture is limited to one area, such as below a roof-wall intersection or around a window, a targeted repair with new flashing can fix the cause. Widespread high readings usually mean the whole elevation needs to come off."),
      ("Can you reuse my existing stone?", "Natural stone can often be cleaned and re-set. Manufactured stone usually breaks on removal, so we match new stone as closely as possible."),
      ("How fast can you price a repair before a home sale?", "We aim to provide a written estimate within 48 hours of seeing the inspection report or the house."),
    ],
  },
  {
    "slug": "steps-stoops-walls", "img": IMG["steps"], "name": "Steps, Stoops & Garden Walls",
    "nav": "Steps, stoops & walls", "navsub": "Brick and stone steps, small retaining walls",
    "title": "Brick & Stone Steps, Stoops and Walls in Montgomery County, PA | Lomonaco Masonry",
    "desc": "Brick and stone step repair and rebuilds, stoops, garden and small retaining walls and parging in Montgomery and Bucks County, PA. Built to shed water and last.",
    "h1": "Steps, stoops and walls that stay put",
    "lede": "The masonry you walk on every day takes the hardest beating. We rebuild brick and stone steps, stoops and garden walls on sound footings, pitched to shed water so they do not heave and crack again.",
    "card": "Brick and stone steps, stoops and garden walls rebuilt on sound footings and pitched to shed water.",
    "from": ("Per step", "$500–$1,000"),
    "prices": [("Brick or stone step rebuild", "Per step, typical entry stair", "$500–$1,000 / step"),
               ("Garden and small retaining walls", "Priced by length and height", "Priced after inspection"),
               ("Minimum job", "Small repairs and parging", "$750")],
    "body": """
<h2>Why steps fail</h2>
<p>Most step failures come from water. Treads with no pitch hold water, which freezes, opens the joints and lifts the brick. Steps poured or laid without a proper base settle away from the house. Fixing the surface without fixing the cause just buys a winter or two.</p>
<h2>What we build</h2>
<ul>
<li>Brick and stone entry steps and stoops, rebuilt to match the house.</li>
<li>Bluestone and flagstone treads set on mortar beds with a slight forward pitch.</li>
<li>Garden walls and small retaining walls with drainage behind them.</li>
<li>Parging of foundation walls and step sides.</li>
</ul>
<h2>Good winter and short-day work</h2>
<p>Small step and wall jobs are how we fill short days, so they are often the easiest projects to schedule quickly. A $750 minimum applies.</p>
""",
    "faqs": [
      ("How much does it cost to rebuild brick steps?", "Most brick or stone steps run $500–$1,000 per step to rebuild in southeastern Pennsylvania, depending on width, materials and whether the base needs to be redone."),
      ("Can you match the brick on my house?", "Usually. We source new brick to match color and size, or reuse sound brick from the old steps where we can."),
      ("Do you build large retaining walls or patios?", "We build small garden and retaining walls. For large engineered walls and full patios we can refer you to a hardscape contractor we trust."),
    ],
  },
]
SVC = {s["slug"]: s for s in SERVICES}

# ------------------------------------------------------------------ TOWNS
TOWNS = [
  {"slug": "masonry-contractor-lansdale-pa", "name": "Lansdale", "county": "Montgomery County", "zip": "19446",
   "nearby": ["North Wales", "Hatfield", "Kulpsville", "Montgomeryville"],
   "intro": "Lansdale grew up around the railroad, and its streets are lined with brick twins, rowhomes and Victorians that are now a century old or more. That makes chimney crowns and repointing the most common work we do here.",
   "work": ["chimney-restoration", "brick-repointing", "steps-stoops-walls"],
   "note": "Lansdale's older blocks have a lot of shared chimneys on twins and rowhomes. When a party-wall chimney needs work, we can talk with both owners and price the stack as one job."},
  {"slug": "masonry-contractor-north-wales-pa", "name": "North Wales", "county": "Montgomery County", "zip": "19454",
   "nearby": ["Lansdale", "Gwynedd", "Upper Gwynedd", "Montgomeryville"],
   "intro": "North Wales is a compact Victorian borough with brick and stone homes close to the street, where front steps, stoops and chimneys are on show.",
   "work": ["brick-repointing", "steps-stoops-walls", "chimney-restoration"],
   "note": "On North Wales' older brick, we test mortar before repointing. Many of these homes were laid in lime and should be repointed the same way."},
  {"slug": "masonry-contractor-ambler-pa", "name": "Ambler", "county": "Montgomery County", "zip": "19002",
   "nearby": ["Fort Washington", "Blue Bell", "Lower Gwynedd", "Maple Glen"],
   "intro": "Ambler's historic borough and the older neighborhoods around it mix brick, local stone and stucco. It is a place where matching original mortar and stone matters.",
   "work": ["historic-lime-repointing", "chimney-restoration", "stone-veneer-repair"],
   "note": "Around Ambler we see both historic stone that needs lime work and newer homes with manufactured veneer that needs moisture checks. We do both."},
  {"slug": "masonry-contractor-souderton-pa", "name": "Souderton", "county": "Montgomery County", "zip": "18964",
   "nearby": ["Telford", "Harleysville", "Franconia", "Hatfield"],
   "intro": "Souderton's brick homes and the farmhouses of the surrounding townships give us a steady mix of chimney work, repointing and fieldstone repairs.",
   "work": ["chimney-restoration", "historic-lime-repointing", "brick-repointing"],
   "note": "Farmhouses out toward Franconia and Lower Salford are often fieldstone. We repoint them in lime with the joint texture matched to the original."},
  {"slug": "masonry-contractor-telford-pa", "name": "Telford", "county": "Montgomery & Bucks County", "zip": "18969",
   "nearby": ["Souderton", "Sellersville", "Perkasie", "Harleysville"],
   "intro": "Telford straddles the Montgomery-Bucks line, with an older brick core and newer neighborhoods around it. Work here ranges from century-old chimneys to veneer on homes built in the last few decades.",
   "work": ["chimney-restoration", "stone-veneer", "stone-veneer-repair"],
   "note": "If you are selling in Telford and the inspection flags veneer or a chimney, we can usually turn around a written estimate within 48 hours."},
  {"slug": "masonry-contractor-perkasie-pa", "name": "Perkasie", "county": "Bucks County", "zip": "18944",
   "nearby": ["Sellersville", "Telford", "Dublin", "Pennridge"],
   "intro": "Perkasie's historic brick borough and the stone homes in the hills around it are exactly the kind of masonry that rewards careful, matched repointing.",
   "work": ["brick-repointing", "historic-lime-repointing", "chimney-restoration"],
   "note": "We match Perkasie's older brick and mortar color with test panels before the full repoint, so the repair blends in on the street."},
  {"slug": "masonry-contractor-doylestown-pa", "name": "Doylestown", "county": "Bucks County", "zip": "18901",
   "nearby": ["Buckingham", "Chalfont", "Furlong", "Plumsteadville"],
   "intro": "Bucks County's seat has a historic downtown and is ringed by stone farmhouses, bank barns and walls. It is some of the finest traditional masonry in the region, and it deserves to be cared for with the right materials.",
   "work": ["historic-lime-repointing", "stone-veneer", "chimney-restoration"],
   "note": "For homes in or near Doylestown's historic district, we are glad to work with you on any review your project needs and to document materials and methods."},
  {"slug": "masonry-contractor-collegeville-pa", "name": "Collegeville", "county": "Montgomery County", "zip": "19426",
   "nearby": ["Trappe", "Skippack", "Limerick", "Audubon"],
   "intro": "Around Collegeville and the Perkiomen Valley, older stone farmhouses sit beside newer subdivisions finished in manufactured stone, so we do both lime repointing and veneer work here.",
   "work": ["stone-veneer-repair", "historic-lime-repointing", "stone-veneer"],
   "note": "Newer Collegeville homes with manufactured stone are worth a look at the base of the walls and where roofs meet siding. Those are the two places veneer most often traps water."},
  {"slug": "masonry-contractor-berks-county-pa", "name": "Berks County", "county": "Boyertown, Exeter, Wyomissing", "zip": "",
   "hub": True, "nearby": ["Boyertown", "Exeter", "Wyomissing", "Birdsboro"],
   "intro": "More than a quarter of the owner-occupied homes in Berks County were built in 1939 or earlier, among the highest shares in the state. That means a lot of soft brick and fieldstone that needs lime, not cement.",
   "work": ["historic-lime-repointing", "brick-repointing", "chimney-restoration"],
   "note": "In Berks we focus on larger repointing and rebuild projects in Boyertown, Exeter, Wyomissing and the surrounding townships."},
  {"slug": "masonry-contractor-lehigh-valley-pa", "name": "Lehigh Valley", "county": "Emmaus, Macungie, west Allentown", "zip": "",
   "hub": True, "nearby": ["Emmaus", "Macungie", "West Allentown", "Wescosville"],
   "intro": "About one in four homes in Lehigh County was built in 1939 or earlier. From Emmaus' brick streets to west Allentown's twins and the stone homes toward Macungie, the housing stock rewards careful restoration work.",
   "work": ["brick-repointing", "chimney-restoration", "historic-lime-repointing"],
   "note": "In the Lehigh Valley we take on larger repointing and chimney rebuild projects in Emmaus, Macungie and west Allentown."},
]

# ------------------------------------------------------------------ COMMON FAQ
HOME_FAQ = [
  ("How much does brick repointing cost in Montgomery County, PA?", "Most brick walls run $10–$18 per square foot with Portland-lime mortar, and $18–$30 per square foot for historic lime work with color matching. Stone foundations typically run $5,000–$12,000. See our <a href=\"masonry-cost-guide.html\">full cost guide</a>."),
  ("Should old brick be repointed with lime mortar?", "Usually, yes. Brick made before about 1930 is softer than modern brick. New mortar should be softer and more permeable than the brick, as the National Park Service's Preservation Brief 2 advises, so stress and moisture leave through the joints instead of cracking the brick."),
  ("Do you clean chimneys or install liners?", "No. We are masons, not sweeps. We work alongside local chimney sweeps: they handle cleaning, inspections and liners, and we handle crowns, repointing and rebuilds."),
  ("Is manufactured stone veneer a moisture risk in Pennsylvania?", "It can be if it is installed without a drainage plane, weep screed and kick-out flashing. Built to the manufacturer's guide and NCMA practice, it performs well. If yours has failed a moisture test, we can repair it."),
  ("What is included in the free masonry inspection?", "We check the chimney top and crown, mortar joints, brick and stone condition, and veneer weeps and flashing, then send you a photo report with three written options: repair, restore or rebuild."),
  ("What areas do you serve?", "Central and north Montgomery County and central Bucks County, including Lansdale, North Wales, Ambler, Souderton, Telford, Perkasie, Doylestown and Collegeville, plus larger projects in Berks County and the Lehigh Valley."),
]

PRICE_TABLE = [
  ("Chimney crown replacement", "Cast-in-place, drip edge, bond break", "$1,800–$3,500"),
  ("Chimney repointing", "Per sq ft; $1,200 minimum with staging", "$15–$30 / sq ft"),
  ("Chimney rebuild above the roofline", "Per linear ft; $2,500 minimum", "$175–$275 / lin ft"),
  ("Brick wall repointing", "Portland-lime mortar", "$10–$18 / sq ft"),
  ("Historic lime repointing", "Lime mortar, color matched", "$18–$30 / sq ft"),
  ("Stone foundation repointing", "Typical whole foundation", "$5,000–$12,000"),
  ("Stone veneer, new install", "With drainage plane and flashing", "$22–$40 / sq ft"),
  ("Failed veneer tear-off and rebuild", "Incl. typical sheathing repair; priced after testing", "$35–$60 / sq ft"),
  ("Brick or stone steps", "Per step", "$500–$1,000"),
]

MATERIALS = [
  ("Natural hydraulic lime", "NHL 2 / NHL 3.5 · lime putty", "linear-gradient(135deg,#E9E2D3,#CFC5B1)",
   "Breathable, slightly flexible mortar for pre-1940 brick and fieldstone. Softer than the masonry it holds, so the joint wears and the brick does not."),
  ("Portland-lime mortar", "Type N for walls · Type S where codes call for it", "linear-gradient(135deg,#BDB6AA,#9C958A)",
   "For modern brick and new work, mixed to the job rather than one bag for everything. Stronger is not better; matched is better."),
  ("Washed, graded sand", "Sharp sand · color matched", "linear-gradient(135deg,#D8B98A,#B8955F)",
   "Sand is most of a mortar's color and texture. We match grain size and tone to the original joints, then test panels dry before committing."),
  ("Clay brick", "Matched or salvaged", "linear-gradient(135deg,#A4482E,#6E2A1A)",
   "Replacement brick matched for size, color and hardness. Where we can, we reuse sound brick from the same wall."),
  ("Natural fieldstone and thin stone", "Local stone tones", "linear-gradient(135deg,#8F8370,#5E564B)",
   "Real stone for walls, foundations and veneer, set with joints and recesses that suit the stone rather than the catalog."),
  ("Flashing and drainage", "Kick-outs · counter-flashing · weep screed · two-layer WRB", "linear-gradient(135deg,#B87333,#7A4A22)",
   "The materials that keep water out of a wall: counter-flashing let into mortar joints, kick-outs at roof lines and a drainage plane behind every veneer."),
]

PROCESS = [
  ("Day one", "Free inspection", "We look at the chimney top, joints, brick, stone and flashing, and photograph everything."),
  ("Within days", "Three written options", "Repair, restore or rebuild, each with photos, a written scope and a firm price."),
  ("The keystone", "The mason on site", "The person who priced your job is on your job, every day it runs."),
  ("Build days", "Protected work", "Landscaping covered, scaffolding safe, mortar cured and protected from weather."),
  ("Last day", "Walkthrough", "We walk the work with you, share the photo record, and leave the site clean."),
]

# ------------------------------------------------------------------ LAYOUT
def nav(active=""):
    def cur(p): return ' aria-current="page"' if p == active else ""
    svc_links = "".join(f'<a href="{s["slug"]}.html"{cur(s["slug"])}>{esc(s["nav"])}<small>{esc(s["navsub"])}</small></a>' for s in SERVICES)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="hdr">
 <div class="hdr-in">
  <a class="brand" href="index.html" aria-label="{esc(C['brand'])} home">{mark(44)}{wordmark()}</a>
  <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  <nav class="nav" id="nav" aria-label="Main">
   <div class="dd"><button class="navbtn" aria-expanded="false">Services <svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>
    <div class="dd-menu">{svc_links}</div></div>
   <a href="our-craft.html"{cur("our-craft")}>Our craft</a>
   <a href="masonry-cost-guide.html"{cur("cost")}>Cost guide</a>
   <a href="service-areas.html"{cur("areas")}>Service areas</a>
   <a href="trade-partners.html"{cur("partners")}>Trade partners</a>
  </nav>
  <div class="hdr-cta"><a class="phone" href="tel:{TEL}">{esc(C['phone'])}</a><a class="btn btn-primary" href="{BOOK}">Free inspection</a></div>
 </div>
</header>"""

def footer():
    svc = "".join(f'<li><a href="{s["slug"]}.html">{esc(s["nav"])}</a></li>' for s in SERVICES)
    towns = "".join(f'<li><a href="{t["slug"]}.html">{esc(t["name"])}</a></li>' for t in TOWNS)
    return f"""<footer class="ftr">
 <div class="wrap">
  <div class="ftr-grid">
   <div>
    <a class="brand" href="index.html" aria-label="{esc(C['brand'])} home">{mark(52)}{wordmark()}</a>
    <p class="nap">Restoration masonry for {esc(C['base_region'])} and Southeastern Pennsylvania.<br>
    <a href="tel:{TEL}">{esc(C['phone'])}</a> · <a href="mailto:{esc(C['email'])}">{esc(C['email'])}</a><br>
    {esc(C['hours'])}<br>PA HICPA Reg. #{esc(C['hicpa'])}</p>
   </div>
   <div><h4>Services</h4><ul>{svc}</ul></div>
   <div><h4>Service areas</h4><ul>{towns}</ul></div>
   <div><h4>Company</h4><ul>
    <li><a href="our-craft.html">Our craft and materials</a></li>
    <li><a href="masonry-cost-guide.html">Masonry cost guide</a></li>
    <li><a href="free-masonry-inspection.html">Free masonry inspection</a></li>
    <li><a href="trade-partners.html">Sweeps, inspectors and realtors</a></li>
    <li><a href="service-areas.html">All service areas</a></li></ul></div>
  </div>
  <div class="ftr-base"><span>© <span id="yr">{YEAR}</span> {esc(C['brand'])}. Registered under PA HICPA. Insured.</span><span>Chimney rebuilds · Lime repointing · Stone veneer</span></div>
 </div>
</footer>
<div class="callbar"><a class="btn btn-ghost" href="tel:{TEL}">Call {esc(C['phone'])}</a><a class="btn btn-primary" href="{BOOK}">Free inspection</a></div>"""

def business_schema():
    areas = [{"@type": "City", "name": f"{t['name']}, PA"} for t in TOWNS if not t.get("hub")]
    areas += [{"@type": "AdministrativeArea", "name": n} for n in ("Montgomery County, PA", "Bucks County, PA", "Berks County, PA", "Lehigh County, PA")]
    d = {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": C["site_url"] + "/#business",
        "name": C["brand"], "url": C["site_url"] + "/", "telephone": TEL, "email": C["email"],
        "image": C["site_url"] + "/assets/img/og.jpg", "logo": C["site_url"] + "/assets/img/logo.svg",
        "description": "Restoration masonry contractor: chimney restoration and rebuilds, brick and historic lime repointing, and stone veneer installation and repair in Southeastern Pennsylvania.",
        "address": {"@type": "PostalAddress", "addressRegion": "PA", "addressCountry": "US", "addressLocality": "Montgomery County"},
        "areaServed": areas, "priceRange": "$$$",
        "knowsAbout": ["Brick repointing", "Tuckpointing", "Lime mortar", "Chimney crown replacement", "Chimney rebuild", "Stone veneer installation", "Stone veneer remediation", "Fieldstone masonry"],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Masonry services", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f'{C["site_url"]}/{s["slug"]}.html'}} for s in SERVICES]},
    }
    if C["google_profile"]: d["sameAs"] = [C["google_profile"]]
    return d

def faq_schema(faqs):
    import re
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]}

def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": f'{C["site_url"]}/{u}'} for i, (n, u) in enumerate(items)]}

def page(path, title, desc, body, active="", schemas=(), og_img="assets/img/og.jpg", preload=""):
    canon = C["site_url"] + "/" + ("" if path == "index.html" else path)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{esc(C['brand'])}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{C['site_url']}/{og_img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1A1817">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Cormorant+Garamond:ital,wght@1,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
{preload}<link rel="stylesheet" href="assets/css/site.css">
{ld}
</head>
<body>
{nav(active)}
<main id="main">
{body}
</main>
{footer()}
<script src="assets/js/site.js" defer></script>
</body>
</html>
"""
    with open(os.path.join(HERE, path), "w", encoding="utf-8") as f:
        f.write(doc)
    return path

# ------------------------------------------------------------------ SHARED BLOCKS
def faq_block(faqs, title="Questions homeowners ask", dark=False):
    items = "".join(f'<details><summary>{esc(q)}</summary><div class="a">{a}</div></details>' for q, a in faqs)
    cls = "stone" if dark else "light"
    return f"""<section class="band {cls}"><div class="wrap split">
 <div class="rv"><div class="joint left"><span>FAQ</span></div><h2>{esc(title)}</h2><p class="muted">Straight answers, so you know what you are looking at before anyone climbs a ladder.</p></div>
 <div class="faq rv">{items}</div></div></section>"""

def price_rows(rows):
    return "".join(f'<tr><td>{esc(a)}<small>{esc(b)}</small></td><td class="num" data-l="Typical">{esc(c)}</td></tr>' for a, b, c in rows)

def keystone_cta(title="Book a free masonry inspection", lede="We look at the chimney top, the joints, the stone and the flashing, then send a photo report with three written options. No charge, no pressure."):
    arch = mark(220).replace('class="mark"', 'class="arch"')
    return f"""<section class="band keycta"><div class="wrap rv">
 {arch}
 <h2>{esc(title)}</h2>
 <p class="lede">{esc(lede)}</p>
 <div class="btns"><a class="btn btn-primary" href="{BOOK}">Book your free inspection <span class="arrow">→</span></a><a class="btn btn-ghost" href="tel:{TEL}">Call {esc(C['phone'])}</a></div>
 <p class="small">Serving Montgomery, Bucks, Berks and Lehigh counties · PA HICPA Reg. #{esc(C['hicpa'])}</p>
</div></section>"""

def service_cards(slugs=None, wide_first=True):
    out = []
    for i, s in enumerate([SVC[x] for x in (slugs or [x["slug"] for x in SERVICES])]):
        w = ""
        out.append(f"""<a class="svc rv{w}" href="{s['slug']}.html"><img src="{s['img']}" alt="" loading="lazy" decoding="async">
 <div class="svc-body"><h3>{esc(s['name'])}</h3><p>{esc(s['card'])}</p><div class="from"><span>{esc(s['from'][0])}</span><b>{esc(s['from'][1])}</b></div></div></a>""")
    return "".join(out)

def ledger():
    return "".join(f"""<div class="mat rv"><div class="swatch" style="background:{bg}"></div><div><h3>{esc(n)}</h3><div class="spec">{esc(sp)}</div><p>{esc(t)}</p></div></div>""" for n, sp, bg, t in MATERIALS)

def process_block():
    steps = "".join(f'<div class="step rv"><div class="when">{esc(w)}</div><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for w, h, p in PROCESS)
    return f"""<section class="band light"><div class="wrap">
 <div class="head rv"><div><div class="joint left"><span>HOW A JOB RUNS</span></div><h2>Five courses, one keystone</h2></div>
 <p class="lede muted">Every job is laid out the same way, so you always know what happens next and who will be on your property.</p></div>
 <div class="course key">{steps}</div></div></section>"""

def phero(h1, lede, crumbs, img, facts=""):
    cr = " / ".join(f'<a href="{u}">{esc(n)}</a>' if u else f'<span>{esc(n)}</span>' for n, u in crumbs)
    return f"""<section class="phero"><div class="bg" style="background-image:url('{img}')"></div>
 <div class="wrap"><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav>
 <h1>{h1}</h1><p class="lede">{esc(lede)}</p>
 <div class="btns" style="margin-top:28px"><a class="btn btn-primary" href="{BOOK}">Free inspection <span class="arrow">→</span></a><a class="btn btn-ghost" href="tel:{TEL}">{esc(C['phone'])}</a></div>
 {facts}</div></section>"""

def inspection_form(heading=True, partner=False):
    svc_opts = "".join(f'<label><input type="checkbox" name="service" value="{esc(s["nav"])}"> {esc(s["nav"])}</label>' for s in SERVICES)
    who = ('<div><label for="f-role">You are a</label><select id="f-role" name="role" required><option value="">Choose one</option>'
           '<option>Chimney sweep</option><option>Home inspector</option><option>Moisture tester</option><option>Realtor</option><option>Roofer</option><option>Other trade</option></select></div>'
           if partner else
           '<div><label for="f-town">Town</label><input id="f-town" name="town" autocomplete="address-level2" placeholder="e.g. Lansdale" required></div>')
    return f"""<form class="form" data-endpoint="{esc(C['form_endpoint'])}" data-phone="{esc(C['phone'])}" novalidate>
 <div><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
 <div><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
 <div><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
 {who}
 <div class="full"><label>What do you need looked at?</label><div class="opts">{svc_opts}</div></div>
 <div class="full"><label for="f-msg">{'Property and timeline' if partner else 'Tell us what you are seeing'}</label><textarea id="f-msg" name="message" placeholder="{'Address, closing date, and what the report flagged' if partner else 'Cracked crown, leak in the attic, loose brick on the steps…'}"></textarea></div>
 <div class="full"><button class="btn btn-primary" type="submit">{'Send the job' if partner else 'Request my free inspection'} <span class="arrow">→</span></button>
 <p class="form-note">We reply within one business day. Prefer to talk? Call {esc(C['phone'])}.</p></div>
 <div class="form-status" role="status" aria-live="polite"></div>
</form>"""

# ------------------------------------------------------------------ PAGES
def build_home():
    proof = [("report", "Free photo inspection", "Chimney top, joints, stone and flashing, documented."),
             ("three", "Three written options", "Repair, restore or rebuild, priced in writing."),
             ("trowel", "Lime for pre-1940 homes", "Mortar matched to old brick and fieldstone.")]
    proof_html = "".join(f'<div>{ICON[i]}<p class="mb0"><b>{esc(a)}</b><span>{esc(b)}</span></p></div>' for i, a, b in proof)
    towns = "".join(f'<a href="{t["slug"]}.html"><b>{esc(t["name"])}</b><span>{esc(t["county"])}</span></a>' for t in TOWNS)
    gal = [("assets/img/brick-wide.jpg", "Running-bond brick, repointed"), ("assets/img/stone-close.jpg", "Fieldstone, lime joints"),
           ("assets/img/brick-close.jpg", "Chimney stack brick"), ("assets/img/stone-wide.jpg", "Natural stone veneer"),
           ("assets/img/relay.jpg", "Brick to stone transition"), ("assets/img/brick-raking.jpg", "Raking light on new joints")]
    gal_html = "".join(f'<figure><img src="{s}" alt="{esc(c)}" loading="lazy" decoding="async"><figcaption>{esc(c)}</figcaption></figure>' for s, c in gal)
    body = f"""
<section class="hero" aria-label="Introduction">
 <div class="hero-media"><video muted loop playsinline preload="none" poster="assets/video/hero-poster.jpg" data-base="" aria-hidden="true"></video></div>
 <div class="hero-in">
  <div class="hero-copy">
   <p class="kicker">Restoration masonry · Montgomery &amp; Bucks County, PA</p>
   <h1>Stone, brick and mortar, <em>laid to outlast the house.</em></h1>
   <p class="lede">Chimney rebuilds, historic lime repointing and stone veneer built over a real drainage plane, by the mason who prices your job and stays on it until the last joint is struck.</p>
   <div class="btns"><a class="btn btn-primary" href="{BOOK}">Book a free masonry inspection <span class="arrow">→</span></a><a class="btn btn-ghost" href="masonry-cost-guide.html">See what work costs</a></div>
  </div>
  <div class="hero-proof">{proof_html}</div>
 </div>
 <button class="vid-toggle" aria-label="Pause background video"></button>
 <div class="scroll-cue" aria-hidden="true"></div>
</section>

<section class="band light">
 <div class="wrap">
  <div class="joint left rv"><span>THE CRAFT</span></div>
  <p class="manifesto rv">Anyone can sell you a patch. We build masonry the way it was meant to be built: <em>matched mortar, sound joints, and a wall that sheds water</em> for the next fifty years.</p>
  <div class="pillars">
   <div class="rv"><h3>On every job</h3><p>The mason who inspects and prices your work is the mason on your scaffold. No hand-offs to a crew you never met.</p></div>
   <div class="rv"><h3>Materials that suit the wall</h3><p>Lime for soft historic brick, Portland-lime for modern work, real stone and real flashing. Never one bag for every wall.</p></div>
   <div class="rv"><h3>Proof, not promises</h3><p>Every inspection and every layer we cover is photographed, so you can see what is inside your walls.</p></div>
  </div>
 </div>
</section>

<section class="band">
 <div class="wrap">
  <div class="head rv"><div><div class="joint left"><span>SERVICES</span></div><h2>Restoration work, done to a standard</h2></div>
  <p class="lede muted">We focus on the masonry that rewards skill: chimneys, joints and stone. Typical Southeastern Pennsylvania pricing is shown on every service.</p></div>
  <div class="g3">{service_cards()}</div>
 </div>
</section>

<section class="band stone">
 <div class="wrap">
  <div class="head rv"><div><div class="joint left"><span>QUALITY MATERIALS</span></div><h2>The materials ledger</h2></div>
  <p class="lede muted">Masonry is only as good as what goes into the joint. Here is what we use, and why.</p></div>
  <div class="ledger">{ledger()}</div>
 </div>
</section>

{process_block()}

<section class="band">
 <div class="wrap split even">
  <div class="rv">
   <div class="joint left"><span>WHY MORTAR MATTERS</span></div>
   <h2>The wrong mortar breaks good brick</h2>
   <p class="lede muted">Brick made before about 1930 is softer than modern brick. Repoint it with hard cement mortar, and stress and moisture leave through the brick instead of the joint. The faces crack and pop off.</p>
   <p class="muted">The National Park Service's guidance on historic repointing is clear: new mortar should be softer and more permeable than the masonry around it. Across Montgomery, Berks and Lehigh counties, roughly 142,000 homes were built in 1939 or earlier. We repoint them the way they were built.</p>
   <a class="btn btn-ghost" href="historic-lime-repointing.html" style="margin-top:12px">About lime repointing <span class="arrow">→</span></a>
  </div>
  <div class="rv">
   <div class="ba"><img class="before" src="assets/img/brick-wide.jpg" alt="Brick wall before repointing"><img class="after" src="assets/img/brick-wide.jpg" alt="Brick wall after repointing">
    <input type="range" min="0" max="100" value="50" aria-label="Compare before and after"><div class="handle"></div><span class="tag l">Before</span><span class="tag r">After</span></div>
   <p class="note" style="margin-top:12px">Drag to compare. Renderings shown until project photography is added.</p>
  </div>
 </div>
</section>

<section class="band light">
 <div class="wrap split">
  <div class="rv"><div class="joint left"><span>COST GUIDE</span></div><h2>What masonry costs here</h2>
   <p class="muted">Typical 2026 ranges for Southeastern Pennsylvania. Local mason wages and the age of our housing stock put real restoration work above the national averages you see online. Your written estimate is the price.</p>
   <div class="btns" style="margin-top:20px"><a class="btn btn-primary" href="masonry-cost-guide.html">Full cost guide <span class="arrow">→</span></a></div>
   <p class="note" style="margin-top:18px">$750 minimum job · Financing available on projects over $3,000</p></div>
  <div class="rv"><table class="tbl"><thead><tr><th>Job</th><th class="num">Typical range</th></tr></thead><tbody>{price_rows(PRICE_TABLE[:6])}</tbody></table></div>
 </div>
</section>

<section class="band">
 <div class="wrap">
  <div class="head rv"><div><div class="joint left"><span>THE WORK</span></div><h2>Laid by hand</h2></div>
   <div class="gal-nav" data-gal="gal"><button class="prev" aria-label="Previous">←</button><button class="next" aria-label="Next">→</button></div></div>
  <div class="gal rv" id="gal" tabindex="0" aria-label="Project gallery">{gal_html}</div>
  <p class="note" style="margin-top:14px">Renderings shown until project photography is added.</p>
 </div>
</section>

<section class="band light">
 <div class="wrap">
  <div class="head rv"><div><div class="joint left"><span>SERVICE AREAS</span></div><h2>Close to home, by design</h2></div>
  <p class="lede muted">We keep most jobs within about 40 minutes of the shop, so your mason spends the day on your wall, not in traffic.</p></div>
  <div class="towns rv">{towns}</div>
 </div>
</section>

{faq_block(HOME_FAQ, dark=True)}

<section class="band light tight"><div class="wrap split even">
 <div class="rv"><div class="joint left"><span>FOR THE TRADES</span></div><h2>Sweeps, inspectors and realtors</h2>
 <p class="muted">We do not sweep chimneys or compete for your customers. Send us the rebuilds, repoints and failed veneer your reports turn up, and we will have a written estimate back within 48 hours for pre-sale repairs.</p></div>
 <div class="rv"><a class="btn btn-primary" href="trade-partners.html">Become a referral partner <span class="arrow">→</span></a></div>
</div></section>

{keystone_cta()}
"""
    preload = '<link rel="preload" as="image" href="assets/video/hero-poster.jpg">\n'
    return page("index.html", "Lomonaco Masonry | Chimney Rebuilds, Lime Repointing & Stone Veneer in Montgomery & Bucks County, PA",
                "Restoration masonry in Southeastern PA: chimney crowns and rebuilds, brick and historic lime repointing, and stone veneer done to a real drainage standard. Free photo inspection.",
                body, schemas=[business_schema(), faq_schema(HOME_FAQ)], preload=preload)

def build_service(s):
    others = [x for x in SERVICES if x["slug"] != s["slug"]]
    rel = "".join(f'<a class="link" href="{x["slug"]}.html">{esc(x["name"])} →</a>' for x in others)
    areas = "".join(f'<a class="link" href="{t["slug"]}.html">{esc(t["name"])}</a>' for t in TOWNS[:8])
    body = phero(esc(s["h1"]), s["lede"], [("Home", "index.html"), ("Services", ""), (s["nav"], "")], s["img"],
                 f'<div class="facts"><span><b>{esc(s["from"][0])}:</b> {esc(s["from"][1])}</span><span><b>Free</b> photo inspection</span><span><b>3</b> written options</span></div>')
    body += f"""
<section class="band light"><div class="wrap split">
 <div class="prose rv">{s['body']}</div>
 <aside class="aside rv">
  <div class="card"><h3>Typical pricing</h3><ul>{"".join(f'<li><span>{esc(a)}</span><b>{esc(c)}</b></li>' for a, b, c in s['prices'])}</ul>
   <p class="note" style="margin:14px 0 0">Southeastern PA, 2026. Your written estimate is the price. <a href="masonry-cost-guide.html">Full cost guide</a></p></div>
  <div class="card"><h3>Free inspection</h3><p class="muted" style="font-size:15px">Photo report and three written options: repair, restore or rebuild.</p><a class="btn btn-primary" href="{BOOK}" style="width:100%">Book now</a></div>
  <div class="card"><h3>Related services</h3>{rel}</div>
 </aside>
</div></section>
<section class="band stone tight"><div class="wrap"><div class="joint left"><span>WHERE WE DO THIS WORK</span></div>
 <p class="muted" style="max-width:70ch">{esc(s['name'])} across central and north Montgomery County, central Bucks County, Berks County and the Lehigh Valley.</p>
 <div class="g3" style="gap:0 24px">{areas}</div></div></section>
{faq_block(s['faqs'], title=s['name'] + ': common questions')}
{keystone_cta()}
"""
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"],
              "provider": {"@id": C["site_url"] + "/#business"}, "url": f'{C["site_url"]}/{s["slug"]}.html',
              "description": s["desc"],
              "areaServed": [f"{t['name']}, PA" for t in TOWNS if not t.get("hub")] + ["Berks County, PA", "Lehigh County, PA"]}
    return page(f'{s["slug"]}.html', s["title"], s["desc"], body, active=s["slug"],
                schemas=[svc_ld, faq_schema(s["faqs"]), crumbs_schema([("Home", ""), (s["name"], s["slug"] + ".html")])])

def build_town(t):
    hub = t.get("hub")
    place = t["name"] if hub else f'{t["name"]}, PA'
    work = [SVC[w] for w in t["work"]]
    work_html = "".join(f'<li><a href="{w["slug"]}.html"><b>{esc(w["name"])}</b></a>: {esc(w["card"])}</li>' for w in work)
    others = "".join(f'<a class="link" href="{x["slug"]}.html">{esc(x["name"])}</a>' for x in TOWNS if x["slug"] != t["slug"])
    faqs = [
        (f"Do you do masonry work in {t['name']}?", f"Yes. {t['name']} is part of our regular service area" + ("" if not hub else ", where we focus on larger repointing and rebuild projects") + f". We also work in nearby {', '.join(t['nearby'][:-1])} and {t['nearby'][-1]}."),
        (f"What does a chimney repair cost in {t['name']}?", "Crown replacement typically runs $1,800–$3,500, chimney repointing $15–$30 per square foot, and rebuilds above the roofline $175–$275 per linear foot with a $2,500 minimum. The free inspection gives you a firm written price."),
        (f"How soon can you inspect a property in {t['name']}?", "We usually schedule free inspections within a week, and faster for pre-sale repairs flagged on a home inspection."),
    ]
    h1 = f"Masonry contractor in {esc(t['name'])}" + ("" if hub else ", PA")
    lede = f"Chimney restoration, brick and lime repointing and stone veneer for homes in {t['name']} and nearby {', '.join(t['nearby'][:3])}."
    body = phero(h1, lede, [("Home", "index.html"), ("Service areas", "service-areas.html"), (t["name"], "")], work[0]["img"],
                 f'<div class="facts"><span><b>Area:</b> {esc(t["county"])}</span>' + (f'<span><b>ZIP:</b> {esc(t["zip"])}</span>' if t["zip"] else "") + '<span><b>Free</b> photo inspection</span></div>')
    body += f"""
<section class="band light"><div class="wrap split">
 <div class="prose rv">
  <h2>Masonry in {esc(t['name'])}</h2>
  <p>{esc(t['intro'])}</p>
  <h3>Work we do most here</h3>
  <ul>{work_html}</ul>
  <h3>Local note</h3>
  <p>{esc(t['note'])}</p>
  <h3>What to expect</h3>
  <p>Every job starts with a free inspection and a photo report, followed by three written options: repair, restore or rebuild. The mason who prices your job is the mason on it. We protect your landscaping, keep scaffolding safe and leave the site clean.</p>
 </div>
 <aside class="aside rv">
  <div class="card"><h3>Typical pricing</h3><ul>{"".join(f'<li><span>{esc(a)}</span><b>{esc(c)}</b></li>' for a, b, c in PRICE_TABLE[:5])}</ul>
   <p class="note" style="margin:14px 0 0"><a href="masonry-cost-guide.html">Full cost guide</a></p></div>
  <div class="card"><h3>Book in {esc(t['name'])}</h3><p class="muted" style="font-size:15px">Free inspection, photo report, three written options.</p><a class="btn btn-primary" href="{BOOK}" style="width:100%">Free inspection</a></div>
  <div class="card"><h3>Other areas</h3>{others}</div>
 </aside>
</div></section>
{faq_block(faqs, title=f"Masonry in {t['name']}: questions", dark=True)}
{keystone_cta(title=f"Book a free inspection in {t['name']}")}
"""
    title = f"Masonry Contractor in {place} | Chimney, Repointing & Stone | Lomonaco Masonry"
    desc = f"Restoration masonry in {place}: chimney repair and rebuilds, brick and lime repointing, stone veneer installation and repair. Free photo inspection and three written options."
    return page(f'{t["slug"]}.html', title, desc, body, active="areas",
                schemas=[faq_schema(faqs), crumbs_schema([("Home", ""), ("Service areas", "service-areas.html"), (t["name"], t["slug"] + ".html")])])

def build_areas():
    tierA = "".join(f'<a href="{t["slug"]}.html"><b>{esc(t["name"])}</b><span>{esc(t["county"])}</span></a>' for t in TOWNS if not t.get("hub"))
    tierB = "".join(f'<a href="{t["slug"]}.html"><b>{esc(t["name"])}</b><span>{esc(t["county"])}</span></a>' for t in TOWNS if t.get("hub"))
    counties = [("Montgomery County", "239,600", "$436,700", "16.6%"), ("Bucks County", "193,200", "$421,700", "Under 10%"),
                ("Berks County", "116,400", "$257,300", "27.6%"), ("Lehigh County", "94,700", "$300,400", "24.4%")]
    rows = "".join(f'<tr><td>{a}</td><td class="num" data-l="Owner-occupied homes">{b}</td><td class="num" data-l="Median value">{c}</td><td class="num" data-l="Built 1939 or earlier">{d}</td></tr>' for a, b, c, d in counties)
    body = phero("Where we work", "Central and north Montgomery County and central Bucks County every week, with larger repointing and rebuild projects in Berks County and the Lehigh Valley.",
                 [("Home", "index.html"), ("Service areas", "")], "assets/img/stone-wide.jpg")
    body += f"""
<section class="band light"><div class="wrap">
 <div class="head rv"><div><div class="joint left"><span>EVERY WEEK</span></div><h2>Montgomery &amp; Bucks</h2></div><p class="lede muted">Older boroughs, fine stone farmhouses and short drives.</p></div>
 <div class="towns rv">{tierA}</div>
 <div class="head rv" style="margin-top:72px"><div><div class="joint left"><span>LARGER PROJECTS</span></div><h2>Berks &amp; Lehigh</h2></div><p class="lede muted">Some of the oldest housing stock in Pennsylvania. We take on full repoints and chimney rebuilds here.</p></div>
 <div class="towns two rv">{tierB}</div>
</div></section>
<section class="band stone"><div class="wrap split">
 <div class="rv"><div class="joint left"><span>THE HOUSING STOCK</span></div><h2>Old homes, built to be repaired</h2><p class="muted">Across the four counties there are about 644,000 owner-occupied homes. In Berks and Lehigh, roughly a quarter were built before 1940, most of them in lime mortar.</p></div>
 <div class="rv"><table class="tbl"><thead><tr><th>County</th><th class="num">Owner-occupied homes</th><th class="num">Median value</th><th class="num">Built 1939 or earlier</th></tr></thead><tbody>{rows}</tbody></table>
 <p class="note" style="margin-top:14px">Sources: U.S. Census QuickFacts (ACS 2020–2024; Bucks 2019–2023), ACS 2023 via Stacker, DVRPC.</p></div>
</div></section>
{keystone_cta()}
"""
    return page("service-areas.html", "Masonry Service Areas: Montgomery, Bucks, Berks & Lehigh County, PA | Lomonaco Masonry",
                "Lomonaco Masonry serves Lansdale, North Wales, Ambler, Souderton, Telford, Perkasie, Doylestown, Collegeville, Berks County and the Lehigh Valley.",
                body, active="areas", schemas=[crumbs_schema([("Home", ""), ("Service areas", "service-areas.html")])])

def build_cost():
    faqs = [
        ("Why are your prices higher than national averages?", "National averages are dominated by small patch jobs and lower-cost regions. Philadelphia-area mason wages have risen about 14% since 2020, and our older homes need more staging, lime work and matching. Restoration done right costs more than a patch, and lasts far longer."),
        ("Is there a minimum job size?", "Yes, $750. It keeps small calls from crowding out the repairs that cannot wait."),
        ("Do you offer financing?", "Yes, on projects over $3,000, so larger rebuilds and full repoints can be spread into monthly payments."),
        ("Will my price change after we sign?", "Your written estimate is the price for the scope it describes. If we open a wall and find hidden damage, such as rotted sheathing behind veneer, we stop, show you photos, and agree any change in writing before going further. Because material costs are moving, estimates include a materials escalation clause and are valid for a stated period."),
        ("What drives the cost of a masonry job?", "Access and staging (height, roof pitch, scaffolding), how deep the damage goes, matching brick, stone or mortar, and the time of year. Historic lime work is slower than standard repointing."),
    ]
    body = phero("Masonry cost guide for Southeastern PA", "Typical 2026 prices for chimney work, repointing, stone veneer and steps in Montgomery, Bucks, Berks and Lehigh counties, and what moves a price up or down.",
                 [("Home", "index.html"), ("Cost guide", "")], "assets/img/brick-wide.jpg")
    body += f"""
<section class="band light"><div class="wrap split">
 <div class="rv"><div class="joint left"><span>2026 RANGES</span></div><h2>Typical prices</h2>
  <p class="muted">These are the ranges we see for properly done restoration work in our area. They are deliberately above the headline averages online, which are dominated by small patch jobs. Your written estimate is the price.</p>
  <ul class="muted" style="padding-left:1.1em;font-size:16px"><li>$750 minimum job</li><li>Financing available on projects over $3,000</li><li>Every estimate includes three options</li></ul></div>
 <div class="rv"><table class="tbl"><thead><tr><th>Job</th><th class="num">Typical range</th></tr></thead><tbody>{price_rows(PRICE_TABLE)}</tbody></table></div>
</div></section>
<section class="band stone"><div class="wrap">
 <div class="head rv"><div><div class="joint left"><span>WHAT MOVES A PRICE</span></div><h2>Five things that change the number</h2></div></div>
 <div class="g3">
  <div class="card rv"><h3>Access and staging</h3><p class="muted">Tall chimneys, steep roofs and tight lots need roof brackets or scaffolding. That is why chimney repointing carries a $1,200 minimum when staging is needed.</p></div>
  <div class="card rv"><h3>Depth of damage</h3><p class="muted">Joints eroded a quarter inch are a repoint. Brick loose through the wall is a rebuild. The inspection tells us which.</p></div>
  <div class="card rv"><h3>Matching</h3><p class="muted">Color-matched lime mortar, salvaged brick and natural stone take longer to source and lay than standard materials.</p></div>
  <div class="card rv"><h3>What is behind the wall</h3><p class="muted">Veneer remediation is priced after moisture testing, because wet sheathing changes the scope.</p></div>
  <div class="card rv"><h3>Season</h3><p class="muted">Mortar work below about 40°F needs cold-weather procedures. Spring and early summer have the most open days.</p></div>
  <div class="card rv"><h3>Materials</h3><p class="muted">Cement, mortar, lintels and flashing costs are volatile. We refresh pricing quarterly and buy materials per job.</p></div>
 </div></div></section>
{faq_block(faqs, title="Cost questions")}
{keystone_cta(title="Get a firm price, free", lede="A free inspection turns these ranges into a written price for your house, with three options to choose from.")}
"""
    return page("masonry-cost-guide.html", "Masonry Cost Guide 2026: Chimney, Repointing & Stone Veneer Prices in SE PA | Lomonaco Masonry",
                "What chimney repair, brick repointing, lime mortar work and stone veneer cost in Montgomery, Bucks, Berks and Lehigh County, PA in 2026, and what drives the price.",
                body, active="cost", schemas=[faq_schema(faqs), crumbs_schema([("Home", ""), ("Cost guide", "masonry-cost-guide.html")])])

def build_craft():
    skills = [("Lime mortar and mortar matching", "For pre-1940 brick and fieldstone, matched in color, sand and strength with test panels before the real work."),
              ("Chimney rebuilds done properly", "Cast crowns with drip edges and bond breaks, coordinated counter-flashing, and clean hand-offs to your sweep for flue work."),
              ("Veneer over a real drainage plane", "Installed to the manufacturer's guide and NCMA practice, and the diagnosis and repair of veneer that was not."),
              ("Natural fieldstone", "For the farmhouses, foundations and walls of Bucks and Berks, with joints and recesses true to the original."),
              ("Moisture diagnosis", "Meters, probes and reading stains, so we sell the fix for the cause and not just the labor.")]
    sk = "".join(f'<div class="mat rv" style="grid-template-columns:minmax(0,1fr)"><div><h3>{esc(a)}</h3><p>{esc(b)}</p></div></div>' for a, b in skills)
    body = phero("An old-world name, held to an old-world standard", "Lomonaco Masonry is a restoration mason. We do fewer kinds of work than a general contractor, and we do them the way the best masons always have.",
                 [("Home", "index.html"), ("Our craft", "")], "assets/img/relay.jpg")
    body += f"""
<section class="band light"><div class="wrap split">
 <div class="rv"><div class="joint left"><span>WHAT WE BELIEVE</span></div><p class="manifesto">A wall is only as good as its <em>joints</em>.</p></div>
 <div class="prose rv">
  <p>Southeastern Pennsylvania is full of masonry built by people who knew what they were doing: brick borough streets, fieldstone farmhouses, chimneys that have stood a century. Much of it now needs care, and a lot of it is being patched by crews who use one bag of mortar for every wall.</p>
  <p>We take the opposite approach. We match mortar to the brick, build crowns that actually shed water, set veneer over a wall that can drain, and photograph the layers you will never see again. The mason who inspects and prices your job is on your scaffold until it is finished.</p>
  <p>Pennsylvania has no state masonry license. Anyone can call themselves a mason. The difference shows in the work, and in what is behind it.</p>
 </div>
</div></section>
<section class="band stone"><div class="wrap">
 <div class="head rv"><div><div class="joint left"><span>QUALITY MATERIALS</span></div><h2>The materials ledger</h2></div><p class="lede muted">What goes into every joint, and why.</p></div>
 <div class="ledger">{ledger()}</div></div></section>
<section class="band"><div class="wrap">
 <div class="head rv"><div><div class="joint left"><span>THE SKILLS</span></div><h2>Five disciplines we practice</h2></div><p class="lede muted">The work that separates restoration masonry from patching.</p></div>
 <div class="ledger">{sk}</div></div></section>
{process_block()}
{keystone_cta()}
"""
    return page("our-craft.html", "Our Craft & Materials | Restoration Masonry in Southeastern PA | Lomonaco Masonry",
                "How Lomonaco Masonry works: lime and Portland-lime mortars matched to the wall, real stone, real flashing, photographed layers and the mason on every job.",
                body, active="our-craft", schemas=[crumbs_schema([("Home", ""), ("Our craft", "our-craft.html")])])

def build_inspection():
    checks = [("Chimney top", "Crown, cap, flue tile surround, top courses of brick"), ("Mortar joints", "Depth of erosion, cracking, past repairs and mortar type"),
              ("Brick and stone", "Spalling, cracking, loose units and hardness"), ("Veneer and stucco details", "Weep screed, clearances, kick-out flashing, staining"),
              ("Flashing", "Step and counter-flashing at chimneys and roof lines"), ("Steps and walls", "Settlement, pitch, frost damage")]
    ck = "".join(f'<li><span><b>{esc(a)}</b><br><span class="muted" style="font-size:14px">{esc(b)}</span></span></li>' for a, b in checks)
    body = phero("Free masonry inspection", "We look at your chimney top, joints, brick, stone and flashing, then send a photo report with three written options: repair, restore or rebuild.",
                 [("Home", "index.html"), ("Free inspection", "")], "assets/img/brick-close.jpg")
    body += f"""
<section class="band light" id="book"><div class="wrap split">
 <div class="rv"><div class="joint left"><span>WHAT WE CHECK</span></div><h2>A real inspection, not a sales visit</h2>
  <div class="card" style="margin-top:20px"><ul>{ck}</ul></div>
  <p class="muted" style="margin-top:20px">You get the photos either way. If the right answer is that nothing needs doing yet, we will tell you.</p></div>
 <div class="rv"><h2>Request your inspection</h2>{inspection_form()}</div>
</div></section>
{process_block()}
"""
    return page("free-masonry-inspection.html", "Free Masonry Inspection with Photo Report | Montgomery & Bucks County, PA | Lomonaco Masonry",
                "Book a free masonry inspection: chimney top, mortar joints, brick, stone, veneer and flashing, with a photo report and three written options.",
                body, schemas=[crumbs_schema([("Home", ""), ("Free inspection", "free-masonry-inspection.html")])])

def build_partners():
    who = [("Chimney sweeps", "Send us the crowns, repoints and rebuilds you find. We do not sweep or reline, and we hand flue and liner work back to you."),
           ("Home inspectors", "Your report flags it, we price it. Written estimates within 48 hours for pre-sale repairs, with photos your clients can share."),
           ("Moisture testers", "Failed veneer and stucco readings need a builder who understands drainage planes. We rebuild to the standard you test against."),
           ("Realtors", "Fast, written numbers for negotiations, and a mason who shows up when the closing date is fixed."),
           ("Roofers", "Chimney masonry and counter-flashing that ties into your roof work properly, scheduled around your crew.")]
    cards = "".join(f'<div class="card rv"><h3>{esc(a)}</h3><p class="muted mb0">{esc(b)}</p></div>' for a, b in who)
    body = phero("For sweeps, inspectors and realtors", "We do not compete for your customers. Send us the masonry your reports turn up, and we will take care of it and of them.",
                 [("Home", "index.html"), ("Trade partners", "")], "assets/img/brick-raking.jpg")
    body += f"""
<section class="band light"><div class="wrap">
 <div class="head rv"><div><div class="joint left"><span>WHO WE WORK WITH</span></div><h2>Built to be referred</h2></div><p class="lede muted">Every referral gets a photo report you can see, a 48-hour estimate on pre-sale work, and the same mason from inspection to walkthrough.</p></div>
 <div class="g3">{cards}<div class="card rv" style="background:var(--char-3);color:var(--bone);border-color:var(--char-3)"><h3>Our promise</h3><p style="color:var(--muted-d)" class="mb0">48-hour written estimates for pre-sale repairs, photos of every finding, and we never upsell sweeping or roofing.</p></div></div>
</div></section>
<section class="band stone"><div class="wrap split">
 <div class="rv"><div class="joint left"><span>SEND A JOB</span></div><h2>Refer a property</h2><p class="muted">Tell us the address, the deadline and what the report flagged. We will contact the homeowner and keep you in the loop.</p></div>
 <div class="rv" style="background:var(--bone);color:var(--char-3);padding:28px;border-radius:6px">{inspection_form(partner=True)}</div>
</div></section>
"""
    return page("trade-partners.html", "Trade Partner Program for Chimney Sweeps, Home Inspectors & Realtors | Lomonaco Masonry",
                "Masonry referral partner for chimney sweeps, home inspectors, moisture testers, realtors and roofers in SE PA. 48-hour estimates for pre-sale repairs.",
                body, active="partners", schemas=[crumbs_schema([("Home", ""), ("Trade partners", "trade-partners.html")])])

def build_extras(paths):
    today = datetime.date.today().isoformat()
    urls = "".join(f'<url><loc>{C["site_url"]}/{"" if p == "index.html" else p}</loc><lastmod>{today}</lastmod></url>\n' for p in paths)
    open(os.path.join(HERE, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    open(os.path.join(HERE, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {C['site_url']}/sitemap.xml\n")
    svc = "\n".join(f"- [{s['name']}]({C['site_url']}/{s['slug']}.html): {s['card']}" for s in SERVICES)
    towns = ", ".join(t["name"] for t in TOWNS)
    prices = "\n".join(f"- {a}: {c} ({b})" for a, b, c in PRICE_TABLE)
    open(os.path.join(HERE, "llms.txt"), "w").write(f"""# {C['brand']}

> Restoration masonry contractor in Southeastern Pennsylvania: chimney restoration and rebuilds, brick and historic lime mortar repointing, and stone veneer installation and repair. The mason who prices a job works on it. Does not sweep chimneys or install liners.

Phone: {C['phone']} · Email: {C['email']} · PA HICPA Reg. #{C['hicpa']}
Service area: {towns}.

## Services
{svc}

## Typical 2026 prices (Southeastern PA)
{prices}
- Minimum job: $750. Financing on projects over $3,000.

## Key pages
- [Masonry cost guide]({C['site_url']}/masonry-cost-guide.html)
- [Free masonry inspection]({C['site_url']}/free-masonry-inspection.html)
- [Our craft and materials]({C['site_url']}/our-craft.html)
- [Service areas]({C['site_url']}/service-areas.html)
""")
    with open(os.path.join(HERE, "assets/img/favicon.svg"), "w") as f:
        f.write(mark(64).replace('class="mark" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ''))
    with open(os.path.join(HERE, "assets/img/logo.svg"), "w") as f:
        f.write(mark(240, light=True).replace('class="mark" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ''))

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "assets/img"), exist_ok=True)
    built = [build_home()]
    built += [build_service(s) for s in SERVICES]
    built += [build_cost(), build_craft(), build_inspection(), build_partners(), build_areas()]
    built += [build_town(t) for t in TOWNS]
    build_extras(built)
    print(f"Built {len(built)} pages.")
    for k, v in PLACEHOLDERS.items():
        if v in C[k]: print(f"  PLACEHOLDER still in use: {k} = {C[k]}")
    for k in ("booking_url", "form_endpoint", "google_profile"):
        if not C[k]: print(f"  Not set yet: {k}")
