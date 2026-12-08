#!/usr/bin/env python3
"""Builds the Lomonaco Masonry static site into this folder.

Run:  python3 build.py
Edit CONFIG below before launch; the build warns about every placeholder still in use.
All copy lives in this file so header, footer, schema and SEO stay consistent across pages.
Writing rule: short sentences, plain words, one idea per section. Prices live on the cost guide
(plus one small section on the home page and one line per service page).
"""
import html, json, os, re, datetime

HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ CONFIG
CONFIG = {
    "brand": "Lomonaco Masonry",
    "motto": "Made to be leaned on",
    "site_url": "https://www.lomonacomasonry.com",   # TODO: final domain
    "phone": "(267) 555-0142",                         # TODO: real business number
    "email": "hello@lomonacomasonry.com",              # TODO: real inbox
    "hicpa": "PA000000",                               # TODO: PA HICPA registration number (required on ads)
    "hours": "Mon–Fri 7am–6pm",                        # TODO: confirm
    "booking_url": "",    # TODO: Housecall Pro online-booking link; blank = use the site's inspection form
    "form_endpoint": "",  # TODO: form backend (Formspree, Housecall Pro webhook, etc.); blank = form asks people to call
    "google_profile": "", # TODO: Google Business Profile URL (adds sameAs)
}
PLACEHOLDERS = {"site_url": "lomonacomasonry.com", "phone": "555-", "email": "lomonacomasonry.com", "hicpa": "000000"}

C = CONFIG
TEL = "+1" + "".join(ch for ch in C["phone"] if ch.isdigit())
BOOK = C["booking_url"] or "free-masonry-inspection.html"
YEAR = datetime.date.today().year
esc = html.escape

# ------------------------------------------------------------------ BRAND MARKS
VOUS = [
    "M32 92L10 92A50 50 0 0 1 13.6 73.3L34 81.5A28 28 0 0 0 32 92Z",
    "M34.9 79.6L15.2 69.8A50 50 0 0 1 26.7 54.7L41.4 71.1A28 28 0 0 0 34.9 79.6Z",
    "M43 69.7L29.7 52.2A50 50 0 0 1 46.7 43.8L52.6 65A28 28 0 0 0 43 69.7Z",
    "M67.4 65L73.3 43.8A50 50 0 0 1 90.3 52.2L77 69.7A28 28 0 0 0 67.4 65Z",
    "M78.6 71.1L93.3 54.7A50 50 0 0 1 104.8 69.8L85.1 79.6A28 28 0 0 0 78.6 71.1Z",
    "M86 81.5L106.4 73.3A50 50 0 0 1 110 92L88 92A28 28 0 0 0 86 81.5Z",
]

def mark(size=44, light=False, cls="mark"):
    fg = "#2A2522" if light else "#F2EBDF"
    k = "#B4532F" if light else "#D9785A"
    gap = "#F2EBDF" if light else "#1A1817"
    paths = "".join(f'<path d="{d}" fill="{fg}"/>' for d in VOUS)
    h = round(size * 102 / 108, 1)
    return (f'<svg class="{cls}" width="{size}" height="{h}" viewBox="6 6 108 102" aria-hidden="true">{paths}'
            f'<rect x="8" y="96" width="50" height="10" rx="1.5" fill="{fg}"/><rect x="62" y="96" width="50" height="10" rx="1.5" fill="{fg}"/>'
            f'<path d="M49 38L71 38L65.3 64.5L60 73L54.7 64.5Z" fill="{k}" stroke="{gap}" stroke-width="3" stroke-linejoin="round" paint-order="stroke"/>'
            f'<rect x="57" y="30" width="6" height="7" rx="1" fill="{fg}"/><rect x="55" y="8" width="10" height="21" rx="5" fill="{fg}"/></svg>')

def wordmark(light=False):
    fg, acc = ("#1A1817", "#B4532F") if light else ("#F2EBDF", "#D9785A")
    return ('<svg class="word" viewBox="0 0 300 70" aria-hidden="true">'
            f'<text x="0" y="31" font-family="Cinzel, serif" font-weight="700" font-size="44" textLength="300" lengthAdjust="spacing" fill="{fg}">LOMONACO</text>'
            f'<rect x="0" y="56.8" width="33" height="2.2" fill="{acc}"/><rect x="267" y="56.8" width="33" height="2.2" fill="{acc}"/>'
            f'<text x="150" y="69.8" text-anchor="middle" font-family="Cinzel, serif" font-weight="600" font-size="34" textLength="210" lengthAdjust="spacing" fill="{acc}">MASONRY</text></svg>')

def lockup(light=False):
    return f'<a class="brand" href="index.html" aria-label="{esc(C["brand"])} home">{mark(46, light=light)}{wordmark(light)}</a>'

CHECK = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10.5l4 4 8-9" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PICK_ICONS = {
    "chimney": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M3 29h26M6 29V17l10-8 10 8v12"/><path d="M20 12V5h4v10"/><path d="M19 5h6"/></svg>',
    "brick": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="6" width="26" height="20" rx="1"/><path d="M3 12.7h26M3 19.3h26M12 6v6.7M22 6v6.7M7 12.7v6.6M17 12.7v6.6M27 12.7v6.6M12 19.3V26M22 19.3V26"/></svg>',
    "stone": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M4 7l9-2 4 6-5 6-8-2zM17 11l10-3 2 9-8 3zM12 17l9 3-2 8-11-1-3-8z"/></svg>',
    "steps": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M3 27h26V9h-7v6h-6v6h-6v6"/></svg>',
}
PICKS = [("chimney", "My chimney is leaking or crumbling", "chimney-restoration.html"),
         ("brick", "Mortar is falling out between bricks", "brick-repointing.html"),
         ("stone", "My stone failed a moisture test", "stone-veneer-repair.html"),
         ("steps", "My steps or walls are cracking", "steps-stoops-walls.html")]

# ------------------------------------------------------------------ PHOTOS
# Real, freely licensed stock photos from Wikimedia Commons until project photos arrive.
# Every file used is listed in PHOTOS with its credit; build_credits() turns that into photo-credits.html.
PHOTOS = {
    "hero":          ("A fieldstone farmhouse with red shutters in Bucks County, Pennsylvania", "Dyerstown Historic District, Bucks County PA", "Smallbones", "CC0 1.0", "https://commons.wikimedia.org/wiki/File:Dyerstown_HD_2_BucksCo_PA.jpg"),
    "chimney":       ("A mason on scaffolding fitting copper flashing around a rebuilt brick chimney", "Mason fitting copper flashing at a rebuilt brick chimney", "U.S. National Park Service", "Public domain", "https://commons.wikimedia.org/wiki/File:NPS_mason_installs_copper_flashing_between_the_reconstructed_brick_chimney_and_the_soon_to_be_installed_cedar_roof._(0648403b-6dc3-4235-9dfd-7e7bbf6e075c).jpg"),
    "repoint":       ("Red brick wall with worn joints being filled with fresh mortar", "Red brick wall with fresh mortar", "Shakko", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Red_brick_wall_with_rude_cement_(Moscow).JPG"),
    "lime":          ("An 18th-century fieldstone house with red trim in Fallsington, Pennsylvania", "School Master's House, Fallsington PA", "Smallbones", "CC0 1.0", "https://commons.wikimedia.org/wiki/File:School_Masters_House_Fallsington_PA.jpg"),
    "veneer":        ("A two-story stone house with black shutters in Lower Makefield, Pennsylvania", "1799 House, Lower Makefield Township PA", "Mr. Matté", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:1799_House,_Lower_Makefield_Township,_PA,_June_2025.jpg"),
    "veneer-repair": ("A mason repairing a long stone wall", "Stone wall repairs", "Sam Wilson", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Wall_repairs_in_Thomson_Bay.jpg"),
    "steps":         ("A curved stone retaining wall beside a garden path", "Stone retaining wall and path", "Larry D. Moore", "CC BY 4.0", "https://commons.wikimedia.org/wiki/File:Tyler_Texas_Rose_Garden_Stone_Patio_2019.jpg"),
    "craft":         ("Bricklayers laying a new brick wall on a house addition", "Bricklayers at work on a house addition", "BRICKSTACKER", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Brick_Veneer.jpg"),
    "craft2":        ("A mason setting a cut stone into a wall", "Masons setting stone", "Architect of the Capitol", "Public domain", "https://commons.wikimedia.org/wiki/File:Flickr_-_USCapitol_-_AOC_Masons.jpg"),
    "g_farm":        ("A stone farmhouse in the Spring Valley historic district, Bucks County", "Stone farmhouse, Spring Valley, Bucks County PA", "Smallbones", "CC0 1.0", "https://commons.wikimedia.org/wiki/File:Spring_Valley_HD_BucksCo_PA.jpg"),
    "g_joints":      ("Close-up of neat, freshly pointed mortar joints in red brick", "Freshly pointed brick joints", "Arend041", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Voegwerk_geknipt_1010129.jpg"),
    "g_steps":       ("A dry-laid stone wall in a garden", "Stone garden wall", "RL0919", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Stone_wall_at_Cheekwood_Garden.png"),
    "g_brick":       ("A Queen Anne brick house with front steps in Doylestown, Pennsylvania", "Clemans-Kirk House, Doylestown PA", "Bmzuckerman", "CC BY 4.0", "https://commons.wikimedia.org/wiki/File:Queen_Anne_-_Doylestown,_PA_-_Clemans-Kirk_House_(1).jpg"),
}
def img(key, cls="", eager=False, sizes=""):
    alt = PHOTOS[key][0]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="assets/img/{key}.jpg" srcset="assets/img/{key}-800.jpg 800w, assets/img/{key}.jpg 1600w" sizes="{sizes or "(max-width: 860px) 100vw, 50vw"}" alt="{esc(alt)}" {load}{f" class={cls}" if cls else ""}>'
GALLERY = ["g_farm", "g_joints", "g_brick", "g_steps", "lime", "veneer"]
IMG = {"chimney": "chimney", "repoint": "repoint", "lime": "lime", "veneer": "veneer", "veneer-repair": "veneer-repair", "steps": "steps"}

# ------------------------------------------------------------------ SERVICES
SERVICES = [
  {"slug": "chimney-restoration", "img": IMG["chimney"], "name": "Chimney Repair & Rebuilds", "nav": "Chimney repair",
   "navsub": "Crowns, loose brick, rebuilds",
   "title": "Chimney Repair & Rebuilds in Montgomery & Bucks County, PA | Lomonaco Masonry",
   "desc": "Chimney crown replacement, chimney repointing and rebuilds in Lansdale, Doylestown and across Montgomery and Bucks County, PA. Free inspection with photos.",
   "h1": "Chimney repair and rebuilds",
   "lede": "We fix cracked crowns, loose brick and worn mortar, so your chimney stops leaking and stands strong for decades.",
   "card": "Cracked crowns, crumbling mortar and loose brick, fixed for good.",
   "signs": ["Cracks in the concrete cap on top (the crown)", "Mortar between bricks that is crumbling or missing",
             "Brick faces flaking or popping off", "Water stains on a ceiling or in the attic near the chimney",
             "A chimney that leans or has loose brick near the top"],
   "steps": [("We take a close look", "We get up on the roof, take photos and show you what we found."),
             ("You pick an option", "Repair, restore or rebuild. Three written prices, and no pressure."),
             ("We build it right", "New crowns hang past the brick so water drips clear. Joints are packed solid."),
             ("We clean up", "Your roof and yard are protected, and we leave the site clean.")],
   "good": "We don't sweep chimneys or install liners. We work alongside your chimney sweep, so each part of the job gets a specialist.",
   "cost": ("A new chimney crown usually runs", "$1,800–$3,500"),
   "faqs": [("How much does it cost to rebuild a chimney?", "Most rebuilds from the roofline up land between $4,000 and $15,000, depending on height and access. The free inspection gets you a firm written price."),
            ("Can my chimney crown be repaired instead of replaced?", "Sometimes. Small cracks in a solid crown can be sealed. If the crown is breaking up or doesn't hang past the brick, replacing it is the only fix that stops the water."),
            ("Do you clean chimneys or install liners?", "No. We are masons. Your chimney sweep handles cleaning and liners, and we handle the brick and mortar.")]},
  {"slug": "brick-repointing", "img": IMG["repoint"], "name": "Brick & Stone Repointing", "nav": "Brick repointing",
   "navsub": "Replacing worn mortar joints",
   "title": "Brick Repointing & Tuckpointing in Montgomery County, PA | Lomonaco Masonry",
   "desc": "Brick and stone repointing (tuckpointing) for homes in Montgomery, Bucks, Berks and Lehigh counties. Mortar matched to your wall. Free inspection.",
   "h1": "Brick and stone repointing",
   "lede": "Repointing replaces the worn-out mortar between your bricks before water gets in and damages the wall.",
   "card": "Worn mortar replaced and matched, so the wall stays strong and dry.",
   "signs": ["Gaps or holes between bricks", "Mortar that turns to sand when you scratch it",
             "Cracks running through the joints", "Damp spots or white powder on inside walls"],
   "steps": [("Remove the old mortar", "We take it out by hand to the right depth, without chipping the brick."),
             ("Match the new mortar", "Color, texture and strength matched to your wall, with a test patch first."),
             ("Fill in layers", "Deep joints are packed in layers so they cure solid, with no gaps."),
             ("Finish and protect", "Joints are shaped to match, then kept damp so they cure properly.")],
   "good": "Mortar is meant to wear out before the brick does. Replacing it on time protects the brick, which is much harder to replace.",
   "cost": ("Brick repointing usually runs", "$10–$18 per sq ft"),
   "faqs": [("What's the difference between repointing and tuckpointing?", "People use the words for the same job: replacing worn mortar. Strictly, tuckpointing is a decorative finish. Most homes asking for tuckpointing need repointing."),
            ("How long does repointing last?", "Done right, decades. Good mortar on old brick often goes 30 years or more."),
            ("Can you match my mortar color?", "Yes. We mix test batches and let them dry on your wall before we start, because wet mortar always looks darker.")]},
  {"slug": "historic-lime-repointing", "img": IMG["lime"], "name": "Lime Mortar for Older Homes", "nav": "Lime mortar (older homes)",
   "navsub": "For homes built before 1940",
   "title": "Lime Mortar Repointing for Older Homes in SE PA | Lomonaco Masonry",
   "desc": "Lime mortar repointing for pre-1940 brick and fieldstone homes in Bucks, Montgomery, Berks and Lehigh counties. The right mortar protects old brick.",
   "h1": "Lime mortar for older homes",
   "lede": "If your home was built before about 1940, its brick is softer than today's. It needs soft lime mortar, not hard cement.",
   "card": "Soft, breathable mortar for brick and fieldstone homes built before 1940.",
   "signs_title": "Is this right for my home?",
   "signs": ["It was built before about 1940", "The brick is soft or a little uneven", "It has fieldstone walls or a stone foundation",
             "Brick is cracking next to newer, gray patch jobs"],
   "steps": [("Test the old mortar", "We check what your wall was built with and how soft the brick is."),
             ("Match it", "We mix lime mortar to match, and try it on a test patch first."),
             ("Work by hand", "Joints are cleaned out by hand so the soft brick edges stay crisp."),
             ("Cure it slowly", "Lime cures slowly. We shade and mist it, and never lay it in a frost.")],
   "good": "Hard cement on old brick traps moisture, so the brick cracks instead of the mortar. Soft lime lets the wall breathe, which is how these homes were built to last. The National Park Service recommends the same approach.",
   "cost": ("Lime repointing usually runs", "$18–$30 per sq ft"),
   "faqs": [("How do I know if my house needs lime mortar?", "If it was built before about 1930 to 1940, or it's fieldstone, it was almost certainly built with lime. We check during the free inspection."),
            ("Isn't lime weaker than cement?", "It's softer on purpose. The mortar should wear before the brick does. Old brick can't be replaced with a perfect match, but mortar can always be redone."),
            ("Can you fix old repairs done with cement?", "Often, yes. We carefully cut out the hard mortar and replace it with lime. It's slower work, and we check the brick first.")]},
  {"slug": "stone-veneer", "img": IMG["veneer"], "name": "Stone Veneer", "nav": "Stone veneer",
   "navsub": "Natural and manufactured stone",
   "title": "Stone Veneer Installation in Bucks & Montgomery County, PA | Lomonaco Masonry",
   "desc": "Natural and manufactured stone veneer installed with proper drainage and flashing so your walls stay dry. Serving Doylestown, Collegeville and SE PA.",
   "h1": "Stone veneer, built to stay dry",
   "lede": "Stone veneer looks great when it's done right. The secret is what's behind it: layers that let water drain out instead of soaking into your walls.",
   "card": "Natural and manufactured stone, with the hidden layers that keep walls dry.",
   "signs_title": "What we install",
   "signs": ["Natural stone and manufactured stone", "House fronts, foundations and accent walls",
             "Fireplaces and indoor walls", "Matching stone for additions"],
   "steps": [("Protect the wall", "Two layers of weather barrier go on first, overlapped so water runs down and out."),
             ("Give water a way out", "A drainage layer behind the stone, and a weep strip at the bottom, kept above the ground."),
             ("Seal the trouble spots", "Metal flashing where roofs meet walls and above windows and doors."),
             ("Set every stone", "Each stone is fully bedded in mortar, with joints that suit the style.")],
   "good": "We photograph every hidden layer before it's covered, so you have proof of what's inside your wall.",
   "cost": ("Stone veneer usually runs", "$22–$40 per sq ft installed"),
   "faqs": [("Is stone veneer a moisture problem?", "Only when it's installed without drainage and flashing. Built correctly, it performs well. Many problems in our area come from shortcuts behind the stone."),
            ("Can stone go over my siding?", "No. Siding has to come off so we can check the wall and build the layers underneath properly."),
            ("Do you do indoor stone and fireplaces?", "Yes. Indoor work is a good winter project and is often easier to schedule.")]},
  {"slug": "stone-veneer-repair", "img": IMG["veneer-repair"], "name": "Stone Veneer Repair", "nav": "Stone veneer repair",
   "navsub": "After a failed moisture test",
   "title": "Stone Veneer Repair After Failed Moisture Tests, SE PA | Lomonaco Masonry",
   "desc": "Stone veneer repair after a failed moisture test: wet wall repair, new drainage and flashing, stone re-set. Bucks, Montgomery, Berks and Lehigh counties.",
   "h1": "Stone veneer repair",
   "lede": "Failed a moisture test? Water is likely trapped behind the stone. We open the wall, fix the damage and rebuild it so it stays dry.",
   "card": "Failed a moisture test? We find the cause, fix it and rebuild it right.",
   "signs": ["A failed moisture test on a home inspection", "Stains or streaks below windows or rooflines",
             "Soft or rotting wood near the stone", "Stone that runs right down to the ground or patio"],
   "steps": [("Read the test", "We start from your moisture report and map where the wet areas are."),
             ("Open the wall", "We remove the stone where it's needed and look at the wall behind it."),
             ("Fix the damage", "Wet wood is replaced. If we find anything bigger, we stop and show you first."),
             ("Rebuild it right", "New barrier, drainage and flashing, then the stone goes back on.")],
   "good": "Selling or buying a home? We can usually get you a written price within 48 hours of the inspection.",
   "cost": ("Veneer repair usually runs", "$35–$60 per sq ft"),
   "faqs": [("Do you have to remove all the stone?", "Not always. If the water is coming in at one spot, like under a roofline, we can often repair just that area."),
            ("Can you reuse my stone?", "Natural stone usually, yes. Manufactured stone tends to break when removed, so we match new stone."),
            ("How fast can you price it before a sale?", "We aim for a written price within 48 hours.")]},
  {"slug": "steps-stoops-walls", "img": IMG["steps"], "name": "Steps, Stoops & Walls", "nav": "Steps & walls",
   "navsub": "Front steps, stoops, garden walls",
   "title": "Brick & Stone Steps, Stoops and Walls in Montgomery County, PA | Lomonaco Masonry",
   "desc": "Brick and stone step repair and rebuilds, stoops and garden walls in Montgomery and Bucks County, PA. Built on solid footings to last.",
   "h1": "Steps, stoops and garden walls",
   "lede": "We rebuild front steps, stoops and garden walls on solid footings, sloped so water runs off instead of freezing and cracking them.",
   "card": "Front steps, stoops and garden walls rebuilt on solid footings.",
   "signs": ["Loose or wobbly brick on your steps", "Steps pulling away from the house", "Cracks that get worse every winter", "A garden wall that's leaning"],
   "steps": [("Find the cause", "Usually it's water or a weak base. We fix that, not just the surface."),
             ("Build a solid base", "A proper footing so the steps don't settle again."),
             ("Lay and slope", "Treads tilt slightly forward so water runs off."),
             ("Match your home", "Brick or stone chosen to match the house.")],
   "good": "Small jobs like these are often the quickest to get on the schedule.",
   "cost": ("Step rebuilds usually run", "$500–$1,000 per step"),
   "faqs": [("Can you match the brick on my house?", "Usually, yes. We find matching new brick or reuse good brick from the old steps."),
            ("Do you build big retaining walls or patios?", "We build smaller garden and retaining walls. For big walls and patios, we can recommend a hardscaper we trust."),
            ("Is there a minimum job size?", "Yes, $750.")]},
]
SVC = {s["slug"]: s for s in SERVICES}

# ------------------------------------------------------------------ TOWNS
TOWNS = [
  {"slug": "masonry-contractor-lansdale-pa", "name": "Lansdale", "county": "Montgomery County",
   "nearby": ["North Wales", "Hatfield", "Kulpsville"], "work": ["chimney-restoration", "brick-repointing", "steps-stoops-walls"],
   "intro": "Lansdale's brick twins, rowhomes and Victorians are a century old or more. Chimneys and worn mortar are the most common things we fix here.",
   "note": "Many twins and rowhomes share a chimney. If yours needs work, we're happy to talk with both owners and price it as one job."},
  {"slug": "masonry-contractor-north-wales-pa", "name": "North Wales", "county": "Montgomery County",
   "nearby": ["Lansdale", "Gwynedd", "Montgomeryville"], "work": ["brick-repointing", "steps-stoops-walls", "chimney-restoration"],
   "intro": "North Wales is a small Victorian borough where brick homes sit close to the street, so front steps, stoops and chimneys are on show.",
   "note": "Many older homes here were built with lime mortar. We check before repointing so the repair suits the brick."},
  {"slug": "masonry-contractor-ambler-pa", "name": "Ambler", "county": "Montgomery County",
   "nearby": ["Fort Washington", "Blue Bell", "Maple Glen"], "work": ["historic-lime-repointing", "chimney-restoration", "stone-veneer-repair"],
   "intro": "Ambler mixes historic brick and stone homes with newer houses finished in stone veneer. We work on both.",
   "note": "For older stone homes, matching the original mortar is what makes a repair disappear."},
  {"slug": "masonry-contractor-souderton-pa", "name": "Souderton", "county": "Montgomery County",
   "nearby": ["Telford", "Harleysville", "Franconia"], "work": ["chimney-restoration", "historic-lime-repointing", "brick-repointing"],
   "intro": "Souderton's brick homes and the stone farmhouses around it keep us busy with chimneys, repointing and fieldstone repairs.",
   "note": "Fieldstone farmhouses out toward Franconia are repointed in lime, with the joints matched to the original look."},
  {"slug": "masonry-contractor-telford-pa", "name": "Telford", "county": "Montgomery & Bucks County",
   "nearby": ["Souderton", "Sellersville", "Perkasie"], "work": ["chimney-restoration", "stone-veneer", "stone-veneer-repair"],
   "intro": "Telford sits on the Montgomery-Bucks line, with an older brick center and newer neighborhoods around it.",
   "note": "Selling in Telford and the inspection flagged your chimney or stone? We can usually get you a written price within 48 hours."},
  {"slug": "masonry-contractor-perkasie-pa", "name": "Perkasie", "county": "Bucks County",
   "nearby": ["Sellersville", "Telford", "Dublin"], "work": ["brick-repointing", "historic-lime-repointing", "chimney-restoration"],
   "intro": "Perkasie's historic brick borough and the stone homes in the hills around it are the kind of masonry that rewards careful work.",
   "note": "We test mortar color on your wall before the full job, so the repair blends in."},
  {"slug": "masonry-contractor-doylestown-pa", "name": "Doylestown", "county": "Bucks County",
   "nearby": ["Buckingham", "Chalfont", "Furlong"], "work": ["historic-lime-repointing", "stone-veneer", "chimney-restoration"],
   "intro": "Doylestown and the farmland around it have some of the finest old stone and brick in the region. It deserves the right materials.",
   "note": "If your home is in the historic district, we're glad to help with any paperwork your project needs."},
  {"slug": "masonry-contractor-collegeville-pa", "name": "Collegeville", "county": "Montgomery County",
   "nearby": ["Trappe", "Skippack", "Limerick"], "work": ["stone-veneer-repair", "historic-lime-repointing", "stone-veneer"],
   "intro": "Around Collegeville, old stone farmhouses sit next to newer homes with stone veneer, so we do both kinds of work here.",
   "note": "On newer homes with stone, check the bottom of the walls and where roofs meet the siding. That's where trapped water usually starts."},
  {"slug": "masonry-contractor-berks-county-pa", "name": "Berks County", "county": "Boyertown, Exeter, Wyomissing", "hub": True,
   "nearby": ["Boyertown", "Exeter", "Wyomissing"], "work": ["historic-lime-repointing", "brick-repointing", "chimney-restoration"],
   "intro": "More than a quarter of homes in Berks County were built before 1940. That's a lot of soft brick and fieldstone that needs lime, not cement.",
   "note": "In Berks we take on larger repointing and chimney projects."},
  {"slug": "masonry-contractor-lehigh-valley-pa", "name": "Lehigh Valley", "county": "Emmaus, Macungie, west Allentown", "hub": True,
   "nearby": ["Emmaus", "Macungie", "West Allentown"], "work": ["brick-repointing", "chimney-restoration", "historic-lime-repointing"],
   "intro": "About one in four homes in Lehigh County was built before 1940, from Emmaus' brick streets to west Allentown's twins.",
   "note": "In the Lehigh Valley we take on larger repointing and chimney projects."},
]

HOME_FAQ = [
  ("Do you clean chimneys?", "No. We're masons. Your chimney sweep cleans and inspects the inside. We repair the brick, mortar and crown."),
  ("My house is old. Does that change anything?", "Yes. Homes built before about 1940 usually need soft lime mortar. Hard modern mortar can crack old brick. We check this at every inspection."),
  ("What happens at the free inspection?", "We look at your chimney, brick, stone and mortar, take photos, and send you three written options with prices. No pressure."),
  ("What areas do you serve?", "Central and north Montgomery County and central Bucks County, plus larger jobs in Berks County and the Lehigh Valley."),
]

PRICE_TABLE = [
  ("Chimney crown replacement", "$1,800–$3,500"),
  ("Chimney repointing", "$15–$30 per sq ft"),
  ("Chimney rebuild (roofline up)", "$175–$275 per foot"),
  ("Brick repointing", "$10–$18 per sq ft"),
  ("Lime repointing (older homes)", "$18–$30 per sq ft"),
  ("Stone foundation repointing", "$5,000–$12,000"),
  ("Stone veneer, new", "$22–$40 per sq ft"),
  ("Stone veneer repair", "$35–$60 per sq ft"),
  ("Brick or stone steps", "$500–$1,000 per step"),
]
HOME_PRICES = [PRICE_TABLE[0], PRICE_TABLE[3], PRICE_TABLE[8]]

MATERIALS = [
  ("Lime mortar", "linear-gradient(135deg,#E9E2D3,#CFC5B1)", "Soft and breathable, for older brick and stone. It wears so your brick doesn't."),
  ("Matched mortar", "linear-gradient(135deg,#D8B98A,#B8955F)", "Mixed for your wall's color and strength. Never one bag for every job."),
  ("Real brick and stone", "linear-gradient(135deg,#A4482E,#6E2A1A)", "Matched to your home, and reused from the same wall when we can."),
  ("Metal flashing", "linear-gradient(135deg,#B87333,#7A4A22)", "Tucked into the joints where roofs meet walls, so water stays out."),
]

VALUES = [
  ("Build the footing first", "Every job starts with what you can't see: the base, the cause, the hidden layers."),
  ("Stay plumb", "Straight lines and straight answers. If something doesn't need doing, we say so."),
  ("Be the mortar", "We hold things together: your home, your schedule, your trust."),
  ("Let it cure", "Good masonry isn't rushed. We give mortar the time and care it needs."),
  ("Sign every wall", "We put our name on our work, and we're proud to come back and see it."),
  ("Made to be leaned on", "Our work, and our word, should hold up for generations."),
]

STEPS3 = [("We look", "A free inspection. We check your chimney, brick and stone, and take photos."),
          ("You choose", "Three written options: repair, restore or rebuild. You pick what's right."),
          ("We build", "The mason who priced your job does your job, and leaves it clean.")]

# ------------------------------------------------------------------ LAYOUT
def nav(active=""):
    def cur(p): return ' aria-current="page"' if p == active else ""
    svc_links = "".join(f'<a href="{s["slug"]}.html"{cur(s["slug"])}>{esc(s["nav"])}<small>{esc(s["navsub"])}</small></a>' for s in SERVICES)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="hdr">
 <div class="topbar"><div class="hdr-in"><span class="motto">{esc(C['motto'])}</span><span class="tb-r"><span class="tb-area">Montgomery · Bucks · Berks · Lehigh</span><a href="tel:{TEL}">{esc(C['phone'])}</a></span></div></div>
 <div class="mainbar"><div class="hdr-in">
  {lockup(light=True)}
  <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  <nav class="nav" id="nav" aria-label="Main">
   <div class="dd"><button class="navbtn" aria-expanded="false">Services <svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>
    <div class="dd-menu">{svc_links}</div></div>
   <a href="our-craft.html"{cur("our-craft")}>Our craft</a>
   <a href="masonry-cost-guide.html"{cur("cost")}>Cost guide</a>
   <a href="service-areas.html"{cur("areas")}>Service areas</a>
   <a href="trade-partners.html"{cur("partners")}>For the trades</a>
   <a class="btn btn-primary nav-cta" href="{BOOK}">Free inspection</a>
  </nav>
 </div></div>
 <div class="course" aria-hidden="true"></div>
</header>"""

def footer():
    svc = "".join(f'<li><a href="{s["slug"]}.html">{esc(s["nav"])}</a></li>' for s in SERVICES)
    towns = "".join(f'<li><a href="{t["slug"]}.html">{esc(t["name"])}</a></li>' for t in TOWNS)
    return f"""<footer class="ftr">
 <div class="course" aria-hidden="true"></div>
 <div class="wrap">
  <div class="ftr-top">{lockup()}<p class="ftr-motto">{esc(C['motto'])}.</p><a class="btn btn-primary" href="{BOOK}">Free inspection</a></div>
  <div class="ftr-grid">
   <div><h4>Contact</h4><ul>
    <li><a href="tel:{TEL}">{esc(C['phone'])}</a></li><li><a href="mailto:{esc(C['email'])}">{esc(C['email'])}</a></li>
    <li class="plain">{esc(C['hours'])}</li><li class="plain">PA HICPA #{esc(C['hicpa'])}</li></ul></div>
   <div><h4>Services</h4><ul>{svc}</ul></div>
   <div><h4>Service areas</h4><ul class="cols">{towns}</ul></div>
   <div><h4>Company</h4><ul>
    <li><a href="our-craft.html">Our craft</a></li><li><a href="masonry-cost-guide.html">Cost guide</a></li>
    <li><a href="free-masonry-inspection.html">Free inspection</a></li><li><a href="trade-partners.html">For the trades</a></li></ul></div>
  </div>
  <div class="ftr-base"><span>© <span id="yr">{YEAR}</span> {esc(C['brand'])}</span><span>Family owned · Registered under PA HICPA · Insured · <a href="photo-credits.html">Photo credits</a></span></div>
 </div>
</footer>
<div class="callbar"><a class="btn btn-ghost" href="tel:{TEL}">Call us</a><a class="btn btn-primary" href="{BOOK}">Free inspection</a></div>"""

def business_schema():
    areas = [{"@type": "City", "name": f"{t['name']}, PA"} for t in TOWNS if not t.get("hub")]
    areas += [{"@type": "AdministrativeArea", "name": n} for n in ("Montgomery County, PA", "Bucks County, PA", "Berks County, PA", "Lehigh County, PA")]
    d = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": C["site_url"] + "/#business",
         "name": C["brand"], "slogan": C["motto"], "url": C["site_url"] + "/", "telephone": TEL, "email": C["email"],
         "image": C["site_url"] + "/assets/img/og.jpg", "logo": C["site_url"] + "/assets/img/logo.svg",
         "description": "Family-owned restoration masonry: chimney repair and rebuilds, brick and lime mortar repointing, and stone veneer installation and repair in Southeastern Pennsylvania.",
         "address": {"@type": "PostalAddress", "addressRegion": "PA", "addressCountry": "US", "addressLocality": "Montgomery County"},
         "areaServed": areas, "priceRange": "$$$",
         "knowsAbout": ["Brick repointing", "Tuckpointing", "Lime mortar", "Chimney crown replacement", "Chimney rebuild", "Stone veneer", "Stone veneer repair", "Fieldstone masonry"],
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Masonry services", "itemListElement": [
             {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f'{C["site_url"]}/{s["slug"]}.html'}} for s in SERVICES]}}
    if C["google_profile"]: d["sameAs"] = [C["google_profile"]]
    return d

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]}

def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": f'{C["site_url"]}/{u}'} for i, (n, u) in enumerate(items)]}

def page(path, title, desc, body, active="", schemas=(), preload=""):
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
<meta property="og:url" content="{canon}"><meta property="og:image" content="{C['site_url']}/assets/img/og.jpg">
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

# ------------------------------------------------------------------ BLOCKS
def section_head(label, title, lede="", center=False):
    l = f'<p class="lede muted">{esc(lede)}</p>' if lede else ""
    return f'<div class="shead rv{" center" if center else ""}"><p class="label">{esc(label)}</p><h2>{esc(title)}</h2>{l}</div>'

def faq_block(faqs, title="Common questions", dark=False):
    items = "".join(f'<details><summary>{esc(q)}</summary><div class="a">{a}</div></details>' for q, a in faqs)
    return f"""<section class="band {'stone' if dark else 'light'}"><div class="wrap narrow">
 {section_head("Questions", title)}<div class="faq rv">{items}</div></div></section>"""

def cta(title="Book a free masonry inspection", lede="We'll take a look, take photos and give you three written options. No cost, no pressure."):
    return f"""<section class="band keycta"><div class="wrap rv">
 <h2>{esc(title)}</h2><p class="lede">{esc(lede)}</p>
 <div class="btns"><a class="btn btn-primary" href="{BOOK}">Book your free inspection</a><a class="btn btn-ghost" href="tel:{TEL}">Call {esc(C['phone'])}</a></div>
</div></section>"""

def service_cards(slugs=None):
    return "".join(f"""<a class="svc rv" href="{s['slug']}.html"><div class="svc-img">{img(s['img'], sizes="(max-width: 620px) 100vw, (max-width: 960px) 50vw, 400px")}</div>
 <div class="svc-body"><h3>{esc(s['name'])}</h3><p>{esc(s['card'])}</p><span class="more">Learn more <span class="arrow">→</span></span></div></a>"""
        for s in [SVC[x] for x in (slugs or [x["slug"] for x in SERVICES])])

def steps3():
    return "".join(f'<div class="step3 rv"><span class="num">{i}</span><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for i, (h, p) in enumerate(STEPS3, 1))

def materials():
    return "".join(f'<div class="mat rv"><div class="swatch" style="background:{bg}"></div><div><h3>{esc(n)}</h3><p>{esc(t)}</p></div></div>' for n, bg, t in MATERIALS)

def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{CHECK}<span>{esc(i)}</span></li>" for i in items) + "</ul>"

def phero(h1, lede, crumbs, photo, buttons=True):
    cr = '<span aria-hidden="true">/</span>'.join(f'<a href="{u}">{esc(n)}</a>' if u else f'<span>{esc(n)}</span>' for n, u in crumbs)
    b = f'<div class="btns"><a class="btn btn-primary" href="{BOOK}">Free inspection</a><a class="btn btn-ghost" href="tel:{TEL}">Call {esc(C["phone"])}</a></div>' if buttons else ""
    return f"""<section class="phero"><div class="wrap phero-grid">
 <div><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav><h1>{h1}</h1><p class="lede">{esc(lede)}</p>{b}</div>
 <div class="phero-img">{img(photo, eager=True)}</div></div></section>"""

def inspection_form(partner=False):
    opts = "".join(f'<label><input type="checkbox" name="service" value="{esc(s["nav"])}"> {esc(s["nav"])}</label>' for s in SERVICES)
    who = ('<div><label for="f-role">You are a</label><select id="f-role" name="role" required><option value="">Choose one</option>'
           '<option>Chimney sweep</option><option>Home inspector</option><option>Moisture tester</option><option>Realtor</option><option>Roofer</option><option>Other</option></select></div>'
           if partner else '<div><label for="f-town">Town</label><input id="f-town" name="town" autocomplete="address-level2" placeholder="e.g. Lansdale" required></div>')
    return f"""<form class="form" data-endpoint="{esc(C['form_endpoint'])}" data-phone="{esc(C['phone'])}" novalidate>
 <div><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
 <div><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
 <div><label for="f-email">Email (optional)</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
 {who}
 <div class="full"><label>What needs a look?</label><div class="opts">{opts}</div></div>
 <div class="full"><label for="f-msg">{'Address and deadline' if partner else 'What are you seeing? (optional)'}</label><textarea id="f-msg" name="message" placeholder="{'Address, closing date, what the report flagged' if partner else 'Cracked chimney cap, leak in the attic, loose step…'}"></textarea></div>
 <div class="full"><button class="btn btn-primary" type="submit">{'Send the job' if partner else 'Request my free inspection'}</button>
 <p class="form-note">We reply within one business day.</p></div>
 <div class="form-status" role="status" aria-live="polite"></div>
</form>"""

# ------------------------------------------------------------------ PAGES
def build_home():
    towns = "".join(f'<a class="chip" href="{t["slug"]}.html">{esc(t["name"])}</a>' for t in TOWNS)
    prices = "".join(f'<li><span>{esc(a)}</span><b>{esc(b)}</b></li>' for a, b in HOME_PRICES)
    picks = "".join(f'<a class="pick" href="{u}"><span class="ic">{PICK_ICONS[i]}</span><span class="t">{esc(t)}</span><span class="arrow" aria-hidden="true">→</span></a>' for i, t, u in PICKS)
    gal_keys = [k for k in GALLERY if os.path.exists(os.path.join(HERE, f"assets/img/{k}.jpg"))]
    gal_html = "".join(f'<figure>{img(k, sizes="400px")}<figcaption>{esc(PHOTOS[k][1])}</figcaption></figure>' for k in gal_keys)
    trust = "".join(f"<li>{CHECK}{esc(t)}</li>" for t in ("Free inspection with photos", "Firm written price", "Family owned &amp; insured"))
    trust = trust.replace("&amp;amp;", "&amp;")
    body = f"""
<section class="hero" aria-label="Introduction">
 <div class="wrap">
  <div class="hero-grid">
   <div class="hero-copy">
    <p class="kicker">Family-owned masonry · Montgomery &amp; Bucks County, PA</p>
    <h1>Chimney, brick &amp; stone repair <em>made to be leaned on.</em></h1>
    <p class="lede">We fix chimneys, repoint brick and repair stone on Southeastern Pennsylvania homes. The mason who looks at your house is the mason who does the work.</p>
    <div class="btns"><a class="btn btn-primary" href="{BOOK}">Get a free inspection</a><a class="btn btn-ghost" href="tel:{TEL}">Call {esc(C['phone'])}</a></div>
    <ul class="trust">{trust}</ul>
   </div>
   <div class="hero-photo">{img("hero", eager=True)}
    <div class="badge">{mark(38, light=True)}<div><b>Free inspection</b><span>Photos and three written options</span></div></div></div>
  </div>
  <div class="picker"><p class="picker-q">What needs fixing?</p><div class="picks">{picks}</div></div>
 </div>
</section>

<section class="band" id="services">
 <div class="wrap">{section_head("What we do", "Our services", "Chimneys, mortar and stone. The work that takes real skill.")}
  <div class="g3">{service_cards()}</div></div>
</section>

<section class="band light">
 <div class="wrap">{section_head("How it works", "Simple from start to finish", center=True)}
  <div class="g3 steps">{steps3()}</div></div>
</section>

<section class="band">
 <div class="wrap split mid">
  <div class="rv mat-photo">{img("craft")}</div>
  <div class="rv">{section_head("Quality materials", "What goes into the wall matters", "A family name is on every wall, so we use the right materials for your house and take our time.")}
   <div class="mats">{materials()}</div>
   <a class="textlink" href="our-craft.html" style="margin-top:12px">How we work <span class="arrow">→</span></a></div>
 </div>
</section>

<section class="band light">
 <div class="wrap">
  <div class="gal-head rv"><div><p class="label">Homes we care for</p><h2>Built to last. Worth keeping.</h2></div>
   <div class="gal-nav" data-gal="gal"><button class="prev" aria-label="Previous">←</button><button class="next" aria-label="Next">→</button></div></div>
  <div class="gal rv" id="gal" tabindex="0" aria-label="Photos of local brick and stone homes">{gal_html}</div>
 </div>
</section>

<section class="band tight">
 <div class="wrap costmini rv">
  <div><p class="label">Cost guide</p><h2>What does masonry cost?</h2><p class="muted">A few typical prices in our area. Every inspection comes with a firm written price.</p>
   <a class="textlink" href="masonry-cost-guide.html">See the full cost guide <span class="arrow">→</span></a></div>
  <ul class="pricelist">{prices}</ul>
 </div>
</section>

<section class="band light tight">
 <div class="wrap center rv"><p class="label">Where we work</p><h2>Close to home</h2>
  <p class="lede muted" style="margin:0 auto 28px">We stay within about 40 minutes of our shop, so we spend the day on your wall, not in traffic.</p>
  <div class="chips">{towns}</div></div>
</section>

{faq_block(HOME_FAQ, dark=True)}
{cta()}
"""
    return page("index.html", "Lomonaco Masonry | Chimney Repair, Brick Repointing & Stone Work in Montgomery & Bucks County, PA",
                "Family-owned masonry in Southeastern PA: chimney repair and rebuilds, brick and lime mortar repointing, and stone veneer done right. Free inspection.",
                body, schemas=[business_schema(), faq_schema(HOME_FAQ)],
                preload='<link rel="preload" as="image" href="assets/img/hero.jpg" imagesrcset="assets/img/hero-800.jpg 800w, assets/img/hero.jpg 1600w" imagesizes="(max-width: 860px) 100vw, 50vw">\n')

def build_service(s):
    steps = "".join(f'<div class="step4 rv"><span class="num">{i}</span><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for i, (h, p) in enumerate(s["steps"], 1))
    rel = [x["slug"] for x in SERVICES if x["slug"] != s["slug"]][:3]
    body = phero(esc(s["h1"]), s["lede"], [("Home", "index.html"), (s["nav"], "")], s["img"])
    body += f"""
<section class="band light"><div class="wrap split even">
 <div class="rv"><p class="label">{'Good to know' if s.get('signs_title') else 'Signs to look for'}</p><h2>{esc(s.get('signs_title', 'Do you need this?'))}</h2></div>
 <div class="rv">{checks(s['signs'])}</div>
</div></section>
<section class="band"><div class="wrap">{section_head("Our process", "How we do it")}<div class="g4">{steps}</div></div></section>
<section class="band light tight"><div class="wrap split even">
 <div class="rv"><p class="label">Worth knowing</p><p class="big">{esc(s['good'])}</p></div>
 <div class="rv pricecard"><span>{esc(s['cost'][0])}</span><b>{esc(s['cost'][1])}</b><a class="textlink" href="masonry-cost-guide.html">See the cost guide <span class="arrow">→</span></a></div>
</div></section>
{faq_block(s['faqs'], dark=True)}
<section class="band light"><div class="wrap">{section_head("More services", "Other work we do")}<div class="g3">{service_cards(rel)}</div></div></section>
{cta()}
"""
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"],
              "provider": {"@id": C["site_url"] + "/#business"}, "url": f'{C["site_url"]}/{s["slug"]}.html', "description": s["desc"],
              "areaServed": [f"{t['name']}, PA" for t in TOWNS if not t.get("hub")] + ["Berks County, PA", "Lehigh County, PA"]}
    return page(f'{s["slug"]}.html', s["title"], s["desc"], body, active=s["slug"],
                schemas=[svc_ld, faq_schema(s["faqs"]), crumbs_schema([("Home", ""), (s["name"], s["slug"] + ".html")])])

def build_town(t):
    hub = t.get("hub")
    place = t["name"] if hub else f'{t["name"]}, PA'
    work = [SVC[w] for w in t["work"]]
    near = ", ".join(t["nearby"])
    faqs = [(f"Do you work in {t['name']}?", f"Yes. We work in {t['name']} and nearby {near}."),
            ("How soon can you come out?", "Usually within a week. Faster if a home sale is waiting on it."),
            ("What will it cost?", 'Every job is different. The inspection is free and comes with a firm written price. Our <a href="masonry-cost-guide.html">cost guide</a> shows typical ranges.')]
    others = "".join(f'<a class="chip" href="{x["slug"]}.html">{esc(x["name"])}</a>' for x in TOWNS if x["slug"] != t["slug"])
    body = phero(f"Masonry in {esc(t['name'])}", f"Chimney repair, repointing and stone work for homes in {t['name']} and nearby {near}.",
                 [("Home", "index.html"), ("Service areas", "service-areas.html"), (t["name"], "")], work[0]["img"])
    body += f"""
<section class="band light"><div class="wrap split even">
 <div class="rv"><p class="label">{esc(t['county'])}</p><h2>Homes in {esc(t['name'])}</h2></div>
 <div class="rv"><p class="lede">{esc(t['intro'])}</p><p class="muted">{esc(t['note'])}</p></div>
</div></section>
<section class="band"><div class="wrap">{section_head("Most requested", f"What we do most in {t['name']}")}<div class="g3">{service_cards(t['work'])}</div></div></section>
{faq_block(faqs)}
<section class="band tight"><div class="wrap center rv"><p class="label">Nearby</p><h2>Other areas we serve</h2><div class="chips">{others}</div></div></section>
{cta(title=f"Free inspection in {t['name']}")}
"""
    return page(f'{t["slug"]}.html', f"Masonry Contractor in {place} | Chimney, Repointing & Stone | Lomonaco Masonry",
                f"Family-owned masonry in {place}: chimney repair, brick and lime repointing, stone veneer and steps. Free inspection with photos.",
                body, active="areas", schemas=[faq_schema(faqs), crumbs_schema([("Home", ""), ("Service areas", "service-areas.html"), (t["name"], t["slug"] + ".html")])])

def build_areas():
    a = "".join(f'<a class="chip" href="{t["slug"]}.html">{esc(t["name"])}</a>' for t in TOWNS if not t.get("hub"))
    b = "".join(f'<a class="chip" href="{t["slug"]}.html">{esc(t["name"])} <small>{esc(t["county"])}</small></a>' for t in TOWNS if t.get("hub"))
    body = phero("Where we work", "Montgomery and Bucks County every week, and larger projects in Berks County and the Lehigh Valley.",
                 [("Home", "index.html"), ("Service areas", "")], "veneer", buttons=False)
    body += f"""
<section class="band light"><div class="wrap narrow center">
 <div class="rv"><p class="label">Every week</p><h2>Montgomery &amp; Bucks County</h2><div class="chips">{a}</div></div>
 <div class="rv" style="margin-top:64px"><p class="label">Larger projects</p><h2>Berks &amp; Lehigh</h2><p class="muted">Some of the oldest homes in Pennsylvania. We take on full repointing and chimney rebuilds here.</p><div class="chips">{b}</div></div>
</div></section>
{cta()}
"""
    return page("service-areas.html", "Masonry Service Areas: Montgomery, Bucks, Berks & Lehigh County, PA | Lomonaco Masonry",
                "Lomonaco Masonry serves Lansdale, North Wales, Ambler, Souderton, Telford, Perkasie, Doylestown, Collegeville, Berks County and the Lehigh Valley.",
                body, active="areas", schemas=[crumbs_schema([("Home", ""), ("Service areas", "service-areas.html")])])

def build_cost():
    rows = "".join(f'<li><span>{esc(a)}</span><b>{esc(b)}</b></li>' for a, b in PRICE_TABLE)
    drivers = [("Height and access", "Tall chimneys and steep roofs need more safety gear and setup."),
               ("How deep the damage goes", "Worn mortar is a repoint. Loose brick can mean a rebuild."),
               ("Matching", "Matching old brick, stone or mortar color takes more time."),
               ("Time of year", "Mortar needs warmth to cure. Spring and early summer are easiest to schedule.")]
    dr = "".join(f'<div class="step4 rv"><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for h, p in drivers)
    faqs = [("Why do your prices look higher than what I see online?", "Online averages include lots of small patch jobs in cheaper areas. Proper restoration on older homes takes more time and skill, and it lasts far longer."),
            ("Is there a minimum?", "Yes, $750."),
            ("Do you offer financing?", "Yes, on projects over $3,000."),
            ("Will the price change once you start?", "Your written price is the price. If we uncover hidden damage, we stop, show you photos and agree on any change in writing first.")]
    body = phero("Masonry cost guide", "Typical prices for masonry work in Southeastern Pennsylvania. Your free inspection comes with a firm written price.",
                 [("Home", "index.html"), ("Cost guide", "")], "repoint")
    body += f"""
<section class="band light"><div class="wrap narrow">
 {section_head("2026 prices", "Typical costs in our area", "These are ranges for work done properly. Your home may fall above or below.")}
 <ul class="pricelist big rv">{rows}</ul>
 <p class="note rv" style="margin-top:18px">$750 minimum job · Financing on projects over $3,000</p>
</div></section>
<section class="band"><div class="wrap">{section_head("What changes the price", "Four things that matter")}<div class="g4">{dr}</div></div></section>
{faq_block(faqs)}
{cta(title="Get your firm price, free")}
"""
    return page("masonry-cost-guide.html", "Masonry Cost Guide 2026: Chimney, Repointing & Stone Prices in SE PA | Lomonaco Masonry",
                "What chimney repair, brick repointing, lime mortar work and stone veneer cost in Montgomery, Bucks, Berks and Lehigh County, PA, and what changes the price.",
                body, active="cost", schemas=[faq_schema(faqs), crumbs_schema([("Home", ""), ("Cost guide", "masonry-cost-guide.html")])])

def build_craft():
    vals = "".join(f'<div class="value rv"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in VALUES)
    body = phero("Our craft", "Family is the keystone. It's in our logo, and it's how we run every job.",
                 [("Home", "index.html"), ("Our craft", "")], "craft")
    body += f"""
<section class="band light"><div class="wrap split even">
 <div class="rv"><p class="label">Our story</p><h2>Old-world work, done the right way</h2></div>
 <div class="rv"><p class="lede">Southeastern Pennsylvania is full of brick and stone built by people who knew their trade. A lot of it now gets patched with whatever mortar is in the truck.</p>
 <p class="muted">We do it differently. We match mortar to your brick, build chimney crowns that shed water, and photograph the hidden layers. The mason who prices your job is on your job until it's done.</p></div>
</div></section>
<section class="band"><div class="wrap">{section_head("What we build on", "Our values", center=True)}<div class="g3 values">{vals}</div></div></section>
<section class="band light"><div class="wrap split">
 <div class="rv">{section_head("Quality materials", "The right materials for your house")}<div class="mat-photo">{img("craft2")}</div></div>
 <div class="mats">{materials()}</div></div></section>
{cta()}
"""
    return page("our-craft.html", "Our Craft & Values | Family-Owned Masonry in Southeastern PA | Lomonaco Masonry",
                "Lomonaco Masonry is family owned. Matched mortar, real stone, proper flashing, and the mason who prices your job on every job.",
                body, active="our-craft", schemas=[crumbs_schema([("Home", ""), ("Our craft", "our-craft.html")])])

def build_inspection():
    body = phero("Free masonry inspection", "We look at your chimney, brick, stone and mortar, then send photos and three written options.",
                 [("Home", "index.html"), ("Free inspection", "")], "chimney", buttons=False)
    body += f"""
<section class="band light"><div class="wrap split">
 <div class="rv"><p class="label">What we check</p><h2>A real inspection, not a sales visit</h2>
  {checks(["Chimney cap and top bricks", "Mortar between bricks and stones", "Cracked, loose or flaking brick", "Stone veneer and the flashing around it", "Steps and walls"])}
  <p class="muted" style="margin-top:20px">You get the photos either way. If nothing needs doing yet, we'll tell you.</p></div>
 <div class="rv formcard"><h2>Request your inspection</h2>{inspection_form()}</div>
</div></section>
<section class="band"><div class="wrap">{section_head("What happens next", "Simple from start to finish", center=True)}<div class="g3 steps">{steps3()}</div></div></section>
"""
    return page("free-masonry-inspection.html", "Free Masonry Inspection | Montgomery & Bucks County, PA | Lomonaco Masonry",
                "Book a free masonry inspection: chimney, brick, stone and mortar checked, with photos and three written options.",
                body, schemas=[crumbs_schema([("Home", ""), ("Free inspection", "free-masonry-inspection.html")])])

def build_partners():
    who = [("Chimney sweeps", "We don't sweep or reline. Send us the masonry, and we'll send the flue work back to you."),
           ("Home inspectors", "Your report flags it, we price it, usually within 48 hours."),
           ("Realtors", "Fast written prices for negotiations, and a mason who shows up on time."),
           ("Roofers", "Chimney masonry and flashing that ties into your roof work.")]
    cards = "".join(f'<div class="step4 rv"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in who)
    body = phero("For sweeps, inspectors and realtors", "We don't compete for your customers. Send us the masonry your reports find, and we'll take good care of it.",
                 [("Home", "index.html"), ("For the trades", "")], "craft2", buttons=False)
    body += f"""
<section class="band light"><div class="wrap">{section_head("Who we work with", "Built to be referred")}<div class="g4">{cards}</div></div></section>
<section class="band"><div class="wrap split">
 <div class="rv"><p class="label">Send a job</p><h2>Refer a property</h2><p class="muted">Tell us the address, the deadline and what the report found. We'll contact the homeowner and keep you posted.</p></div>
 <div class="rv formcard">{inspection_form(partner=True)}</div></div></section>
"""
    return page("trade-partners.html", "For Chimney Sweeps, Home Inspectors & Realtors | Lomonaco Masonry",
                "Masonry partner for chimney sweeps, home inspectors, realtors and roofers in SE PA. Written prices within 48 hours for pre-sale repairs.",
                body, active="partners", schemas=[crumbs_schema([("Home", ""), ("For the trades", "trade-partners.html")])])

def build_credits():
    used = [k for k in PHOTOS if os.path.exists(os.path.join(HERE, f"assets/img/{k}.jpg"))]
    rows = "".join(f'<li>{img(k, sizes="120px")}<div><b>{esc(PHOTOS[k][1])}</b><br>Photo: {esc(PHOTOS[k][2])} · {esc(PHOTOS[k][3])} · <a href="{esc(PHOTOS[k][4])}" rel="nofollow">Source on Wikimedia Commons</a></div></li>' for k in used)
    body = f"""<section class="band"><div class="wrap narrow">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span>Photo credits</span></nav>
 <h1>Photo credits</h1>
 <p class="lede">Until our own project photos are ready, this site uses real photographs shared under free licenses on Wikimedia Commons. They show the kinds of homes and work we do, not our own projects. Thank you to the photographers.</p>
 <ul class="credits">{rows}</ul></div></section>"""
    return page("photo-credits.html", "Photo Credits | Lomonaco Masonry", "Credits and licenses for the photographs used on this site.", body)

def build_extras(paths):
    today = datetime.date.today().isoformat()
    urls = "".join(f'<url><loc>{C["site_url"]}/{"" if p == "index.html" else p}</loc><lastmod>{today}</lastmod></url>\n' for p in paths)
    open(os.path.join(HERE, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    open(os.path.join(HERE, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {C['site_url']}/sitemap.xml\n")
    svc = "\n".join(f"- [{s['name']}]({C['site_url']}/{s['slug']}.html): {s['card']}" for s in SERVICES)
    prices = "\n".join(f"- {a}: {b}" for a, b in PRICE_TABLE)
    open(os.path.join(HERE, "llms.txt"), "w").write(f"""# {C['brand']}

> Family-owned restoration masonry in Southeastern Pennsylvania: chimney repair and rebuilds, brick and lime mortar repointing, stone veneer installation and repair, steps and walls. The mason who prices a job works on it. Does not sweep chimneys or install liners. Motto: {C['motto']}.

Phone: {C['phone']} · Email: {C['email']} · PA HICPA #{C['hicpa']}
Service area: {", ".join(t["name"] for t in TOWNS)}.

## Services
{svc}

## Typical 2026 prices (Southeastern PA)
{prices}
- Minimum job: $750. Financing on projects over $3,000.
""")
    with open(os.path.join(HERE, "assets/img/favicon.svg"), "w") as f:
        f.write(mark(64).replace('class="mark" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ''))
    with open(os.path.join(HERE, "assets/img/logo.svg"), "w") as f:
        f.write(mark(240, light=True).replace('class="mark" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ''))

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "assets/img"), exist_ok=True)
    built = [build_home()] + [build_service(s) for s in SERVICES]
    built += [build_cost(), build_craft(), build_inspection(), build_partners(), build_areas()]
    built += [build_town(t) for t in TOWNS] + [build_credits()]
    build_extras(built)
    print(f"Built {len(built)} pages.")
    for k, v in PLACEHOLDERS.items():
        if v in C[k]: print(f"  PLACEHOLDER still in use: {k} = {C[k]}")
    for k in ("booking_url", "form_endpoint", "google_profile"):
        if not C[k]: print(f"  Not set yet: {k}")
