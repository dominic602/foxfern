#!/usr/bin/env python3
"""Builds the Lomonaco Masonry static site into this folder.

Run:  python3 build.py
Edit CONFIG below before launch; the build warns about every placeholder still in use.
All copy lives in this file so header, footer, schema and SEO stay consistent across pages.
Writing rule: short sentences, plain words, one idea per section. Prices live on the cost guide
(plus one small section on the home page and one line per service page).
"""
import html, json, os, re, sys, datetime, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HERE = os.path.dirname(os.path.abspath(__file__))

# ------------------------------------------------------------------ CONFIG
CONFIG = {
    "brand": "Lomonaco Masonry",
    "motto": "Made to be leaned on",
    "site_url": "https://lomonacomasonry.com",   # the WordPress address on Hostinger (www redirects here)
    "prelaunch": False,  # True = search engines are told not to index the site yet. Launched 2026-12-11.
    "phone": "(267) 500-1531",
    "email": "office@lomonacomasonry.com",            # Hostinger mailbox; also gets the inspection form
    "street": "1153 Main St #201", "city": "Linfield", "region": "PA",
    "zip": "19468",
    "hours": "Mon–Fri 8am–5:30pm",
    "opens": "08:00", "closes": "17:30",               # same hours, for search-engine data (Monday to Friday)
    "booking_url": "",    # TODO: Housecall Pro online-booking link; blank = use the site's inspection form
    "form_endpoint": "",  # static copy only (Formspree etc.); on WordPress the theme saves and emails requests itself
    "google_profile": "", # TODO: Google Business Profile URL (adds sameAs)
    # Google Ads tag on every page. A sent form lands on thank-you.html: in Google Ads, count a page load whose URL
    # contains "thank-you" as the lead conversion. gads_call: the send_to of a "phone number clicks" conversion
    # (like AW-18629465350/AbC123); blank = phone taps are not counted.
    "gads_id": "AW-18629465350", "gads_call": "AW-18629465350/5LPDCNSF980dEIaqnLNF",  # "Phone Call Lead" (phone number clicks), set 2026-12-16
    # Financing offer, shown on the home, service, area and cost pages. Fine print: TODO replace with the lender's approved wording.
    "fin_rate": "0%", "fin_term": "24 months",
    "fin_fine": "With approved credit through our lending partner. Not everyone qualifies. Ask us for the full terms before you sign.",
}
PLACEHOLDERS = {"phone": "555-", "email": "hello@lomonacomasonry.com"}  # warns if a placeholder comes back

C = CONFIG
TEL = "+1" + "".join(ch for ch in C["phone"] if ch.isdigit())
# Text first: most homeowners would rather text than talk. An sms: link opens the phone's messages app with the
# number and a first line filled in ("?&body=" works on both iPhone and Android). Calling stays, as a smaller link.
def sms(body="Hi, I'd like a free masonry inspection. My town is "):
    return esc(f"sms:{TEL}?&body={urllib.parse.quote(body)}")
BOOK = C["booking_url"] or "free-masonry-inspection.html"
YEAR = datetime.date.today().year
esc = html.escape
SMS = sms()   # the default "text us" link
OWNER_TEXT = "Text anytime. It goes right to the owner."   # texts reach the owner's own phone (the owner said so, 2026-12-15)
ADDRESS = f'{C["street"]}, {C["city"]}, {C["region"]}' + (f' {C["zip"]}' if C["zip"] else "")
MAPS = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote_plus(ADDRESS)
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
FIN_LINE = f'{C["fin_rate"]} financing for {C["fin_term"]}'

def rich(t):
    """Our own copy: escape it, then allow **bold** and [text](page.html) links."""
    t = esc(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', t)

def plain(t):
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r"\1", t)
import art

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

def favicon_svg():
    """Browser tab icon: the arch in white and the trowel in black on a solid terracotta square, so it shows on
    light and dark tabs alike. After changing it, run `node make_icons.js` to redraw favicon.ico and
    apple-touch-icon.png from it, then build again."""
    W, K, BG = "#FFFFFF", "#1A1817", "#D9785A"
    paths = "".join(f'<path d="{d}" fill="{W}"/>' for d in VOUS)
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 120 120">'
            f'<rect width="120" height="120" fill="{BG}"/><g transform="translate(60 60) scale(.9) translate(-60 -57)">{paths}'
            f'<rect x="8" y="96" width="50" height="10" rx="1.5" fill="{W}"/><rect x="62" y="96" width="50" height="10" rx="1.5" fill="{W}"/>'
            f'<path d="M49 38L71 38L65.3 64.5L60 73L54.7 64.5Z" fill="{K}" stroke="{BG}" stroke-width="3" stroke-linejoin="round" paint-order="stroke"/>'
            f'<rect x="57" y="30" width="6" height="7" rx="1" fill="{K}"/><rect x="55" y="8" width="10" height="21" rx="5" fill="{K}"/></g></svg>')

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
PHOTOS = {  # key: (alt text, caption, photographer, license, source page, where)
    # Montgomery County (home base)
    "mont-pottsgrove":   ("Pottsgrove Manor, an 18th-century stone house in Pottstown, beside an orange maple in autumn", "Pottsgrove Manor, Pottstown", "Montgomery County Planning Commission", "CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:Pottsgrove_Manor_II.jpg", "Montgomery County"),
    "mont-pottsgrove2":  ("The fieldstone walls and porches of Pottsgrove Manor in Pottstown, Pennsylvania", "Fieldstone at Pottsgrove Manor", "Smallbones", "CC0 1.0", "https://commons.wikimedia.org/wiki/File:Pottsgrove_Manor.JPG", "Pottstown, Montgomery County"),
    "mont-trappe":       ("The Muhlenberg House in Trappe, a fieldstone house with red doors and trim", "Muhlenberg House, Trappe", "Smallbones", "CC0 1.0", "https://commons.wikimedia.org/wiki/File:Muhlenberg_House_2.JPG", "Montgomery County"),
    "mont-conshohocken": ("A stone house with a white wing and red bushes in Conshohocken, Pennsylvania", "Miller's House, Conshohocken", "Smallbones", "CC0 1.0", "https://commons.wikimedia.org/wiki/File:Millers_House_Conshohocken_PA.jpg", "Montgomery County"),
    "mont-lederach":     ("A two-story fieldstone house with white windows in Lederach, Pennsylvania", "Stone house in Lederach", "Doug Kerr", "CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:Lederach,_Pennsylvania.jpg", "Montgomery County"),
    "mont-bergey":       ("A stone farmhouse with a long porch in the Bergey historic district near Souderton", "Stone farmhouse, Bergey", "Smallbones", "CC0 1.0", "https://commons.wikimedia.org/wiki/File:Bergy_B_HD_Montco_PA.jpg", "Montgomery County"),
    "mont-lansdale":     ("Lansdale Borough Hall, a red brick building with a white cupola", "Lansdale Borough Hall", "Montgomery County Planning Commission", "CC BY-SA 2.0", "https://commons.wikimedia.org/wiki/File:Lansdale_Borough_Hall.jpg", "Montgomery County"),
    "stone-barn":         ("A fieldstone bank barn with a red wooden forebay", "Fieldstone bank barn", "Smallbones", "CC0 1.0", "https://commons.wikimedia.org/wiki/File:Pennebecker_barn.JPG", "Southeastern Pennsylvania"),
    "mont-pennypacker":  ("The stone mansion at Pennypacker Mills in Schwenksville, with a wide porch and lawn", "Pennypacker Mills, Schwenksville", "Smallbones", "CC0 1.0", "https://commons.wikimedia.org/wiki/File:Pennypacker_Mills_1_Montco_PA.jpg", "Montgomery County"),
    # Bucks County
    "bucks-dyerstown":   ("A fieldstone farmhouse with red shutters in Bucks County, Pennsylvania", "Dyerstown Historic District", "Smallbones", "CC0 1.0", "https://commons.wikimedia.org/wiki/File:Dyerstown_HD_2_BucksCo_PA.jpg", "Bucks County"),
    "bucks-springvalley":("A stone farmhouse in the Spring Valley historic district, Bucks County", "Stone farmhouse, Spring Valley", "Smallbones", "CC0 1.0", "https://commons.wikimedia.org/wiki/File:Spring_Valley_HD_BucksCo_PA.jpg", "Bucks County"),
    "bucks-fallsington": ("An 18th-century fieldstone house with red trim in Fallsington, Pennsylvania", "School Master's House, Fallsington", "Smallbones", "CC0 1.0", "https://commons.wikimedia.org/wiki/File:School_Masters_House_Fallsington_PA.jpg", "Bucks County"),
    "bucks-makefield":   ("A two-story stone house with black shutters in Lower Makefield, Pennsylvania", "1799 House, Lower Makefield", "Mr. Matté", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:1799_House,_Lower_Makefield_Township,_PA,_June_2025.jpg", "Bucks County"),
    # Lehigh County
    "lehigh-a":          ("The 1803 Erenhardt House in Emmaus, a fieldstone house under autumn trees", "Erenhardt House (1803), Emmaus", "Smallbones", "CC0 1.0", "https://commons.wikimedia.org/wiki/File:Erenhardt_House_1803_Emmaus_PA.JPG", "Lehigh County"),
    "lehigh-oven":       ("A tall fieldstone chimney and bake oven on a red clapboard farm building", "Stone chimney, Rodale Farm", "Final4one", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Rodale_Farm_Clapboard_%26_Stone_Bakeoven.JPG", "Lehigh County"),
    # Berks County
    "berks-a":           ("The fieldstone house at the Daniel Boone Homestead behind a white picket fence", "Daniel Boone Homestead", "Smallbones", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:D_Boone_BP_BerksCo_PA.JPG", "Berks County"),
    "berks-oley":        ("A stone house with white shutters in Oley village, Berks County", "Milloth House, Oley", "Smallbones", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Milloth_House_Oley_Village_BerksCo_PA.JPG", "Berks County"),
    "berks-kenhorst":    ("A stone-faced cape cod house with stone steps up a front lawn in Kenhorst", "Stone house and steps, Kenhorst", "Shuvaev", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Lacrosse_Ave,_Kenhorst_BerksCo_PA_03.JPG", "Berks County"),
    # The work itself
    "chimney":       ("A mason on scaffolding fitting copper flashing around a rebuilt brick chimney", "Copper flashing at a rebuilt brick chimney", "U.S. National Park Service", "Public domain", "https://commons.wikimedia.org/wiki/File:NPS_mason_installs_copper_flashing_between_the_reconstructed_brick_chimney_and_the_soon_to_be_installed_cedar_roof._(0648403b-6dc3-4235-9dfd-7e7bbf6e075c).jpg", ""),
    "repoint":       ("Red brick wall with worn joints being filled with fresh mortar", "Red brick wall with fresh mortar", "Shakko", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Red_brick_wall_with_rude_cement_(Moscow).JPG", ""),
    "veneer-repair": ("A mason repairing a long stone wall", "Stone wall repairs", "Sam Wilson", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Wall_repairs_in_Thomson_Bay.jpg", ""),
    "fireplace":     ("A stone fireplace with a raised stone hearth and a wide stone surround", "A stone fireplace and hearth", "Santeri Viinamäki", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Stone_fireplace_without_fire.jpg", ""),
    "lintel":        ("A long stone lintel spanning the top of a doorway in a stone wall", "A stone lintel over a doorway", "Chris Light", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:38_W_Main_(Lintel)_2018-10-30_364.jpg", "Bloomsburg, Pennsylvania"),
    "trowel-mortar": ("A well-used mason's trowel resting on a ledge of mortar", "A mason's trowel", "Mielon", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Kielnia_001.JPG", ""),
    "pa-fallingwater-hearth": ("A living room with a stacked stone fireplace and stone hearth at Fallingwater", "Stone hearth, Fallingwater", "Jeffrey Neal", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Fallingwater_sitting_area.jpg", "Fayette County, Pennsylvania"),
    "craft2":        ("A mason setting a cut stone into a wall", "Masons setting stone", "Architect of the Capitol", "Public domain", "https://commons.wikimedia.org/wiki/File:Flickr_-_USCapitol_-_AOC_Masons.jpg", ""),
}
# ------------------------------------------------------------------ OUR WORK
# Our own project photos, all from jobs in Montgomery County. Each one is assets/img/<key>.jpg plus <key>-800.jpg
# (800px wide), with the title, caption, keywords and copyright written into the file. To add a photo: save both
# sizes, then add a line here. It appears on the Our Work page in its group, and anywhere its key is used below.
WORK_GROUPS = ["Exterior stone veneer", "Fireplaces", "Chimneys"]
WORK = [  # key, alt text, caption, group
  ("lomonaco-masonry-stone-arch-entry-front-door-montgomery-county-pa", "Natural stone veneer framing an arched wooden front door with copper lanterns", "Stone arch front entry", "Exterior stone veneer"),
  ("lomonaco-masonry-stacked-stone-veneer-gable-wall-montgomery-county-pa", "Stacked stone veneer covering a full gable wall up to the roof peak, with a white window", "Stacked stone gable wall", "Exterior stone veneer"),
  ("lomonaco-masonry-stacked-stone-veneer-entry-addition-montgomery-county-pa", "Stacked stone veneer wrapping a home addition and side entry under a green metal roof", "Stone veneer on a home addition", "Exterior stone veneer"),
  ("lomonaco-masonry-natural-stone-veneer-covered-porch-montgomery-county-pa", "Natural stone veneer on a covered front porch around a black steel window", "Natural stone on a covered porch", "Exterior stone veneer"),
  ("lomonaco-masonry-natural-stone-porch-wall-montgomery-county-pa", "A natural stone veneer porch wall with tall black windows and copper lanterns", "Natural stone porch wall", "Exterior stone veneer"),
  ("lomonaco-masonry-stone-veneer-foundation-wall-montgomery-county-pa", "Stone veneer over a home's foundation wall, with a brick window sill and a black railing", "Stone veneer foundation wall", "Exterior stone veneer"),
  ("lomonaco-masonry-stone-veneer-wainscot-new-home-montgomery-county-pa", "Gray stone veneer wainscot along the front of a new home with light gray siding", "Stone wainscot on a new home", "Exterior stone veneer"),
  ("lomonaco-masonry-stone-veneer-window-wainscot-montgomery-county-pa", "Stone veneer wainscot under a large front window, finished with a stone sill", "Stone wainscot under a window", "Exterior stone veneer"),
  ("lomonaco-masonry-natural-stone-veneer-corner-montgomery-county-pa", "Close-up of a stone veneer outside corner with tight, even mortar joints", "Stone corner detail", "Exterior stone veneer"),
  ("lomonaco-masonry-stone-fireplace-raised-hearth-montgomery-county-pa", "A stone veneer fireplace with a raised stone hearth and a wood beam mantel", "Stone fireplace and raised hearth", "Fireplaces"),
  ("lomonaco-masonry-brick-fireplace-hearth-montgomery-county-pa", "A charcoal brick fireplace surround with a raised brick hearth below a white mantel", "Brick fireplace and hearth", "Fireplaces"),
  ("lomonaco-masonry-stone-veneer-chimney-montgomery-county-pa", "A tall stone veneer chimney with a concrete cap on a house with tan siding", "Stone veneer chimney", "Chimneys"),
]
for _k, _alt, _cap, _g in WORK:
    PHOTOS[_k] = (_alt, _cap, "Lomonaco Masonry", "Our own work", "", "Montgomery County")
OWN = {w[0] for w in WORK}
W = {k.replace("lomonaco-masonry-", "").replace("-montgomery-county-pa", ""): k for k in OWN}   # short names, e.g. W["stone-veneer-chimney"]
FOCUS = {W["stone-veneer-chimney"]: "50% 18%", W["brick-fireplace-hearth"]: "50% 62%"}   # where to crop a photo when a frame cuts it

USED = []  # photos actually placed on a page, in order, for the credits page
_WIDTH = {}
def _width(key):
    """Real width of an own photo's large file, for srcset. The stock photos are all 1600px."""
    if key not in OWN: return 1600
    if key not in _WIDTH:
        try:
            from PIL import Image
            _WIDTH[key] = Image.open(os.path.join(HERE, f"assets/img/{key}.jpg")).size[0]
        except Exception:
            _WIDTH[key] = 1200
    return _WIDTH[key]

def img(key, cls="", eager=False, sizes=""):
    alt = PHOTOS[key][0]
    if key not in USED: USED.append(key)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    focus = f' style="object-position:{FOCUS[key]}"' if key in FOCUS else ""
    return f'<img src="assets/img/{key}.jpg" srcset="assets/img/{key}-800.jpg 800w, assets/img/{key}.jpg {_width(key)}w" sizes="{sizes or "(max-width: 860px) 100vw, 50vw"}" alt="{esc(alt)}" {load}{f" class={cls}" if cls else ""}{focus}>'

def work_grid(keys, title="Recent jobs", lede="Real jobs from homes in Montgomery County. Every photo is our own work.", label="Our work", light=False):
    """A band of our own project photos, with a link to the Our Work page."""
    keys = [k for k in keys if os.path.exists(os.path.join(HERE, f"assets/img/{k}.jpg"))]
    if not keys: return ""
    figs = "".join(f'<figure class="rv">{img(k, sizes="(max-width: 620px) 100vw, (max-width: 960px) 50vw, 400px")}'
                   f'<figcaption><b>{esc(PHOTOS[k][1])}</b><span>{esc(PHOTOS[k][5])}</span></figcaption></figure>' for k in keys)
    return f"""<section class="band{' light' if light else ''}"><div class="wrap">{section_head(label, title, lede)}
 <div class="wgrid">{figs}</div><a class="textlink rv" href="our-work.html" style="margin-top:22px">See all our work <span class="arrow">→</span></a></div></section>"""
# Pages that were live once and have been replaced: old slug -> new slug. The theme takes the old page down
# (unless it was edited in WordPress) and sends visitors and old ad links to the new one with a 301 redirect.
RETIRED = {"stone-fireplaces": "indoor-stone-fireplaces", "lintel-crack-repair-montgomery-county-pa": "lintel-repair"}
GALLERY = [W["stacked-stone-veneer-gable-wall"], W["stone-veneer-chimney"], W["stone-fireplace-raised-hearth"], W["stacked-stone-veneer-entry-addition"], W["stone-veneer-foundation-wall"], W["natural-stone-veneer-covered-porch"]]
IMG = {"chimney": W["stone-veneer-chimney"], "repoint": "repoint", "lime": "stone-barn", "veneer": W["stacked-stone-veneer-entry-addition"], "veneer-repair": W["natural-stone-porch-wall"], "steps": "berks-kenhorst", "fireplace": W["stone-fireplace-raised-hearth"], "lintel": "lintel"}
# Our own photos shown on each service page, under "Recent jobs" (a page with fewer than two is left without the band)
SVC_WORK = {"stone-veneer": [W[x] for x in ("stacked-stone-veneer-gable-wall", "stone-veneer-foundation-wall", "stone-veneer-wainscot-new-home", "stone-veneer-window-wainscot", "natural-stone-veneer-covered-porch", "natural-stone-veneer-corner")],
            "stone-veneer-repair": [W[x] for x in ("natural-stone-veneer-corner", "stone-arch-entry-front-door", "stacked-stone-veneer-gable-wall")],
            "indoor-stone-fireplaces": [W[x] for x in ("brick-fireplace-hearth", "stone-fireplace-raised-hearth")]}

# ------------------------------------------------------------------ SERVICES
SERVICES = [
  {"slug": "chimney-restoration", "img": IMG["chimney"], "name": "Chimney Repair & Rebuilds", "nav": "Chimney repair",
   "navsub": "Crowns, loose brick, rebuilds",
   "title": "Chimney Repair in Montgomery County, PA | Lomonaco Masonry",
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
  {"slug": "indoor-stone-fireplaces", "img": IMG["fireplace"], "name": "Indoor Stone Fireplaces", "nav": "Stone fireplaces",
   "navsub": "Stone surrounds, hearths, refacing",
   "title": "Indoor Stone Fireplaces, Montgomery County PA | Lomonaco Masonry",
   "desc": "",
   "h1": "Indoor stone fireplaces",
   "lede": "We build stone fireplace surrounds and hearths, reface tired or painted brick with stone, and repair old stone fireplaces, right inside your home.",
   "card": "Stone surrounds, hearths and refacing, built safe and built to last.",
   "signs": ["A brick fireplace that looks dated, or has been painted", "Loose or cracked stones on the surround or hearth",
             "Mortar crumbling out of the joints near the opening", "A hearth that's cracked, sunken or too short for the opening",
             "A new insert or stove that needs a stone surround"],
   "steps": [("We look it over", "We check the surround, hearth and firebox, measure, and talk through the look you want."),
             ("You pick the stone", "Natural or manufactured, with samples to see in your own room, and a firm written price."),
             ("We protect your home", "Floors and furniture are covered, and stone is cut outside when we can, to keep dust down."),
             ("We set it and clean up", "Each stone is set solid and the joints are finished to match. Then we clean up and walk you through it.")],
   "good": "We do the stone and masonry. Your hearth dealer or chimney sweep handles inserts, gas lines, liners and dampers, and we work around them.",
   "cost": ("A stone fireplace surround usually runs", "$2,500–$10,000"),
   "faqs": [("Can you put stone over my brick fireplace?", "Usually, yes. Clean, unpainted brick can take stone directly. Painted or sealed brick needs metal lath and a scratch coat of mortar first, so the stone has something to grip."),
            ("Natural or manufactured stone: which is better?", "Both look great when they're set well. Natural stone is heavier, costs more, and every piece is real rock. Manufactured stone is lighter and comes in many shapes and colors. We'll show you both."),
            ("Do you install gas inserts or wood stoves?", "No. Your hearth dealer or chimney sweep installs the insert or stove, the liner and any gas line. We build the stone around it, keeping to the maker's clearances.")]},
  {"slug": "brick-repointing", "img": IMG["repoint"], "name": "Brick & Stone Repointing", "nav": "Brick repointing",
   "navsub": "Replacing worn mortar joints",
   "title": "Brick Repointing in Montgomery County, PA | Lomonaco Masonry",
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
   "title": "Historic Lime Mortar Repointing in PA | Lomonaco Masonry",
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
   "title": "Stone Veneer Installers, Montgomery County PA | Lomonaco Masonry",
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
   "title": "Stone Veneer Repair, Failed Moisture Tests | Lomonaco Masonry",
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
   "title": "Step & Stoop Repair in Montgomery County, PA | Lomonaco Masonry",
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
  # Not in the menu, footer, form or home page: a page for search, linked from related pages.
  {"slug": "lintel-repair", "img": IMG["lintel"], "menu": False, "name": "Lintel Repair & Replacement", "nav": "Lintel repair",
   "navsub": "Steel lintels over windows and doors",
   "title": "Lintel Repair in Montgomery County, PA | Lomonaco Masonry",
   "desc": "",
   "h1": "Lintel repair and replacement",
   "lede": "We replace rusted steel lintels and rebuild the cracked brick above windows and doors, so the cracks stop spreading and the wall stays solid.",
   "card": "Rusted lintels replaced and cracked brick above windows and doors rebuilt.",
   "related": ["brick-repointing", "chimney-restoration", "stone-veneer-repair"],
   "signs": ["Cracks climbing up from the top corners of a window or door", "A rusty steel strip above the opening that's swelling or flaking",
             "Brick above a window that sags, bulges or has dropped", "Orange rust stains running down the brick",
             "A window or door that has started to stick"],
   "steps": [("Find the cause", "Rust, settling or a lintel that was too small. We find out which before we price anything."),
             ("Support the wall", "We shore up the brick above, so nothing moves while the lintel is out."),
             ("Set a new lintel", "Galvanized steel sized for the opening, resting at least 4 inches on solid brick at each end."),
             ("Flash and rebuild", "Flashing over the lintel sends water back out. Then the brick is relaid and the joints matched.")],
   "good": "A rusting lintel is usually a slow problem, not an emergency. But the cracks it causes let in more water, which speeds up the rust, so it pays to fix it before the brick moves further.",
   "cost": ("Lintel replacement usually runs", "$1,000–$3,000 per opening"),
   "faqs": [("What is a lintel?", "The beam over a window or door that carries the brick above it. In many brick homes it's a steel angle that shows as a thin dark strip above the opening. Older homes may have stone lintels or brick arches instead."),
            ("Can a rusted lintel be repaired, or does it need replacing?", "If the rust is light and the steel is still full thickness, it can be cleaned, painted and the weep holes opened. If the steel has swollen, flaked or bent, it needs replacing."),
            ("Do I need a new window too?", "Usually not. We take out the brick above the opening and swap the lintel with the window left in place, and protect it while we work.")]},
]
from content_services import EXTRA, FIN_FAQ
SVC_DESC = {
  "chimney-restoration": "Chimney crown replacement, repointing and rebuilds in Montgomery & Bucks County, PA. Warning signs, your options, typical costs and 0% financing.",
  "brick-repointing": "Brick and stone repointing (tuckpointing) in Montgomery, Bucks, Berks and Lehigh County, PA. How deep joints should go, mortar types, costs and 0% financing.",
  "historic-lime-repointing": "Lime mortar repointing for pre-1940 brick and fieldstone homes in SE PA. Why cement damages old brick, NHL vs lime putty, costs and 0% financing.",
  "stone-veneer": "Natural and manufactured stone veneer installed with drainage and flashing in Bucks & Montgomery County, PA. What goes behind the stone, costs, 0% financing.",
  "stone-veneer-repair": "Stone veneer repair after a failed moisture test in SE PA. What the test means, where water gets in, targeted vs full repair, 48-hour prices, 0% financing.",
  "steps-stoops-walls": "Brick and stone steps, stoops and garden walls in Montgomery & Bucks County, PA. Why steps crack, frost-proof footings, materials, costs and 0% financing.",
  "indoor-stone-fireplaces": "Indoor stone fireplace surrounds, hearths and refacing in Montgomery & Bucks County, PA. Code clearances, natural vs manufactured stone, costs, 0% financing.",
  "lintel-repair": "Rusted steel lintel repair and replacement in Montgomery County, PA. Why brick cracks above windows, what a proper fix looks like, costs and 0% financing.",
}
for _s in SERVICES:
    _s.update(EXTRA[_s["slug"]])
    _s["desc"] = SVC_DESC[_s["slug"]]
    _s["faqs"] = _s["faqs"] + _s["faqs_more"] + [FIN_FAQ]
SVC = {s["slug"]: s for s in SERVICES}
MENU_SERVICES = [s for s in SERVICES if s.get("menu", True)]   # the menu, footer, form and home page; the rest are search-only pages

# ------------------------------------------------------------------ TOWNS
TOWNS = [
  {"slug": "masonry-contractor-montgomery-county-pa", "name": "Montgomery County", "county": "Our home county", "hub": True, "ckey": "montgomery",
   "photo": "mont-pennypacker", "nearby": ["Linfield", "Lansdale", "Collegeville"], "work": ["chimney-restoration", "brick-repointing", "historic-lime-repointing"],
   "intro": "Montgomery County is home. We're based in Linfield and work across the county, from Pottstown and Collegeville to Lansdale, Souderton and Ambler.",
   "note": "Most of our work is here, so we can usually come out within a week."},
  {"slug": "masonry-contractor-limerick-pa", "name": "Limerick", "county": "Montgomery County", "ckey": "montgomery", "photo": "stone-barn",
   "nearby": ["Linfield", "Royersford", "Trappe"], "work": ["chimney-restoration", "stone-veneer-repair", "historic-lime-repointing"],
   "intro": "Linfield is home. Limerick Township mixes old stone farmhouses near the Schuylkill with newer neighborhoods finished in brick and stone veneer.",
   "note": "We're based on Main Street in Linfield, so for Limerick homes we're just down the road."},
  {"slug": "masonry-contractor-royersford-pa", "name": "Royersford", "county": "Montgomery County", "ckey": "montgomery", "photo": "mont-conshohocken",
   "nearby": ["Limerick", "Spring City", "Upper Providence"], "work": ["brick-repointing", "chimney-restoration", "steps-stoops-walls"],
   "intro": "Royersford's brick twins and rowhomes are more than a century old, and many still have their original chimneys and front steps.",
   "note": "Twins often share a chimney. If yours needs work, we're happy to price it for both owners as one job."},
  {"slug": "masonry-contractor-pottstown-pa", "name": "Pottstown", "county": "Montgomery County", "ckey": "montgomery", "photo": "mont-pottsgrove2",
   "nearby": ["Sanatoga", "Stowe", "Lower Pottsgrove"], "work": ["chimney-restoration", "brick-repointing", "historic-lime-repointing"],
   "intro": "Pottstown is full of brick, from Victorian twins and rowhomes to big old houses on High Street, plus stone homes from the 1700s like Pottsgrove Manor.",
   "note": "Older Pottstown brick is often soft. We match the mortar to it, so the repair protects the brick instead of cracking it."},
  {"slug": "masonry-contractor-collegeville-pa", "name": "Collegeville", "county": "Montgomery County", "ckey": "montgomery", "photo": "mont-trappe",
   "nearby": ["Trappe", "Skippack", "Limerick"], "work": ["stone-veneer-repair", "historic-lime-repointing", "stone-veneer"],
   "intro": "Around Collegeville, old stone farmhouses sit next to newer homes with stone veneer, so we do both kinds of work here.",
   "note": "On newer homes with stone, check the bottom of the walls and where roofs meet the siding. That's where trapped water usually starts."},
  {"slug": "masonry-contractor-lansdale-pa", "name": "Lansdale", "county": "Montgomery County", "ckey": "montgomery", "photo": "mont-lansdale",
   "nearby": ["North Wales", "Hatfield", "Kulpsville"], "work": ["chimney-restoration", "brick-repointing", "steps-stoops-walls"],
   "intro": "Lansdale's brick twins, rowhomes and Victorians are a century old or more. Chimneys and worn mortar are the most common things we fix here.",
   "note": "Many twins and rowhomes share a chimney. If yours needs work, we're happy to talk with both owners and price it as one job."},
  {"slug": "masonry-contractor-north-wales-pa", "name": "North Wales", "county": "Montgomery County", "ckey": "montgomery", "photo": "mont-lederach",
   "nearby": ["Lansdale", "Gwynedd", "Montgomeryville"], "work": ["brick-repointing", "steps-stoops-walls", "chimney-restoration"],
   "intro": "North Wales is a small Victorian borough where brick homes sit close to the street, so front steps, stoops and chimneys are on show.",
   "note": "Many older homes here were built with lime mortar. We check before repointing so the repair suits the brick."},
  {"slug": "masonry-contractor-ambler-pa", "name": "Ambler", "county": "Montgomery County", "ckey": "montgomery", "photo": "mont-conshohocken",
   "nearby": ["Fort Washington", "Blue Bell", "Maple Glen"], "work": ["historic-lime-repointing", "chimney-restoration", "stone-veneer-repair"],
   "intro": "Ambler mixes historic brick and stone homes with newer houses finished in stone veneer. We work on both.",
   "note": "For older stone homes, matching the original mortar is what makes a repair disappear."},
  {"slug": "masonry-contractor-souderton-pa", "name": "Souderton", "county": "Montgomery County", "ckey": "montgomery", "photo": "mont-bergey",
   "nearby": ["Telford", "Harleysville", "Franconia"], "work": ["chimney-restoration", "historic-lime-repointing", "brick-repointing"],
   "intro": "Souderton's brick homes and the stone farmhouses around it keep us busy with chimneys, repointing and fieldstone repairs.",
   "note": "Fieldstone farmhouses out toward Franconia are repointed in lime, with the joints matched to the original look."},
  {"slug": "masonry-contractor-telford-pa", "name": "Telford", "county": "Montgomery & Bucks County", "ckey": "montgomery", "photo": "mont-bergey",
   "nearby": ["Souderton", "Sellersville", "Perkasie"], "work": ["chimney-restoration", "stone-veneer", "stone-veneer-repair"],
   "intro": "Telford sits on the Montgomery-Bucks line, with an older brick center and newer neighborhoods around it.",
   "note": "Selling in Telford and the inspection flagged your chimney or stone? We can usually get you a written price within 48 hours."},
  {"slug": "masonry-contractor-bucks-county-pa", "name": "Bucks County", "county": "Doylestown, Perkasie and central Bucks", "hub": True, "ckey": "bucks",
   "photo": "bucks-fallsington", "nearby": ["Doylestown", "Perkasie", "Quakertown"], "work": ["historic-lime-repointing", "stone-veneer", "chimney-restoration"],
   "intro": "Bucks County has some of the finest old stone farmhouses in Pennsylvania, plus plenty of newer homes finished in stone veneer.",
   "note": "We work in central and upper Bucks County every week."},
  {"slug": "masonry-contractor-perkasie-pa", "name": "Perkasie", "county": "Bucks County", "ckey": "bucks", "photo": "bucks-springvalley",
   "nearby": ["Sellersville", "Telford", "Dublin"], "work": ["brick-repointing", "historic-lime-repointing", "chimney-restoration"],
   "intro": "Perkasie's historic brick borough and the stone homes in the hills around it are the kind of masonry that rewards careful work.",
   "note": "We test mortar color on your wall before the full job, so the repair blends in."},
  {"slug": "masonry-contractor-doylestown-pa", "name": "Doylestown", "county": "Bucks County", "ckey": "bucks", "photo": "bucks-dyerstown",
   "nearby": ["Buckingham", "Chalfont", "Furlong"], "work": ["historic-lime-repointing", "stone-veneer", "chimney-restoration"],
   "intro": "Doylestown and the farmland around it have some of the finest old stone and brick in the region. It deserves the right materials.",
   "note": "If your home is in the historic district, we're glad to help with any paperwork your project needs."},
  {"slug": "masonry-contractor-lehigh-county-pa", "name": "Lehigh County", "county": "Emmaus, Macungie, west Allentown", "hub": True, "ckey": "lehigh",
   "photo": "lehigh-a", "nearby": ["Emmaus", "Macungie", "West Allentown"], "work": ["brick-repointing", "chimney-restoration", "historic-lime-repointing"],
   "intro": "About one in four homes in Lehigh County was built before 1940, from Emmaus' brick streets to west Allentown's twins.",
   "note": "In Lehigh County we take on larger repointing and chimney projects."},
  {"slug": "masonry-contractor-berks-county-pa", "name": "Berks County", "county": "Boyertown, Exeter, Wyomissing", "hub": True, "ckey": "berks",
   "photo": "berks-a", "nearby": ["Boyertown", "Exeter", "Wyomissing"], "work": ["historic-lime-repointing", "brick-repointing", "chimney-restoration"],
   "intro": "More than a quarter of homes in Berks County were built before 1940. That's a lot of soft brick and fieldstone that needs lime, not cement.",
   "note": "Boyertown is just up the road from Linfield. Across Berks we take on larger repointing and chimney projects."},
]
from content_locations import LOC
for _t in TOWNS:
    _t.update(LOC[_t["slug"]])
COUNTY_HUB = {t["ckey"]: t for t in TOWNS if t.get("hub")}
COUNTY_LINKS = {k: v["slug"] + ".html" for k, v in COUNTY_HUB.items()}

HOME_FAQ = [
  ("Do you clean chimneys?", "No. We're masons. Your chimney sweep cleans and inspects the inside. We repair the brick, mortar and crown."),
  ("My house is old. Does that change anything?", "Yes. Homes built before about 1940 usually need soft lime mortar. Hard modern mortar can crack old brick. We check this at every inspection."),
  ("What happens at the free inspection?", "We look at your chimney, brick, stone and mortar, take photos, and send you three written options with prices. No pressure."),
  ("What areas do you serve?", "We're based in Linfield and work all over Montgomery County. We also work in Bucks, Lehigh and Berks County."),
  FIN_FAQ,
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
  ("Indoor stone fireplace surround", "$2,500–$10,000"),
  ("Steel lintel replacement", "$1,000–$3,000 per opening"),
]
_PRICE = dict(PRICE_TABLE)
PRICE_LINKS = {"Chimney crown replacement": "chimney-restoration", "Chimney repointing": "chimney-restoration", "Chimney rebuild (roofline up)": "chimney-restoration",
               "Brick repointing": "brick-repointing", "Lime repointing (older homes)": "historic-lime-repointing", "Stone veneer, new": "stone-veneer",
               "Stone veneer repair": "stone-veneer-repair", "Brick or stone steps": "steps-stoops-walls",
               "Indoor stone fireplace surround": "indoor-stone-fireplaces", "Steel lintel replacement": "lintel-repair"}
HOME_PRICES = [(k, _PRICE[k]) for k in ("Chimney crown replacement", "Brick repointing", "Brick or stone steps")]

MATERIALS = [
  ("Lime mortar", "lime", "Soft and breathable, for older brick and stone. It wears so your brick doesn't."),
  ("Matched mortar", "bucket", "Mixed for your wall's color and strength. Never one bag for every job."),
  ("Real brick and stone", "brick", "Matched to your home, and reused from the same wall when we can."),
  ("Metal flashing", "flashing", "Tucked into the joints where roofs meet walls, so water stays out."),
]

VALUES = [
  ("Build the footing first", "Every job starts with what you can't see: the base, the cause, the hidden layers."),
  ("Stay plumb", "Straight lines and straight answers. If something doesn't need doing, we say so."),
  ("Be the mortar", "We hold things together: your home, your schedule, your trust."),
  ("Let it cure", "Good masonry isn't rushed. We give mortar the time and care it needs."),
  ("Sign every wall", "We put our name on our work, and we're proud to come back and see it."),
  ("Made to be leaned on", "Our work, and our word, should hold up for generations."),
]

STEPS3 = [("We look", "A free inspection. We check your chimney, brick and stone, and take photos.", "level", "Build the footing first."),
          ("You choose", "Three written options: repair, restore or rebuild. You pick what's right.", "clipboard", "Stay plumb."),
          ("We build", "The mason who priced your job does your job, and leaves it clean.", "trowel", "Sign every wall.")]

# ------------------------------------------------------------------ LAYOUT
def nav(active=""):
    def cur(p): return ' aria-current="page"' if p == active else ""
    svc_links = "".join(f'<a href="{s["slug"]}.html"{cur(s["slug"])}>{esc(s["nav"])}<small>{esc(s["navsub"])}</small></a>' for s in MENU_SERVICES)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="hdr">
 <div class="topbar"><div class="hdr-in"><span class="motto">{esc(C['motto'])}</span><span class="tb-r"><span class="tb-area">Linfield, PA · Montgomery · Bucks · Lehigh · Berks</span><a href="{SMS}" data-track="text_topbar">Text {esc(C['phone'])}</a></span></div></div>
 <div class="mainbar"><div class="hdr-in">
  {lockup(light=True)}
  <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  <nav class="nav" id="nav" aria-label="Main">
   <div class="dd"><button class="navbtn" aria-expanded="false">Services <svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>
    <div class="dd-menu">{svc_links}</div></div>
   <a href="our-work.html"{cur("our-work")}>Our work</a>
   <a href="our-craft.html"{cur("our-craft")}>Our craft</a>
   <a href="masonry-cost-guide.html"{cur("cost")}>Cost guide</a>
   <a href="service-areas.html"{cur("areas")}>Service areas</a>
   <a href="trade-partners.html"{cur("partners")}>For the trades</a>
   <a class="btn btn-primary nav-cta" href="{BOOK}">Free inspection</a>
  </nav>
  <div class="lp-hdr"><a class="btn btn-ghost" href="{SMS}" data-track="text_header">Text {esc(C['phone'])}</a><a class="btn btn-primary" href="#claim">Get my price</a></div>
 </div></div>
 <div class="course" aria-hidden="true"></div>
</header>"""

def footer():
    svc = "".join(f'<li><a href="{s["slug"]}.html">{esc(s["nav"])}</a></li>' for s in MENU_SERVICES)
    towns = "".join(f'<li><a href="{t["slug"]}.html">{esc(t["name"])}</a></li>' for t in TOWNS if t.get("hub"))
    towns += '<li><a href="service-areas.html">All towns we serve</a></li>'
    return f"""<footer class="ftr">
 <div class="course" aria-hidden="true"></div>
 <div class="wrap">
  <div class="ftr-top">{lockup()}<p class="ftr-motto">{esc(C['motto'])}.</p><a class="btn btn-primary" href="{BOOK}">Free inspection</a></div>
  <div class="ftr-grid">
   <div><h4>Contact</h4><ul>
    <li><a href="{SMS}">Text {esc(C['phone'])}</a> · <a href="tel:{TEL}">Call</a></li><li><a href="mailto:{esc(C['email'])}">{esc(C['email'])}</a></li>
    <li><a href="{MAPS}" rel="noopener"><address>{esc(C['street'])}<br>{esc(C['city'])}, {esc(C['region'])} {esc(C['zip'])}</address></a></li>
    <li class="plain">{esc(C['hours'])}</li></ul></div>
   <div><h4>Services</h4><ul>{svc}</ul></div>
   <div><h4>Service areas</h4><ul>{towns}</ul></div>
   <div><h4>Company</h4><ul>
    <li><a href="our-work.html">Our work</a></li><li><a href="our-craft.html">Our craft</a></li><li><a href="masonry-cost-guide.html">Cost guide</a></li>
    <li><a href="free-masonry-inspection.html">Free inspection</a></li><li><a href="trade-partners.html">For the trades</a></li></ul></div>
  </div>
  <div class="ftr-base"><span>© <span id="yr">{YEAR}</span> {esc(C['brand'])}</span><span>Family owned · Insured · Based in Linfield, Montgomery County · <a href="privacy.html">Privacy</a> · <a href="photo-credits.html">Photo credits</a></span></div>
 </div>
</footer>
<div class="callbar"><a class="btn btn-primary" href="{SMS}" data-track="text_bar">Text us</a><a class="btn btn-ghost not-lp" href="{BOOK}">Free inspection</a><a class="btn btn-ghost lp-only" href="#claim">Get my price</a></div>"""

def business_schema():
    areas = [{"@type": "City", "name": f"{t['name']}, PA"} for t in TOWNS if not t.get("hub")]
    areas += [{"@type": "AdministrativeArea", "name": n} for n in ("Montgomery County, PA", "Bucks County, PA", "Lehigh County, PA", "Berks County, PA")]
    d = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": C["site_url"] + "/#business",
         "name": C["brand"], "slogan": C["motto"], "url": C["site_url"] + "/", "telephone": TEL, "email": C["email"],
         "image": C["site_url"] + "/assets/img/og.jpg", "logo": C["site_url"] + "/assets/img/logo.svg",
         "description": "Family-owned masonry based in Linfield, Montgomery County, PA: chimney repair and rebuilds, brick and lime mortar repointing, and stone veneer installation and repair across Montgomery, Bucks, Lehigh and Berks County.",
         "address": dict({"@type": "PostalAddress", "streetAddress": C["street"], "addressLocality": C["city"], "addressRegion": C["region"],
                          "addressCountry": "US"}, **({"postalCode": C["zip"]} if C["zip"] else {})),
         "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                                        "opens": C["opens"], "closes": C["closes"]}],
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

NOINDEX = {"404.html", "thank-you.html"}   # kept out of search results and the sitemap (the ad landing pages join it below)

def gtag_snippet():
    """The Google Ads tag (gtag.js), as Google gives it, plus the phone-tap conversion when one is set."""
    if not C["gads_id"]:
        return ""
    call = f"window.lmAdsCall='{C['gads_call']}';" if C["gads_call"] else ""
    return (f'<script async src="https://www.googletagmanager.com/gtag/js?id={C["gads_id"]}"></script>\n'
            f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());"
            f"gtag('config','{C['gads_id']}');{call}</script>\n")

def page(path, title, desc, body, active="", schemas=(), preload=""):
    canon = C["site_url"] + "/" + ("" if path == "index.html" else path)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.classList.add('js')</script>
{'<meta name="robots" content="noindex, nofollow">' + chr(10) if C["prelaunch"] else '<meta name="robots" content="noindex, follow">' + chr(10) if path in NOINDEX else ""}{'<base href="/">' + chr(10) if path == "404.html" else ""}<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{esc(C['brand'])}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{C['site_url']}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1A1817">
{gtag_snippet()}<link rel="icon" href="favicon.ico" sizes="32x32"><link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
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
    return f'<div class="shead rv{" center" if center else ""}"><p class="label">{esc(label)}</p><h2>{title}</h2><span class="mline" aria-hidden="true"><i></i></span>{l}</div>'

def faq_block(faqs, title="Common questions", dark=False, sid=""):
    items = "".join(f'<details><summary>{esc(q)}</summary><div class="a">{a}</div></details>' for q, a in faqs)
    return f"""<section class="band {'stone' if dark else 'light'}"{f' id="{sid}"' if sid else ''}><div class="wrap narrow">
 {section_head("Questions", title)}<div class="faq rv">{items}</div></div></section>"""

def cta(title="Book a free masonry inspection", lede="We'll take a look, take photos and give you three written options. No cost, no pressure."):
    return f"""<section class="band keycta"><div class="wrap">
 <div class="rv"><p class="label">Free inspection</p><h2>{esc(title)}</h2><p class="lede">{esc(lede)}</p>
 <div class="btns"><a class="btn btn-primary" href="{BOOK}">Book your free inspection</a><a class="btn btn-ghost" href="{SMS}">Text {esc(C['phone'])}</a></div>
 <p class="alt-call"><b>{OWNER_TEXT}</b> Rather talk? Call <a href="tel:{TEL}">{esc(C['phone'])}</a>, {esc(C['hours'])}.</p></div>
 <div class="bench" aria-hidden="true">{art.level("inkline b-level")}{art.brick("inkline b-brick")}{art.trowel("inkline b-trowel")}</div>
</div></section>"""

def service_cards(slugs=None):
    return "".join(f"""<a class="svc rv" href="{s['slug']}.html"><div class="svc-img">{img(s['img'], sizes="(max-width: 620px) 100vw, (max-width: 960px) 50vw, 400px")}</div>
 <div class="svc-body"><h3>{esc(s['name'])}</h3><p>{esc(s['card'])}</p><span class="more">Learn more <span class="arrow">→</span></span></div></a>"""
        for s in [SVC[x] for x in (slugs or [x["slug"] for x in MENU_SERVICES])])

def steps3():
    return '<ol class="course3">' + "".join(
        f'<li class="rv">{art.TOOLS[t]("tall" if t == "clipboard" else "")}<span class="num">{ROMAN[i]}</span><h3>{esc(h)}</h3><p>{esc(p)}</p><p class="val">{esc(v)}</p></li>'
        for i, (h, p, t, v) in enumerate(STEPS3)) + "</ol>"

def materials():
    return '<ul class="spec">' + "".join(
        f'<li class="rv"><div class="spec-art">{art.TOOLS[k]()}</div><div><span class="spec-no">NO. {ROMAN[i]}</span><h3>{esc(n)}</h3><p>{esc(t)}</p></div></li>'
        for i, (n, k, t) in enumerate(MATERIALS)) + "</ul>"

def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{CHECK}<span>{esc(i)}</span></li>" for i in items) + "</ul>"

def finchip(href="#financing"):
    return (f'<a class="finchip" href="{href}"><b>{esc(C["fin_rate"])}</b><span>financing for {esc(C["fin_term"])}</span>'
            f'<small>with approved credit</small></a>')

def fin_band(sid="financing", lede="Masonry problems grow while they wait. Fix it now, before water does more damage, and spread the cost over two years."):
    return f"""<section class="band finband" id="{sid}"><div class="wrap fin-in">
 <div class="fin-badge rv" aria-hidden="true"><span class="fin-top">Financing</span><b>{esc(C['fin_rate'])}</b><span class="fin-term">for {esc(C['fin_term'])}</span></div>
 <div class="rv"><p class="label">Pay over time</p><h2>{esc(FIN_LINE)}</h2><p class="lede">{esc(lede)}</p><p class="fine">{esc(C['fin_fine'])}</p></div>
 <div class="fin-btns rv"><a class="btn btn-primary" href="{BOOK}">Book a free inspection</a><a class="btn btn-ghost" href="{sms("Hi, I have a question about 0% financing. ")}">Text about financing</a></div>
</div></section>"""

def fincard():
    return f"""<div class="fincard rv"><div class="fc-num" aria-hidden="true">{esc(C['fin_rate'])}</div><div>
 <h3>{esc(FIN_LINE)}</h3><p>Fix it now, before the damage spreads, and pay over two years.</p><p class="fine">{esc(C['fin_fine'])}</p>
 <a class="textlink" href="{BOOK}">Ask at your free inspection <span class="arrow">→</span></a></div></div>"""

XMARK = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5.5 5.5l9 9M14.5 5.5l-9 9" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>'
def flags(items):
    return '<ul class="flags">' + "".join(f"<li>{XMARK}<span>{rich(i)}</span></li>" for i in items) + "</ul>"

def phero(h1, lede, crumbs, photo, buttons=True, fin=None, extra=""):
    cr = '<span aria-hidden="true">/</span>'.join(f'<a href="{u}">{esc(n)}</a>' if u else f'<span>{esc(n)}</span>' for n, u in crumbs)
    b = f'<div class="btns"><a class="btn btn-primary" href="{BOOK}">Free inspection</a><a class="btn btn-ghost" href="{SMS}">Text {esc(C["phone"])}</a></div>' if buttons else ""
    if fin: b += finchip(fin)
    b += extra
    return f"""<section class="phero"><div class="wrap phero-grid">
 <div><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav><h1>{h1}</h1><p class="lede">{esc(lede)}</p>{b}</div>
 <div class="phero-img">{img(photo, eager=True)}</div></div></section>"""

def inspection_form(partner=False):
    opts = "".join(f'<label><input type="checkbox" name="service" value="{esc(s["nav"])}"> {esc(s["nav"])}</label>' for s in MENU_SERVICES)
    who = ('<div><label for="f-role">You are a</label><select id="f-role" name="role" required><option value="">Choose one</option>'
           '<option>Chimney sweep</option><option>Home inspector</option><option>Moisture tester</option><option>Realtor</option><option>Roofer</option><option>Other</option></select></div>'
           if partner else '<div><label for="f-town">Town</label><input id="f-town" name="town" autocomplete="address-level2" placeholder="e.g. Lansdale" required></div>')
    # A coupon opened from the home page (?code=THANKS10) rides along with the request. site.js accepts only these codes.
    codes = {THANKS["code"]: f'{THANKS["big"]} {THANKS["sub"]}'}
    coupon = ("" if partner else
              f'\n <input type="hidden" name="offer_code" id="f-coupon" value="" data-end="{OFFER_END.isoformat()}" data-codes="{esc(json.dumps(codes))}">'
              f'\n <p class="coupon-note full" id="f-coupon-note" hidden></p>')
    thanks = "" if partner else ' data-thanks="thank-you.html?form=inspection"'
    # How to reply, and when suits them for the visit (optional). site.js fills the day list with the next ten weekdays.
    when = ("" if partner else
            '\n <fieldset class="full reach"><legend>How should we reach you?</legend><div class="opts">'
            + "".join(f'<label><input type="radio" name="contact_pref" value="{v}"{" checked" if v == "Text" else ""}> {v} me</label>' for v in ("Text", "Call", "Email"))
            + '</div></fieldset>'
            f'\n <div><label for="f-day">Preferred day (optional)</label><select id="f-day" name="pref_day" data-days="10">{DAY_OPTS}</select></div>'
            f'\n <div><label for="f-time">Preferred time (optional)</label><select id="f-time" name="pref_time">{TIME_OPTS}</select></div>')
    return f"""<form class="form" data-endpoint="{esc(C['form_endpoint'])}" data-phone="{esc(C['phone'])}"{thanks} novalidate>
 <div><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
 <div><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
 <div><label for="f-email">Email (optional)</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
 {who}{when}
{coupon}
 <div class="full"><label>What needs a look?</label><div class="opts">{opts}</div></div>
 <div class="full"><label for="f-msg">{'Address and deadline' if partner else 'What are you seeing? (optional)'}</label><textarea id="f-msg" name="message" placeholder="{'Address, closing date, what the report flagged' if partner else 'Cracked chimney cap, leak in the attic, loose step…'}"></textarea></div>
 <div class="full"><button class="btn btn-primary" type="submit">{'Send the job' if partner else 'Request my free inspection'}</button>
 <p class="form-note">{'We reply within one business day.' if partner else 'We reply within one business day to confirm a time.'}</p></div>
 <div class="form-status" role="status" aria-live="polite"></div>
</form>"""

DAY_OPTS = '<option value="">Any weekday works</option>'
TIME_OPTS = '<option value="">Any time</option><option>Morning (8–11am)</option><option>Midday (11am–2pm)</option><option>Afternoon (2–5:30pm)</option>'

# ------------------------------------------------------------------ PAGES
def county_list(link_hubs=True):
    rows = []
    for key in ("montgomery", "bucks", "lehigh", "berks"):
        hub = COUNTY_HUB[key]
        towns = [t for t in TOWNS if not t.get("hub") and t["ckey"] == key]
        links = ", ".join(f'<a href="{t["slug"]}.html">{esc(t["name"])}</a>' for t in towns) or esc(hub["county"])
        tag = "<small>home base</small>" if key == "montgomery" else ""
        rows.append(f'<div class="cl{" home" if key == "montgomery" else ""}"><h3><a href="{hub["slug"]}.html">{esc(hub["name"])}</a>{tag}</h3><p>{links}</p></div>')
    return '<div class="counties">' + "".join(rows) + "</div>"

def coupon_band():
    """Every offer from the ad landing pages, as tear-off coupons on the home page. Each links to its landing page
    with that offer picked; the thank-you discount shows once and links to the inspection form. Left out once OFFER_END has passed; site.js also hides it then, in case no rebuild runs."""
    if datetime.date.today() > OFFER_END:
        return ""
    end = OFFER_END.strftime("%b %-d, %Y")
    def coupon(L, k, o):
        return (f'<a class="coupon" href="{L["slug"]}.html#offer-{k}"><span class="cp-main"><span class="t-tag">{esc(o["tag"])}</span>'
                f'<span class="cp-big">{esc(o["big"])}</span><span class="cp-sub">{esc(o["sub"])}</span><span class="cp-terms">{esc(o["terms"])}</span></span>'
                f'<span class="cp-stub"><span class="cp-code">{esc(o["code"])}</span><span class="cp-claim">Claim <span class="arrow">→</span></span></span></a>')
    groups = "".join(
        f'<div class="cgroup rv"><div class="cg-head"><h3>{esc(L["name"])}</h3><a href="{L["slug"]}.html">Details <span class="arrow">→</span></a></div>'
        f'<div class="cg-list">{"".join(coupon(L, k, o) for k, o in L["offers"].items() if k != "thanks")}</div></div>' for L in OFFER_PAGES)
    # The thank-you discount is the same on every page, so it shows once, for any job, and claims through the inspection form.
    t = THANKS
    thanks = (f'<div class="cthanks rv"><div class="cg-head"><h3>Any masonry job</h3><a href="free-masonry-inspection.html">Free inspection <span class="arrow">→</span></a></div>'
              f'<a class="coupon wide" href="free-masonry-inspection.html?code={t["code"]}#request"><span class="cp-main"><span class="t-tag">{esc(t["tag"])}</span>'
              f'<span class="cp-big">{esc(t["big"])}</span><span class="cp-sub">{esc(t["sub"])}</span><span class="cp-terms">{esc(t["terms"])}</span></span>'
              f'<span class="cp-stub"><span class="cp-code">{esc(t["code"])}</span><span class="cp-claim">Claim <span class="arrow">→</span></span></span></a></div>')
    return f"""<section class="band coupons" id="coupons" data-offer-end="{OFFER_END.isoformat()}">
 <div class="wrap">{section_head("This winter only", "Coupons and winter booking bonuses", f"Book by {end} and pick one coupon for your job. Tap a coupon to claim it online, or text us the code. It's written onto your price.")}
  <div class="cgroups">{groups}</div>
  {thanks}
  <p class="c-fine">One coupon per job. Book by {end}. Text <a href="{sms("Hi, I'd like to use coupon code ")}">{esc(C['phone'])}</a> with the code, or tap a coupon to claim it online.</p>
 </div>
</section>"""

HERO = W["stone-arch-entry-front-door"]   # the home page photo; remake og.jpg (1200x630) from it when it changes

def build_home():
    prices = "".join(f'<li><span>{esc(a)}</span><b>{esc(b)}</b></li>' for a, b in HOME_PRICES)
    picks = "".join(f'<a class="pick" href="{u}"><span class="ic">{PICK_ICONS[i]}</span><span class="t">{esc(t)}</span><span class="arrow" aria-hidden="true">→</span></a>' for i, t, u in PICKS)
    gal = [k for k in GALLERY if os.path.exists(os.path.join(HERE, f"assets/img/{k}.jpg"))]
    gal_html = "".join(f'<figure class="rv">{img(k, sizes="(max-width: 760px) 50vw, 600px" if n == 0 else "(max-width: 760px) 50vw, 300px")}'
                       f'<figcaption><b>{esc(PHOTOS[k][1])}</b><span>{esc(PHOTOS[k][5])}</span></figcaption></figure>' for n, k in enumerate(gal))
    trust = "".join(f"<li>{t}</li>" for t in ("Free inspection with photos", "Firm written price", esc(FIN_LINE), "Family owned &amp; insured"))
    cards = MENU_SERVICES
    def card(s):
        return service_cards([s["slug"]])
    wall = ("".join(card(c) for c in cards[:4])
            + f'<div class="closer rv" aria-hidden="true">{art.plumb("chalk")}</div>'
            + "".join(card(c) for c in cards[4:7])
            + f'<div class="closer trw rv" aria-hidden="true">{art.trowel("chalk")}</div>'
            + f'<a class="bcta wide rv" href="{BOOK}">{art.level("chalk")}<div><h3>Not sure what you need?</h3><p>That is what the free inspection is for. We look, take photos and tell you plainly.</p></div><span class="more">Book a free inspection <span class="arrow">→</span></span></a>')
    body = f"""
<section class="hero" aria-label="Introduction">
 <div class="wrap">
  <div class="hero-grid">
   <div class="hero-copy">
    <p class="kicker">Family-owned masonry · Linfield, PA</p>
    <h1>Chimney, brick &amp; stone masonry in <span class="hl">Montgomery County</span></h1>
    <p class="motto-line">Made to be leaned on.</p>
    <p class="lede">We repair chimneys, repoint brick and rebuild stone on homes across Montgomery County, and in Bucks, Lehigh and Berks County too. The mason who looks at your house is the mason who does the work.</p>
    <div class="btns"><a class="btn btn-primary" href="{BOOK}">Get a free inspection</a><a class="btn btn-ghost" href="{SMS}">Text {esc(C['phone'])}</a></div>
    <ul class="trust">{trust}</ul>
   </div>
   <figure class="hero-photo">{img(HERO, eager=True)}
    {art.stamp(mark(84, light=True))}
    <div class="hero-tool" aria-hidden="true">{art.trowel()}</div>
    <figcaption>{esc(PHOTOS[HERO][1])}, {esc(PHOTOS[HERO][5])}</figcaption></figure>
  </div>
  <div class="picker"><p class="picker-q">What needs fixing?</p><div class="picks">{picks}</div></div>
 </div>
</section>
<div class="rule-band">{art.folding_rule()}</div>
{coupon_band()}
<section class="band" id="services">
 <div class="wrap">{section_head("What we do", "Our services", "Chimneys, mortar and stone. The work that takes real skill, laid course by course.")}
  <div class="wall">{wall}</div>
  <p class="also rv">Cracked brick above a window or door? It's often a rusting steel lintel. See <a href="lintel-repair.html">lintel repair and replacement</a>.</p></div>
</section>

<section class="band light">
 <div class="wrap">{section_head("How it works", "Simple from start to finish")}
  {steps3()}</div>
</section>

<section class="band">
 <div class="wrap split mats-split">
  <figure class="rv mat-photo">{img("trowel-mortar", sizes="(max-width: 860px) 100vw, 560px")}<figcaption>The tool every wall starts with.</figcaption></figure>
  <div class="rv">{section_head("Quality materials", "What goes into the wall matters", "A family name is on every wall, so we use the right materials for your house and take our time.")}
   {materials()}
   <a class="textlink" href="our-craft.html" style="margin-top:14px">How we work <span class="arrow">→</span></a></div>
 </div>
</section>

<section class="band light">
 <div class="wrap">{section_head("Our work", "Recent jobs in Montgomery County", "Stone veneer, fireplaces and chimneys we've built for homeowners around Linfield. Every photo is our own work.")}
  <div class="collage">{gal_html}</div>
  <a class="textlink rv" href="our-work.html" style="margin-top:22px">See all our work <span class="arrow">→</span></a>
 </div>
</section>

<section class="band tight">
 <div class="wrap costmini">
  <div class="rv"><p class="label">Cost guide</p><h2>What does masonry cost?</h2><p class="muted">A few typical prices in our area. Every inspection comes with a firm written price.</p>
   <a class="textlink" href="masonry-cost-guide.html">See the full cost guide <span class="arrow">→</span></a></div>
  <div class="est rv"><div class="est-head"><span>Estimate</span><span>typical prices, 2026</span></div><ul class="pricelist">{prices}</ul>
   <p class="est-foot">Yours is written down before we start.</p></div>
 </div>
</section>
{fin_band()}

<section class="band light">
 <div class="wrap areas">
  <div class="areas-map rv">{art.county_map(links=COUNTY_LINKS)}</div>
  <div class="rv">{section_head("Where we work", "Montgomery County is home", "We're based on Main Street in Linfield. Most of our work is in Montgomery County, with jobs in Bucks, Lehigh and Berks County too.")}
   {county_list()}
   <a class="textlink" href="service-areas.html" style="margin-top:10px">All service areas <span class="arrow">→</span></a></div>
 </div>
</section>

{faq_block(HOME_FAQ, dark=True)}
{cta()}
"""
    return page("index.html", "Masonry Contractor in Montgomery County, PA | Lomonaco Masonry",
                "Family-owned masonry in Linfield, PA. Chimney repair, repointing and stone work in Montgomery County, plus Bucks, Lehigh and Berks. Free inspection.",
                body, schemas=[business_schema(), faq_schema(HOME_FAQ)],
                preload='<link rel="preload" as="image" href="assets/img/mont-pottsgrove.jpg" imagesrcset="assets/img/mont-pottsgrove-800.jpg 800w, assets/img/mont-pottsgrove.jpg 1600w" imagesizes="(max-width: 860px) 100vw, 50vw">\n')

def build_service(s):
    nav_l = s["nav"].split(" (")[0]
    steps = "".join(f'<div class="step4 rv"><span class="num">{ROMAN[i-1]}</span><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for i, (h, p) in enumerate(s["steps"], 1))
    rel = s.get("related") or [x["slug"] for x in MENU_SERVICES if x["slug"] != s["slug"]][:3]
    glance = "".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in s["glance"])
    toc_items = [(t["id"], t["h"]) for t in s["learn"]] + [("options", "Your options"), ("process", "How we do it"), ("hiring", "Hiring a mason"),
                 ("cost", "Cost and financing"), ("care", "Making it last"), ("faq", "Questions")]
    toc = "".join(f'<li><a href="#{i}">{esc(h)}</a></li>' for i, h in toc_items)
    def topic(t):
        out = f'<div class="topic rv" id="{t["id"]}"><h2>{esc(t["h"])}</h2>'
        out += "".join(f"<p>{rich(x)}</p>" for x in t.get("p", []))
        if t.get("list"): out += '<ul class="pl">' + "".join(f"<li>{rich(x)}</li>" for x in t["list"]) + "</ul>"
        if t.get("terms"): out += '<dl class="terms">' + "".join(f"<div><dt>{esc(a)}</dt><dd>{rich(b)}</dd></div>" for a, b in t["terms"]) + "</dl>"
        out += "".join(f"<p>{rich(x)}</p>" for x in t.get("p2", []))
        return out + "</div>"
    opts = "".join(f'<div class="opt rv"><span class="num">{ROMAN[i]}</span><h3>{esc(n)}</h3><p class="when">Best when: {esc(w)}</p><p>{esc(d)}</p></div>'
                   for i, (n, w, d) in enumerate(s["options"]))
    opt_title, opt_lede = s.get("options_head", ("Repair, restore or rebuild?",
        "Your inspection comes with written options like these, so you can choose what fits your house and your budget."))
    drivers = "".join(f"<li>{esc(d)}</li>" for d in s["cost_drivers"])
    tips = "".join(f"<li>{rich(t)}</li>" for t in s["care"])
    near = "".join(f'<a class="chip" href="{t["slug"]}.html">{esc(t["name"])}</a>' for t in TOWNS if t.get("hub"))
    near += "".join(f'<a class="chip" href="{t["slug"]}.html">{esc(t["name"])}</a>' for t in TOWNS if not t.get("hub"))
    faqs = s["faqs"]
    body = phero(esc(s["h1"]), s["lede"], [("Home", "index.html"), (s["nav"], "")], s["img"], fin="#cost")
    body += f"""
<section class="band light tight"><div class="wrap"><p class="label rv">At a glance</p><dl class="glance rv">{glance}</dl></div></section>
<section class="band"><div class="wrap split even">
 <div class="rv"><p class="label">{'Good to know' if s.get('signs_title') else 'Signs to look for'}</p><h2>{esc(s.get('signs_title', 'Do you need this?'))}</h2>
  <p class="muted">Not sure? A free inspection answers it, with photos of what we find.</p></div>
 <div class="rv">{checks(s['signs'])}</div>
</div></section>
{work_grid(SVC_WORK.get(s["slug"], []), title=f"{esc(nav_l)}: recent jobs") if len(SVC_WORK.get(s["slug"], [])) >= 2 else ""}
<section class="band light"><div class="wrap guide">
 <aside class="toc" aria-label="On this page"><p class="label">On this page</p><ol>{toc}</ol><div class="toc-art" aria-hidden="true">{art.TOOLS[s['tool']]()}</div></aside>
 <article class="prose">
  <div class="rv"><p class="label">A homeowner's guide</p><p class="lede">{esc(s['intro'])}</p>
  <div class="callout"><p class="label">Worth knowing</p><p>{esc(s['good'])}</p></div></div>
  {"".join(topic(t) for t in s["learn"])}
  <div class="tipnote rv"><p class="label">Try this at home</p><p>{esc(s['tip'])}</p></div>
 </article>
</div></section>
<section class="band" id="options"><div class="wrap">{section_head("Your options", esc(opt_title), opt_lede)}<div class="g3">{opts}</div></div></section>
<section class="band light" id="process"><div class="wrap">{section_head("Our process", "How we do it")}<div class="g4">{steps}</div></div></section>
<section class="band" id="hiring"><div class="wrap">{section_head("Hiring a mason", "Questions to ask before you hire anyone", "A good mason is glad to answer these. Ask us, and ask anyone else you're talking to.")}
 <div class="split even hire"><div class="rv"><h3>Ask</h3>{checks(s['ask'])}</div><div class="rv"><h3>Watch out for</h3>{flags(s['flags'])}</div></div></div></section>
<section class="band light" id="cost"><div class="wrap">{section_head("Cost and financing", "What it costs, and how to pay for it", "Every inspection comes with a firm written price, so you know the number before we start.")}
 <div class="split even costfin">
  <div class="rv pricecard"><span>{esc(s['cost'][0])}</span><b>{esc(s['cost'][1])}</b><p class="pc-sub">What moves the price</p><ul class="dots">{drivers}</ul>
   <a class="textlink" href="masonry-cost-guide.html">See the full cost guide <span class="arrow">→</span></a></div>
  {fincard()}
 </div></div></section>
<section class="band" id="care"><div class="wrap">{section_head("Making it last", "How to make it last", "A little care keeps small problems from turning into big ones.")}<ol class="tips">{tips}</ol></div></section>
{faq_block([(q, rich(a)) for q, a in faqs], title=f"{esc(nav_l)} questions", sid="faq")}
<section class="band tight"><div class="wrap center rv"><p class="label">Where we work</p><h2>{esc(nav_l)} near you</h2><span class="mline" aria-hidden="true"><i></i></span>
 <p class="lede">We're based in Linfield and do this work all over Montgomery County, and in Bucks, Lehigh and Berks County too.</p><div class="chips" style="margin-top:24px">{near}</div></div></section>
<section class="band light"><div class="wrap">{section_head("More services", "Other work we do")}<div class="g3">{service_cards(rel)}</div></div></section>
{cta()}
"""
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"],
              "provider": {"@id": C["site_url"] + "/#business"}, "url": f'{C["site_url"]}/{s["slug"]}.html', "description": s["desc"],
              "areaServed": [f"{t['name']}, PA" for t in TOWNS if not t.get("hub")] + ["Montgomery County, PA", "Bucks County, PA", "Lehigh County, PA", "Berks County, PA"]}
    return page(f'{s["slug"]}.html', s["title"], s["desc"], body, active=s["slug"],
                schemas=[svc_ld, faq_schema([(q, plain(a)) for q, a in faqs]), crumbs_schema([("Home", ""), (s["name"], s["slug"] + ".html")])])

def town_work(t):
    """Three of our own Montgomery County photos on that county's hub and town pages, a different three on each."""
    if t["ckey"] != "montgomery": return ""
    pool = [w[0] for w in WORK]
    i = [x["slug"] for x in TOWNS if x["ckey"] == "montgomery"].index(t["slug"])
    keys = [pool[(i * 3 + j) % len(pool)] for j in range(3)]
    where = "in Montgomery County" if t.get("hub") else f"near {t['name']}"
    return work_grid(keys, title=f"Recent jobs {where}", lede="Jobs we've done for homeowners in Montgomery County. Every photo is our own work.", light=True)

def build_town(t):
    hub = t.get("hub")
    place = t["name"] if hub else f'{t["name"]}, PA'
    near = ", ".join(t["nearby"])
    faqs = t["faqs"] + [
            (f"Do you work in {t['name']}?", f"Yes. We're based in Linfield and work in {t['name']} and nearby {near}."),
            ("How soon can you come out?", "Usually within a week. Faster if a home sale is waiting on it."),
            ("What will it cost?", 'Every job is different. The inspection is free and comes with a firm written price. Our [cost guide](masonry-cost-guide.html) shows typical ranges.'),
            FIN_FAQ]
    others = "".join(f'<a class="chip" href="{x["slug"]}.html">{esc(x["name"])}</a>' for x in TOWNS if x["slug"] != t["slug"])
    lede = (f"Chimney repair, repointing and stone work for homes across {t['name']}." if hub
            else f"Chimney repair, repointing and stone work for homes in {t['name']} and nearby {near}.")
    notes = [n for n in t["notes"] if t["note"][:40] not in n]   # the callout already shows this one
    def svc_link(x):
        return f'<a href="{x}.html">{esc(SVC[x]["nav"].split(" (")[0])}</a>'
    homes = "".join(
        f'<div class="hcard rv"><p class="era">{esc(era)}</p><h3>{esc(h)}</h3><p>{esc(txt)}</p>'
        f'<p class="needs"><span>Usually needs</span>{"".join(svc_link(x) for x in svcs)}</p></div>'
        for h, era, txt, svcs in t["homes"])
    if hub:
        towns = [x for x in TOWNS if not x.get("hub") and x["ckey"] == t["ckey"]]
        tl = "".join(f'<a class="chip" href="{x["slug"]}.html">{esc(x["name"])}</a>' for x in towns)
        cmap = art.county_map(highlight=t["ckey"], links=COUNTY_LINKS)
        map_note = "Linfield, our home base, is marked on the map."
        extra = (f'<p class="label" style="margin-top:28px">Towns with their own page</p><div class="chips" style="justify-content:flex-start">{tl}</div>'
                 if tl else f'<p class="muted" style="margin-top:22px">We work in {esc(t["county"])} and the towns around them.</p>')
    else:
        cmap = art.county_map(highlight=t["ckey"], links=COUNTY_LINKS, places=(), feature=t["feature"])
        map_note = f"{t['name']} and Linfield, our home base, on our sketch map."
        extra = ""
    body = phero(f"Masonry in {esc(place)}", lede,
                 [("Home", "index.html"), ("Service areas", "service-areas.html"), (t["name"], "")], t["photo"], fin="#financing")
    body += f"""
<section class="band light"><div class="wrap split even">
 <div class="rv"><p class="label">{esc(t['county'])}</p><h2>Homes in {esc(t['name'])}</h2><span class="mline" aria-hidden="true"><i></i></span>
  <p class="lede" style="margin-top:22px">{esc(t['intro'])}</p></div>
 <div class="rv prose">{"".join(f"<p>{rich(x)}</p>" for x in t["local"])}<div class="callout"><p class="label">Local note</p><p>{esc(t['note'])}</p></div></div>
</div></section>
<section class="band"><div class="wrap">{section_head("Local homes", f"What we see on {esc(t['name'])} homes", "Every age of house needs its own kind of care. Here's what we usually find, and the work that fits.")}
 <div class="g3">{homes}</div></div></section>
<section class="band light"><div class="wrap areas">
 <div class="areas-map rv">{cmap}<p class="note">{esc(map_note)} A sketch, not to scale.</p></div>
 <div class="rv">{section_head("Good to know", f"Masonry in {esc(t['name'])}: local notes")}{checks(notes)}{extra}</div>
</div></section>
<section class="band"><div class="wrap">{section_head("Most requested", f"What we do most in {esc(t['name'])}", "Each service page has a homeowner's guide: warning signs, your options, costs and questions to ask.")}<div class="g3">{service_cards(t['work'])}</div>
 <p class="also rv">Also in {esc(t['name'])}: <a href="lintel-repair.html">lintel repair</a> for cracked brick above windows and doors, and <a href="indoor-stone-fireplaces.html">indoor stone fireplaces</a>.</p></div></section>
{town_work(t)}
{fin_band(lede=f"Homeowners in {t['name']} can fix it now, before water does more damage, and spread the cost over two years.")}
{faq_block([(q, rich(a)) for q, a in faqs], title=f"Masonry questions from {esc(t['name'])}")}
<section class="band tight"><div class="wrap center rv"><p class="label">Nearby</p><h2>Other areas we serve</h2><span class="mline" aria-hidden="true"><i></i></span>
 <p class="lede" style="margin-top:18px">Near {esc(t['name'])}, we also work in {esc(near)}.</p><div class="chips" style="margin-top:24px">{others}</div></div></section>
{cta(title=f"Free inspection in {t['name']}")}
"""
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": f"Masonry in {place}", "serviceType": "Masonry contractor",
              "provider": {"@id": C["site_url"] + "/#business"}, "url": f'{C["site_url"]}/{t["slug"]}.html',
              "areaServed": {"@type": "AdministrativeArea" if hub else "City", "name": place if hub else f'{t["name"]}, PA'},
              "description": f"Chimney repair, brick and lime mortar repointing, stone veneer and steps for homes in {place}."}
    return page(f'{t["slug"]}.html', f"Masonry Contractor in {place if place.endswith('PA') else place + ', PA'} | Lomonaco Masonry",
                f"Family-owned masonry from Linfield, PA serving {place}: chimney repair, repointing, stone veneer and steps. Free inspection, 0% financing.",
                body, active="areas", schemas=[svc_ld, faq_schema([(q, plain(a)) for q, a in faqs]),
                                                crumbs_schema([("Home", ""), ("Service areas", "service-areas.html"), (t["name"], t["slug"] + ".html")])])

def build_areas():
    body = phero("Where we work", "Based in Linfield, working all over Montgomery County, and in Bucks, Lehigh and Berks County too.",
                 [("Home", "index.html"), ("Service areas", "")], "mont-pottsgrove", buttons=False)
    body += f"""
<section class="band light"><div class="wrap areas">
 <div class="areas-map rv">{art.county_map(links=COUNTY_LINKS, places=("Lansdale", "Collegeville", "Pottstown", "Doylestown", "Perkasie", "Allentown", "Emmaus", "Reading", "Boyertown"))}<p class="note">A sketch map, not to scale. Tap a county to see more.</p></div>
 <div class="rv">{section_head("Four counties", "Montgomery County is home", f"Our home base is {esc(ADDRESS)}. We keep our jobs close to home, so we spend the day on your wall, not in traffic.")}
  {county_list()}</div>
</div></section>
{fin_band()}
{cta()}
"""
    return page("service-areas.html", "Masonry Service Areas in Southeastern PA | Lomonaco Masonry",
                "Based in Linfield, PA, serving Montgomery County (Limerick, Royersford, Pottstown, Collegeville, Lansdale, Souderton) plus Bucks, Lehigh and Berks County.",
                body, active="areas", schemas=[crumbs_schema([("Home", ""), ("Service areas", "service-areas.html")])])

def build_cost():
    def label(a):
        u = PRICE_LINKS.get(a)
        return f'<a href="{u}.html">{esc(a)}</a>' if u else esc(a)
    rows = "".join(f'<li><span>{label(a)}</span><b>{esc(b)}</b></li>' for a, b in PRICE_TABLE)
    drivers = [("Height and access", "Tall chimneys and steep roofs need more safety gear and setup."),
               ("How deep the damage goes", "Worn mortar is a repoint. Loose brick can mean a rebuild."),
               ("Matching", "Matching old brick, stone or mortar color takes more time."),
               ("Time of year", "Mortar needs warmth to cure. Spring and early summer are easiest to schedule.")]
    dr = "".join(f'<div class="step4 rv"><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for h, p in drivers)
    faqs = [("Why do your prices look higher than what I see online?", "Online averages include lots of small patch jobs in cheaper areas. Proper restoration on older homes takes more time and skill, and it lasts far longer."),
            ("Is there a minimum?", "Yes, $750."),
            FIN_FAQ,
            ("Will the price change once you start?", "Your written price is the price. If we uncover hidden damage, we stop, show you photos and agree on any change in writing first.")]
    body = phero("Masonry cost guide", "Typical prices for masonry work in Southeastern Pennsylvania. Your free inspection comes with a firm written price.",
                 [("Home", "index.html"), ("Cost guide", "")], "repoint", fin="#financing")
    body += f"""
<section class="band light"><div class="wrap narrow">
 {section_head("2026 prices", "Typical costs in our area", "These are ranges for work done properly. Your home may fall above or below.")}
 <ul class="pricelist big rv">{rows}</ul>
 <p class="note rv" style="margin-top:18px">$750 minimum job · {esc(FIN_LINE)}, with approved credit</p>
</div></section>
{fin_band(lede="A firm written price, then a way to pay for it. Fix the problem now, before it grows, and spread the cost over two years.")}
<section class="band"><div class="wrap">{section_head("What changes the price", "Four things that matter")}<div class="g4">{dr}</div></div></section>
{faq_block(faqs)}
{cta(title="Get your firm price, free")}
"""
    return page("masonry-cost-guide.html", "Masonry Cost Guide for SE PA (2026) | Lomonaco Masonry",
                "What chimney repair, repointing, lime mortar and stone veneer work cost in Montgomery, Bucks, Berks and Lehigh County, PA, and what changes the price.",
                body, active="cost", schemas=[faq_schema(faqs), crumbs_schema([("Home", ""), ("Cost guide", "masonry-cost-guide.html")])])

def build_work():
    """The Our Work page: every photo in WORK, by group. New photos in WORK appear here on the next build."""
    groups, n = "", 0
    for g in WORK_GROUPS:
        keys = [w[0] for w in WORK if w[3] == g]
        if not keys: continue
        n += 1
        figs = "".join(f'<figure class="rv"><a href="assets/img/{k}.jpg">{img(k, sizes="(max-width: 620px) 100vw, (max-width: 960px) 50vw, 400px")}</a>'
                       f'<figcaption><b>{esc(PHOTOS[k][1])}</b><span>{esc(PHOTOS[k][5])}</span></figcaption></figure>' for k in keys)
        groups += f'<section class="band{" light" if n % 2 == 0 else ""}"><div class="wrap">{section_head(f"{len(keys)} photo" + ("s" if len(keys) != 1 else ""), esc(g))}<div class="wgrid">{figs}</div></div></section>\n'
    body = phero("Our work", "Stone veneer, fireplaces and chimneys we've built for homeowners in Montgomery County. Every photo here is our own job.",
                 [("Home", "index.html"), ("Our work", "")], W["stacked-stone-veneer-gable-wall"])
    body += groups + cta(title="Want work like this on your house?", lede="Book a free inspection. We'll look, take photos and give you three written options. No cost, no pressure.")
    gallery_ld = {"@context": "https://schema.org", "@type": "ImageGallery", "name": "Lomonaco Masonry project photos", "url": f'{C["site_url"]}/our-work.html',
                  "image": [{"@type": "ImageObject", "contentUrl": f'{C["site_url"]}/assets/img/{k}.jpg', "name": cap, "caption": alt,
                             "creator": {"@type": "Organization", "name": C["brand"]}, "creditText": C["brand"],
                             "copyrightNotice": f"© {YEAR} {C['brand']}", "contentLocation": {"@type": "Place", "name": "Montgomery County, PA"}}
                            for k, alt, cap, g in WORK]}
    return page("our-work.html", "Our Work | Montgomery County Masonry Projects | Lomonaco Masonry",
                "Photos of our own masonry jobs in Montgomery County, PA: stone veneer, stone and brick fireplaces, and chimneys. Free inspection.",
                body, active="our-work", schemas=[gallery_ld, crumbs_schema([("Home", ""), ("Our work", "our-work.html")])])

def build_craft():
    vals = "".join(f'<div class="value rv"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in VALUES)
    body = phero("Our craft", "Family is the keystone. It's in our logo, and it's how we run every job.",
                 [("Home", "index.html"), ("Our craft", "")], W["natural-stone-veneer-covered-porch"])
    body += f"""
<section class="band light"><div class="wrap split even">
 <div class="rv"><p class="label">Our story</p><h2>Old-world work, done the right way</h2></div>
 <div class="rv"><p class="lede">Southeastern Pennsylvania is full of brick and stone built by people who knew their trade. A lot of it now gets patched with whatever mortar is in the truck.</p>
 <p class="muted">We do it differently. We match mortar to your brick, build chimney crowns that shed water, and photograph the hidden layers. The mason who prices your job is on your job until it's done.</p></div>
</div></section>
<section class="band"><div class="wrap">{section_head("What we build on", "Our values", center=True)}<div class="g3 values">{vals}</div></div></section>
{work_grid([W[x] for x in ("stone-arch-entry-front-door", "stone-fireplace-raised-hearth", "stacked-stone-veneer-gable-wall")], title="Work we're proud of")}
<section class="band light"><div class="wrap split">
 <div class="rv">{section_head("Quality materials", "The right materials for your house")}<figure class="mat-photo">{img(W["natural-stone-veneer-corner"])}<figcaption>Tight, even joints on a stone corner we laid.</figcaption></figure></div>
 {materials()}</div></section>
{cta()}
"""
    return page("our-craft.html", "Our Craft | Family-Owned Masonry in PA | Lomonaco Masonry",
                "Lomonaco Masonry is family owned. Matched mortar, real stone, proper flashing, and the mason who prices your job on every job.",
                body, active="our-craft", schemas=[crumbs_schema([("Home", ""), ("Our craft", "our-craft.html")])])

CHAT_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4.5h16v11.5H10l-6 4.5z"/><path d="M8 9h8M8 12h5"/></svg>'
PHONE_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.2 3h3.1l1.6 4.4-2.1 1.4a11.5 11.5 0 0 0 6.4 6.4l1.4-2.1 4.4 1.6v3.1a2 2 0 0 1-2.2 2'
             'A17.6 17.6 0 0 1 4.2 5.2 2 2 0 0 1 6.2 3z"/></svg>')

def contact_big():
    """Top of the free inspection page: big Text and Call buttons, before the form. Texting leads (most homeowners
    would rather text), calling is just as big here, and the form is one tap further down (#request)."""
    ph = esc(C['phone'])
    return f"""<div class="bigcta">
  <a class="bc bc-text" href="{SMS}" data-track="text_hero"><span class="bc-ico">{CHAT_SVG}</span><span><small>Text us</small><strong>{ph}</strong></span></a>
  <a class="bc bc-call" href="tel:{TEL}" data-track="call_hero"><span class="bc-ico">{PHONE_SVG}</span><span><small>Call us</small><strong>{ph}</strong></span></a>
 </div>
 <p class="bc-note"><b>{OWNER_TEXT}</b> Send a photo of the problem and your town. Office hours {esc(C['hours'])}.<span class="bc-desk"> On a computer? Text the number from your phone.</span></p>
 <p class="bc-form"><a href="#request">Or request it online <span aria-hidden="true">&darr;</span></a></p>"""

def build_inspection():
    body = phero("Free masonry inspection", "We look at your chimney, brick, stone and mortar, then send photos and three written options.",
                 [("Home", "index.html"), ("Free inspection", "")], "chimney", buttons=False, extra=contact_big())
    body += f"""
<section class="band light"><div class="wrap split">
 <div class="rv"><p class="label">What we check</p><h2>A real inspection, not a sales visit</h2>
  {checks(["Chimney cap and top bricks", "Mortar between bricks and stones", "Cracked, loose or flaking brick", "Stone veneer and the flashing around it", "Steps and walls"])}
  <p class="muted" style="margin-top:20px">You get the photos either way. If nothing needs doing yet, we'll tell you.</p>
  {finchip("masonry-cost-guide.html#financing")}<p class="fine" style="margin-top:10px">{esc(C['fin_fine'])}</p></div>
 <div class="rv formcard" id="request"><h2>Request your inspection</h2>{inspection_form()}</div>
</div></section>
<section class="band"><div class="wrap">{section_head("What happens next", "Simple from start to finish", center=True)}{steps3()}</div></section>
"""
    return page("free-masonry-inspection.html", "Free Masonry Inspection, Montgomery County PA | Lomonaco Masonry",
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

def build_thanks():
    """Where every customer form lands once it is sent. Google Ads counts a visit here as a lead (URL contains
    "thank-you"), so keep the address. Not in the menu, the sitemap or search results."""
    codes = sorted({o["code"] for L in OFFER_PAGES for o in L["offers"].values()} | {THANKS["code"]})
    body = f"""<section class="band"><div class="wrap narrow">
 <p class="label">Request received</p>
 <h1>Thank you. Your request is in.</h1>
 <p class="lede">We reply within one business day, usually much sooner.</p>
 <p class="coupon-note" id="t-code" data-codes="{esc(" ".join(codes))}" hidden></p>
 <p>Need us sooner? Text <a href="{SMS}">{esc(C['phone'])}</a> anytime. It goes right to the owner. Or call during office hours, {esc(C['hours'])}.</p>
 <div class="btns"><a class="btn btn-primary" href="index.html">Back to the home page</a></div>
</div></section>
<section class="band light"><div class="wrap">{section_head("What happens next", "Simple from start to finish", center=True)}{steps3()}</div></section>"""
    return page("thank-you.html", "Thank You | Lomonaco Masonry", "Your request is in. We reply within one business day.", body)

def build_privacy():
    body = f"""<section class="band"><div class="wrap narrow prose">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span>Privacy</span></nav>
 <h1>Privacy</h1>
 <p class="lede">What this website collects, and what we do with it. In short: we use your details to answer you and do your job, and we don't sell them.</p>
 <h2>When you send a request</h2>
 <p>Our forms send us what you type: your name, phone number, email if you give it, town, how you'd like us to reply, the day and time you prefer, and any notes. It goes to our office email and is saved in our website's admin so we can reply and keep track of your job. We use it only to talk with you about your project.</p>
 <h2>When you text, call or email</h2>
 <p>We keep your number or address so we can stay in touch about your project.</p>
 <h2>Advertising cookies</h2>
 <p>We advertise on Google. This site uses Google's advertising tag, which sets cookies so we can see which ads lead to requests and calls. Google may also use it to show our ads to people who have visited this site. You can turn off personalized ads in <a href="https://myadcenter.google.com/" rel="nofollow">Google's ad settings</a>, and read <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow">how Google uses information from sites that use its services</a>.</p>
 <h2>Fonts and hosting</h2>
 <p>Pages load their fonts from Google Fonts, and our web host keeps standard server logs. Both see your IP address when a page loads.</p>
 <h2>Questions</h2>
 <p>Email <a href="mailto:{C['email']}">{C['email']}</a>, or text or call <a href="tel:{TEL}">{esc(C['phone'])}</a>. We'll tell you what we have and delete it if you ask, unless we need to keep it for a job or by law.</p>
 <p class="muted">Last updated {datetime.date(2026, 12, 15).strftime("%B %-d, %Y")}.</p>
</div></section>"""
    return page("privacy.html", "Privacy | Lomonaco Masonry", "What the Lomonaco Masonry website collects and how we use it.", body,
                schemas=[crumbs_schema([("Home", ""), ("Privacy", "privacy.html")])])

def build_credits():
    used = [k for k in PHOTOS if k in USED and k not in OWN]
    rows = "".join(f'<li>{img(k, sizes="120px")}<div><b>{esc(PHOTOS[k][1])}</b><br>Photo: {esc(PHOTOS[k][2])} · {esc(PHOTOS[k][3])} · <a href="{esc(PHOTOS[k][4])}" rel="nofollow">Source on Wikimedia Commons</a></div></li>' for k in used)
    body = f"""<section class="band"><div class="wrap narrow">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span>Photo credits</span></nav>
 <h1>Photo credits</h1>
 <p class="lede">The project photos on this site, like those on <a href="our-work.html">Our work</a>, are our own jobs in Montgomery County. The other photos below are real photographs shared under free licenses on Wikimedia Commons. They show the kinds of homes we work on, not our own projects. Thank you to the photographers.</p>
 <ul class="credits">{rows}</ul></div></section>"""
    return page("photo-credits.html", "Photo Credits | Lomonaco Masonry", "Credits and licenses for the photographs used on this site.", body)

def build_404():
    body = f"""<section class="band"><div class="wrap narrow center">
 <p class="label">Page not found</p><h1>That page isn't here</h1><span class="mline" aria-hidden="true"><i></i></span>
 <p class="lede" style="margin-top:22px">The link may be old, or the page may have moved. Everything we do is one click away.</p>
 <div class="btns" style="justify-content:center"><a class="btn btn-primary" href="/">Go to the home page</a><a class="btn btn-ghost" href="{SMS}">Text {esc(C['phone'])}</a></div>
</div></section>"""
    return page("404.html", "Page not found | Lomonaco Masonry", "This page could not be found.", body)

# ------------------------------------------------------------------ OFFER LANDING PAGES (ads)
# Landing pages for ads, each with a winter booking bonus the visitor picks. Kept out of the menu and footer.
# Edit the offers and the end date here. Ads can open a page on one offer: /chimney-stone-repair/#offer-seal
# (or ?offer=seal). After OFFER_END each page drops the bonus and offers the free inspection or visit alone.
OFFER_END = datetime.date(2027, 2, 28)
_p = lambda k: _PRICE[k].replace("–", " to ")
_ages = [(x, x) for x in ("Before 1940", "1940 to 1980", "After 1980", "Not sure")]

# One thank-you discount for any job: the same code on the home page, every landing page and the inspection form.
THANKS = {"tag": "Thank-you discount", "big": "10% off", "sub": "for veterans, first responders, teachers and seniors 65+",
          "terms": "Up to $750 off any masonry job booked by Feb 28, 2027.", "code": "THANKS10", "btn": "Claim 10% off"}

OFFER_PAGES = [
 {"slug": "chimney-stone-repair", "name": "Stone chimney repair", "page": "Stone chimney landing page",
  "title": "Stone Chimney Repair in Montgomery County, PA | Winter Offer | Lomonaco Masonry",
  "desc": "Fieldstone and stone chimney repair across Montgomery County, PA: repointing in lime mortar, crowns, loose stones and flashing. Free inspection with photos. Book this winter and save on spring work.",
  "default": "lock",
  "offers": {
   "lock":   {"tag": "Spring price lock", "big": "$300 off", "sub": "any stone chimney job over $2,500",
              "terms": "Book by Feb 28, 2027 for work March to June. Your winter price is held.", "code": "LOCK300",
              "btn": "Claim $300 off", "ribbon": "Winter booking: $300 off spring stone chimney work.", "cta": "Lock in $300 off before spring fills up"},
   "seal":   {"tag": "Free crown seal", "big": "Free", "sub": "crown crack-seal and flashing reseal with any chimney repointing",
              "terms": "A $450 value, added to any repointing job booked by Feb 28, 2027.", "code": "SEAL450",
              "btn": "Claim my free crown seal", "ribbon": "Winter booking: free crown seal with any stone chimney repointing.", "cta": "Get your crown sealed free this spring"},
   "thanks": dict(THANKS, ribbon="Winter booking: 10% off for veterans, first responders, teachers and seniors.", cta="Claim your 10% before spring fills up")},
  "kicker": "Stone chimney repair · Montgomery County, PA",
  "h1": 'Stone chimney repair, <span class="hl">done right the first time</span>',
  "lede": "Crumbling joints, loose stones, a cracked crown or a leak by the fireplace. We repoint and rebuild fieldstone chimneys in soft lime mortar, the way they were first laid. The mason who prices your chimney is the mason who fixes it.",
  "ticks": ["Free inspection with roof photos", "Three written options", "Your written price is the price"],
  "q1": "What's going on with your chimney?",
  "q1_opts": [("Stone chimney: leak or water stain", "Leak or water stain"), ("Stone chimney: crumbling mortar", "Crumbling mortar"),
              ("Stone chimney: loose or missing stones", "Loose or missing stones"), ("Stone chimney: cracked crown", "Cracked top (crown)"),
              ("Stone chimney: leaning", "Chimney is leaning"), ("Stone chimney: not sure", "Not sure, need a look")],
  "q2": "When was the house built?", "q2_key": "House built", "q2_opts": _ages,
  "note_ph": "e.g. leak shows after heavy rain",
  "offers_head": ("This winter only", "Choose your winter booking bonus", "Mortar needs warm weather to cure, so spring fills up fast. Book your inspection now and pick one bonus. It's written onto your price."),
  "always": ["Free inspection with photos", "Three written options", f"{FIN_LINE}, with approved credit", "No deposit to claim"],
  "anno_photo": "lehigh-oven", "anno_caption": 'A fieldstone chimney at Rodale Farm, Lehigh County. <a href="photo-credits.html">Photo credit</a>',
  "pins": [(43, 9), (53, 26), (42, 45), (36, 69)],
  "fails_head": ("Where stone chimneys fail", "Four places we check on every chimney"),
  "fails": [("The crown", "The cap on top takes the most weather. A cracked crown lets water straight into the stack."),
            ("Flashing at the roof", "Where the roof meets stone is the most common leak. We set metal flashing into the joints."),
            ("Mortar joints", "Once joints wash out, stones loosen. Repointing fills them deep and tight again."),
            ("Loose or shifted stones", "We reset loose stones and rebuild only the courses that need it, matched to your stone.")],
  "why": ("Why it matters who does it", "Old stone needs soft mortar",
          "Most stone chimneys around here were laid before 1940 in soft lime mortar. Patch them with hard cement mortar and water gets trapped, freezes, and pushes the stone faces off. We repoint with lime, matched in colour, so the joints wear instead of your stone."),
  "why_photo": W["stone-veneer-chimney"], "why_caption": "A stone chimney we finished, Montgomery County",
  "cost_title": "What stone chimney work costs",
  "prices": [("Chimney repointing", _PRICE["Chimney repointing"]), ("New chimney crown", _PRICE["Chimney crown replacement"]), ("Rebuild, roofline up", _PRICE["Chimney rebuild (roofline up)"].replace("foot", "ft"))],
  "steps": [("We get back to you", "Within one business day, by text unless you ask for a call, to set a time that suits you."), ("We go up and look", "A free inspection on the roof. You get the photos either way."),
            ("You get three prices", "Repair, restore or rebuild, in writing, with your bonus applied.")],
  "done": ["We reply within one business day, the way you chose, to set a time.", "We inspect the chimney and take photos.", "You get three written prices with your bonus applied."],
  "cta_label": "Ends February 28", "cta_lede": "Free inspection, photos and three written prices. No cost, no pressure.",
  "ended": {"big": "Free inspection", "sub": "with roof photos and three written prices", "ribbon": "Free stone chimney inspection with photos.",
            "title": "Book a free stone chimney inspection", "btn": "Request my free inspection"},
  "faqs": [
   ("How much does stone chimney repair cost?", f"It depends on height, access and how deep the joints have worn. In our area, chimney repointing runs {_p('Chimney repointing')}, a new crown {_p('Chimney crown replacement')}, and a rebuild from the roofline up {_p('Chimney rebuild (roofline up)')}. Your free inspection comes with a firm written price."),
   ("Can you repair a stone chimney in winter?", "We inspect and price all winter. Mortar needs several days above about 40°F to cure, so repointing is scheduled for spring. Booking now gets you an early spot and this winter's bonus."),
   ("Do I have to pay anything to claim the offer?", "No. Claiming is free and there's no deposit to hold your bonus. It is written onto your price, and you only sign if you want the work done."),
   ("Repair or rebuild?", "Most stone chimneys only need repointing and a few stones reset. A rebuild is only needed when the stack leans or the stones have come loose deep inside. We show you photos either way."),
   ("Do you clean chimneys or install liners?", "No. We are masons. Your chimney sweep handles cleaning and liners, and we handle the stone, mortar and crown."),
   ("Where do you work?", "We're based on Main Street in Linfield and work all over Montgomery County, plus Bucks, Lehigh and Berks County."),
   ("Can I pay over time?", f"Yes. {FIN_LINE}. {C['fin_fine']}")]},

 {"slug": "chimney-crown-repair", "name": "Chimney crown repair", "page": "Chimney crown landing page",
  "title": "Chimney Crown Repair in Montgomery County, PA | Winter Offer | Lomonaco Masonry",
  "desc": "Chimney crown repair and rebuilds across Montgomery County, PA: sealing cracked crowns, rebuilding worn ones, caps and flashing. Free inspection with roof photos and a written price.",
  "default": "crown",
  "offers": {
   "crown":  {"tag": "Crown repair offer", "big": "$75 off", "sub": "any chimney crown repair or seal",
              "terms": "Book by Feb 28, 2027.", "code": "CROWN75",
              "btn": "Claim $75 off", "ribbon": "Winter offer: $75 off chimney crown repair.", "cta": "Get $75 off your crown repair"},
   "cap":    {"tag": "Free chimney cap", "big": "Free", "sub": "stainless chimney cap with any crown rebuild",
              "terms": "A $250 value, added to any crown rebuild booked by Feb 28, 2027.", "code": "CAP250",
              "btn": "Claim my free cap", "ribbon": "Winter offer: free stainless cap with a crown rebuild.", "cta": "Get a free cap with your crown rebuild"},
   "thanks": dict(THANKS, ribbon="Winter offer: 10% off for veterans, first responders, teachers and seniors.", cta="Claim your 10% this winter")},
  "kicker": "Chimney crown repair · Montgomery County, PA",
  "h1": 'Chimney crown repair, <span class="hl">before the next freeze</span>',
  "lede": "The crown is the concrete slab on top of your chimney, and it takes the worst of the weather. Once it cracks, water runs straight into the brick and the flue, then freezes and spreads. We seal small cracks and rebuild worn crowns, with a free photo inspection first.",
  "ticks": ["Free inspection with roof photos", "Crack seal or full rebuild", "Your written price is the price"],
  "q1": "What's going on at the top of your chimney?",
  "q1_opts": [("Chimney crown: cracked", "Cracked crown"), ("Chimney crown: crumbling or missing pieces", "Crumbling or missing chunks"),
              ("Chimney: leak or water stain inside", "Leak or water stain inside"), ("Chimney cap: missing or rusted", "Missing or rusted cap"),
              ("Chimney: loose or flaking top bricks", "Loose or flaking top bricks"), ("Chimney crown: not sure", "Not sure, need a look")],
  "q2": "When was the house built?", "q2_key": "House built", "q2_opts": _ages,
  "note_ph": "e.g. hairline cracks across the top, stain on the ceiling",
  "offers_head": ("This winter only", "Choose your crown repair bonus", "A cracked crown lets water in all winter, so the sooner it's sealed the less damage spreads. Book your inspection now and pick one bonus. It's written onto your price."),
  "always": ["Free inspection with photos", "Three written options", f"{FIN_LINE}, with approved credit", "No deposit to claim"],
  "anno_photo": "chimney", "anno_caption": 'A rebuilt brick chimney and its flashing. <a href="photo-credits.html">Photo credit</a>',
  "pins": [(50, 12), (44, 30), (56, 48), (42, 70)],
  "fails_head": ("Where water gets in at the top", "Four parts of the chimney top we check"),
  "fails": [("The crown", "The sloped slab that caps the whole chimney. A cracked crown sends water straight down into the brick and flue."),
            ("The cap", "The metal cover over the flue opening. Missing or rusted, it lets rain and animals down the chimney."),
            ("The top bricks", "The most weathered brick on the house. Once the mortar washes out up top, bricks loosen and the faces flake off."),
            ("The flashing", "Where the chimney meets the roof. It's the most common leak, and we set metal flashing into the joints.")],
  "why": ("Why a small crack can't wait", "Water never stops at the crown",
          "A hairline crack in the crown looks like nothing, but every rain sends water into the chimney and every freeze widens it. Left a season or two, a cheap crack seal turns into spalled brick, washed-out joints and a leak at the ceiling. We seal it while it's small, or rebuild the crown with a proper overhang and drip edge so water is thrown clear of the brick."),
  "why_photo": W["stone-veneer-chimney"], "why_caption": "A stone chimney with a concrete cap, by Lomonaco Masonry, Montgomery County",
  "cost_title": "What chimney crown repair costs",
  "prices": [("Chimney crown seal / crack repair", "$300–$750"), ("New chimney crown", _PRICE["Chimney crown replacement"]), ("Stainless chimney cap, installed", "$200–$500")],
  "steps": [("We get back to you", "Within one business day, by text unless you ask for a call, to set a time that suits you."), ("We go up and look", "A free inspection on the roof. You get the photos either way."),
            ("You get three prices", "Seal, rebuild or cap, in writing, with your bonus applied.")],
  "done": ["We reply within one business day, the way you chose, to set a time.", "We inspect the chimney top and take photos.", "You get three written prices with your bonus applied."],
  "cta_label": "Ends February 28", "cta_lede": "Free inspection, roof photos and three written prices. No cost, no pressure.",
  "ended": {"big": "Free inspection", "sub": "with roof photos and three written prices", "ribbon": "Free chimney crown inspection with photos.",
            "title": "Book a free chimney crown inspection", "btn": "Request my free inspection"},
  "faqs": [
   ("How much does chimney crown repair cost?", "Sealing a cracked crown runs about $300 to $750. A full crown rebuild runs $1,800 to $3,500, and a new stainless cap $200 to $500. Your free inspection comes with a firm written price."),
   ("What's the difference between the crown and the cap?", "The crown is the sloped concrete slab that covers the whole top of the chimney and sheds water off the brick. The cap is the metal cover over the flue opening that keeps rain and animals out of the flue. Many chimneys need both, and we check both."),
   ("Can you repair a chimney crown in winter?", "We inspect and price all winter. A crack seal can be done on a dry day above about 40°F, so we often seal small cracks right away. A full crown rebuild needs warm weather to cure, so it's booked for spring. Booking now holds this winter's offer."),
   ("Do I have to pay anything to claim the offer?", "No. Claiming is free and there's no deposit. The bonus is written onto your price, and you only sign if you want the work done."),
   ("Should the crown be sealed or rebuilt?", "Hairline cracks get a flexible crown seal that bridges them and keeps water out. A crown that's crumbling, missing chunks or has no overhang needs a rebuild, poured with a proper slope and a drip edge. We show you photos either way."),
   ("Why does a cracked crown matter so much?", "Water gets into every crack, freezes, and widens it. From there it spreads into the brick and mortar below and down the flue, so a small crack becomes spalled brick, washed-out joints and a leak at the ceiling. Sealing it early is the cheapest fix you'll ever make on a chimney."),
   ("Do you sweep chimneys or install liners?", "No. We're masons. Your chimney sweep handles cleaning and liners, and we handle the crown, cap, brick, mortar and flashing."),
   ("Where do you work?", "We're based on Main Street in Linfield and work all over Montgomery County, plus Bucks, Lehigh and Berks County."),
   ("Can I pay over time?", f"Yes. {FIN_LINE}. {C['fin_fine']}")]},

 {"slug": "step-stoop-repair", "name": "Step and stoop repair", "page": "Steps and stoops landing page",
  "title": "Brick & Stone Step and Stoop Repair in Montgomery County, PA | Winter Offer | Lomonaco Masonry",
  "desc": "Brick and stone step and stoop repair and rebuilds across Montgomery County, PA, built on solid footings so they stop cracking. Free inspection and written price. Book this winter and save on spring work.",
  "default": "lock",
  "offers": {
   "lock":   {"tag": "Spring price lock", "big": "$250 off", "sub": "any step or stoop job over $2,000",
              "terms": "Book by Feb 28, 2027 for work March to June. Your winter price is held.", "code": "STEP250",
              "btn": "Claim $250 off", "ribbon": "Winter booking: $250 off spring step and stoop work.", "cta": "Lock in $250 off before spring fills up"},
   "rail":   {"tag": "Free railing reset", "big": "Free", "sub": "iron railing re-set solid in the new masonry with any step rebuild",
              "terms": "A $350 value, added to any step or stoop rebuild booked by Feb 28, 2027.", "code": "RAIL350",
              "btn": "Claim my free railing reset", "ribbon": "Winter booking: free railing reset with any step rebuild.", "cta": "Get a solid railing free this spring"},
   "thanks": dict(THANKS, ribbon="Winter booking: 10% off for veterans, first responders, teachers and seniors.", cta="Claim your 10% before spring fills up")},
  "kicker": "Step and stoop repair · Montgomery County, PA",
  "h1": 'Front steps that are <span class="hl">solid underfoot again</span>',
  "lede": "Loose bricks, wobbly treads, cracks that grow every winter, or steps pulling away from the house. We fix the cause, not just the surface: a solid footing, a slope that sheds water, and brick or stone matched to your home.",
  "ticks": ["Free inspection, no pressure", "We fix the cause, not just the cracks", "Your written price is the price"],
  "q1": "What's going on with your steps?",
  "q1_opts": [("Steps: loose or wobbly bricks or stones", "Loose or wobbly bricks"), ("Steps: cracks getting worse", "Cracks getting worse"),
              ("Steps: pulling away from the house", "Pulling away from house"), ("Steps: sinking or uneven", "Sinking or uneven"),
              ("Steps: loose railing", "Loose railing"), ("Steps: want them rebuilt", "Want them rebuilt"), ("Steps: not sure", "Not sure, need a look")],
  "q2": "What are the steps made of?", "q2_key": "Steps made of",
  "q2_opts": [(x, x) for x in ("Brick", "Stone", "Concrete with brick or stone on top", "Not sure")],
  "note_ph": "e.g. 4 front steps, top step is loose",
  "offers_head": ("This winter only", "Choose your winter booking bonus", "Mortar needs warm weather to cure, so step work is built from March on and spring books up fast. Book your inspection now and pick one bonus. It's written onto your price."),
  "always": ["Free inspection", "A firm written price", f"{FIN_LINE}, with approved credit", "No deposit to claim"],
  "anno_photo": "berks-kenhorst", "anno_caption": 'Stone steps up a front lawn in Kenhorst, Berks County. <a href="photo-credits.html">Photo credit</a>',
  "pins": [(22, 68), (13, 74), (31, 73), (20, 81)], "zoom": (1.8, 0, 94),  # zoom the photo onto the steps (scale, origin x %, origin y %)
  "fails_head": ("Why steps fail", "Four things we check on every set of steps"),
  "fails": [("The treads", "The top of each step takes rain and snow. Treads that are flat or tip back hold water, and frost lifts them."),
            ("The ends and sides", "Side walls and end bricks loosen first. Once one goes, water gets behind the rest."),
            ("Mortar joints", "Worn joints let water into the steps. It freezes, swells and cracks the masonry apart."),
            ("The footing", "Steps that sink or pull away from the house usually sit on a weak base. A real footing stops it.")],
  "why": ("Why they keep cracking", "Fix the cause, not just the cracks",
          "Patching cracks with fresh mortar looks fine for a season, then frost opens them again. Lasting step repairs start underneath: a footing deep enough that frost can't lift it, treads sloped so water runs off, and joints packed solid. Then the brick or stone goes back on, matched to your home."),
  "why_photo": "craft2", "why_caption": "Masons setting stone",
  "cost_title": "What step and stoop work costs",
  "prices": [("Brick or stone step rebuild", _PRICE["Brick or stone steps"]), ("Brick repointing", _PRICE["Brick repointing"]), ("Smallest job we take", "$750")],
  "steps": [("We get back to you", "Within one business day, by text unless you ask for a call, to set a time that suits you."), ("We look at the steps", "A free inspection. We check the treads, the joints and what's underneath."),
            ("You get a firm price", "Repair or rebuild, in writing, with your bonus applied.")],
  "done": ["We reply within one business day, the way you chose, to set a time.", "We inspect the steps and what's underneath them.", "You get a firm written price with your bonus applied."],
  "cta_label": "Ends February 28", "cta_lede": "Free inspection and a firm written price. No cost, no pressure.",
  "ended": {"big": "Free inspection", "sub": "and a firm written price", "ribbon": "Free step and stoop inspection.",
            "title": "Book a free step and stoop inspection", "btn": "Request my free inspection"},
  "faqs": [
   ("How much does step repair cost?", f"Rebuilding brick or stone steps in our area runs {_p('Brick or stone steps')}, depending on size, material and what's underneath. Smaller repairs start at our $750 minimum. Your free inspection comes with a firm written price."),
   ("Can you fix my steps in winter?", "We inspect and price all winter. Mortar needs several days above about 40°F to cure, so step work is built from March on. Booking now gets you an early spring spot and this winter's bonus. If a step is loose now, tell us and we'll advise you on keeping it safe until then."),
   ("Do I have to pay anything to claim the offer?", "No. Claiming is free and there's no deposit to hold your bonus. It is written onto your price, and you only sign if you want the work done."),
   ("Repair or rebuild?", "If the footing is sound and only the top layer is loose, we can often reset the treads and repoint. If the steps are sinking or pulling away from the house, they need a new base, and we'll show you why."),
   ("Can you match the brick or stone on my house?", "Usually, yes. We find matching new brick or stone, or reuse the good pieces from the old steps."),
   ("Do you build big retaining walls or patios?", "We build steps, stoops and smaller garden walls. For big walls and patios, we can recommend a hardscaper we trust."),
   ("Where do you work?", "We're based on Main Street in Linfield and work all over Montgomery County, plus Bucks, Lehigh and Berks County."),
   ("Can I pay over time?", f"Yes. {FIN_LINE}. {C['fin_fine']}")]},

 {"slug": "fireplace-indoor-stone", "name": "Stone fireplaces", "page": "Fireplace landing page",
  "title": "Stone Fireplaces & Indoor Stone Walls in Montgomery County, PA | Lomonaco Masonry",
  "desc": "Stone fireplace surrounds, hearths, refacing over old or painted brick, and indoor stone accent walls across Montgomery County, PA. Indoor work we build all winter. Free design visit and written price.",
  "default": "now",
  "offers": {
   "now":    {"tag": "Winter install", "big": "$500 off", "sub": "any stone fireplace surround over $5,000",
              "terms": "Book by Feb 28, 2027. Indoor work, so we can build it this winter.", "code": "FIRE500",
              "btn": "Claim $500 off", "ribbon": "Winter install: $500 off a new stone fireplace.", "cta": "Get $500 off your stone fireplace this winter"},
   "hearth": {"tag": "Free hearth upgrade", "big": "Free", "sub": "upgrade to a solid bluestone hearth with any full stone surround",
              "terms": "A $400 value, added to any full surround booked by Feb 28, 2027.", "code": "HEARTH400",
              "btn": "Claim my free hearth upgrade", "ribbon": "Winter install: free bluestone hearth upgrade with any stone surround.", "cta": "Get a bluestone hearth free this winter"},
   "thanks": dict(THANKS, ribbon="Winter install: 10% off for veterans, first responders, teachers and seniors.", cta="Claim your 10% this winter")},
  "kicker": "Fireplaces & indoor stone · Montgomery County, PA",
  "h1": 'A stone fireplace, <span class="hl">built this winter</span>',
  "lede": "Reface a dated or painted brick fireplace in stone, build a new surround and hearth, or add a stone accent wall. It's indoor work, so the cold doesn't stop us. We set every stone by hand and keep your home clean while we work.",
  "ticks": ["Free design visit in your home", "Natural and manufactured stone samples", "Your written price is the price"],
  "q1": "What would you like done?",
  "q1_opts": [("Fireplace: reface brick with stone", "Cover brick with stone"), ("Fireplace: new stone surround", "New stone surround"),
              ("Fireplace: repair loose or cracked stone", "Repair loose or cracked stone"), ("Fireplace: new or bigger hearth", "New or bigger hearth"),
              ("Fireplace: stone around an insert or stove", "Stone around an insert or stove"),
              ("Indoor stone: accent or feature wall", "Stone accent wall"), ("Indoor stone: basement or bar wall", "Basement or bar wall"), ("Fireplace: not sure yet", "Not sure yet")],
  "q2": "What's there now?", "q2_key": "There now",
  "q2_opts": [(x, x) for x in ("Brick", "Painted brick", "Old stone", "Drywall or nothing yet")],
  "note_ph": "e.g. painted brick, want floor-to-ceiling stone",
  "offers_head": ("This winter only", "Choose your winter install bonus", "Fireplace work is done indoors, so winter is a good time to build it. Book your design visit now and pick one bonus. It's written onto your price."),
  "always": ["Free design visit", "Stone samples in your own room", f"{FIN_LINE}, with approved credit", "No deposit to claim"],
  "anno_photo": "fireplace", "anno_caption": 'A stone fireplace with a raised hearth. <a href="photo-credits.html">Photo credit</a>',
  "pins": [(50, 14), (45, 30), (66, 46), (50, 70)],
  "fails_head": ("What we look at", "Four parts of every stone fireplace"),
  "fails": [("The surround", "The stone face around and above the opening. We pick the stone with you and set each piece solid."),
            ("The mantel", "A stone shelf, a timber beam or none at all. Whatever you pick is set level and solid, and kept clear of the heat."),
            ("The firebox edge", "Stone nearest the fire takes the most heat, so we keep to safe clearances around the opening."),
            ("The hearth", "The floor in front of the fire. We size it for your opening so sparks land on stone, not your floor.")],
  "why": ("Built safe, not just good looking", "Real masonry, set to last",
          "A stone fireplace is heavy and sits right next to fire. Over clean brick we set stone straight on. Over painted brick or drywall we add metal lath and a scratch coat first, so the stone has something to grip. Clearances and hearth size follow code and your insert maker's instructions."),
  "why_photo": W["stone-fireplace-raised-hearth"], "why_caption": "A stone fireplace and raised hearth we built, Montgomery County",
  "cost_title": "What a stone fireplace costs",
  "prices": [("Stone fireplace surround", _PRICE["Indoor stone fireplace surround"]), ("Stone veneer, new", _PRICE["Stone veneer, new"]), ("Stone repair", _PRICE["Stone veneer repair"])],
  "steps": [("We get back to you", "Within one business day, by text unless you ask for a call, to set a time that suits you."), ("We visit and measure", "A free design visit. We bring stone samples to see in your own room."),
            ("You get a firm price", "In writing, with your bonus applied. Then we book your install date.")],
  "done": ["We reply within one business day, the way you chose, to set a time.", "We visit, measure and bring stone samples.", "You get a firm written price with your bonus applied."],
  "cta_label": "Ends February 28", "cta_lede": "Free design visit, stone samples and a firm written price. No cost, no pressure.",
  "ended": {"big": "Free design visit", "sub": "with stone samples and a firm written price", "ribbon": "Free stone fireplace design visit.",
            "title": "Book a free fireplace design visit", "btn": "Request my free design visit"},
  "faqs": [
   ("How much does a stone fireplace cost?", f"A stone fireplace surround in our area usually runs {_p('Indoor stone fireplace surround')}. Size, the stone you pick and what's there now make the difference. Your free design visit ends with a firm written price."),
   ("Can you really do this in winter?", "Yes. It's indoor work in a heated house, so the mortar cures properly. That makes winter a good time to get it done."),
   ("Do I have to pay anything to claim the offer?", "No. Claiming is free and there's no deposit to hold your bonus. It is written onto your price, and you only sign if you want the work done."),
   ("Can you put stone over my brick fireplace?", "Usually, yes. Clean, unpainted brick can take stone directly. Painted or sealed brick needs metal lath and a scratch coat of mortar first, so the stone has something to grip."),
   ("Natural or manufactured stone: which is better?", "Both look great when they're set well. Natural stone is heavier, costs more, and every piece is real rock. Manufactured stone is lighter and comes in many shapes and colors. We'll show you both."),
   ("How messy is it?", "We cover your floors and furniture, and cut stone outside when we can to keep dust down. Then we clean up and walk you through the finished fireplace."),
   ("Do you install gas inserts or wood stoves?", "No. Your hearth dealer or chimney sweep installs the insert or stove, the liner and any gas line. We build the stone around it, keeping to the maker's clearances."),
   ("Can I pay over time?", f"Yes. {FIN_LINE}. {C['fin_fine']}")]},
]
# The ad landing pages are for Google Ads only. They stay out of search results and the sitemap, so they don't compete
# with the service pages for the same searches. Noindex doesn't stop ads: Google Ads still sends visitors to them.
NOINDEX |= {f'{_L["slug"]}.html' for _L in OFFER_PAGES}

def build_offer_landing(L):
    offers, k0 = L["offers"], L["default"]
    o = offers[k0]
    days = max(0, (OFFER_END - datetime.date.today()).days)
    end_label = OFFER_END.strftime("%b %-d")
    tiles = lambda name, kind, vals: "".join(f'<label class="tile"><input type="{kind}" name="{name}" value="{esc(v)}"> {esc(t)}</label>' for v, t in vals)
    problems = tiles("service", "checkbox", L["q1_opts"])
    q2 = tiles("q2", "radio", L["q2_opts"])
    cur_attr = ' aria-current="true"'
    cards = "".join(f'<div class="ocard rv" data-k="{k}"{cur_attr if k == k0 else ""}><p class="t-tag">{esc(x["tag"])}</p><p class="o-big">{esc(x["big"])}</p>'
                    f'<p>{esc(x["sub"])}. {esc(x["terms"])}</p><button class="btn btn-primary" type="button" data-pick="{k}">{"Selected ✓" if k == k0 else "Choose this bonus"}</button></div>'
                    for k, x in offers.items())
    fails_html = "".join(f'<li><span class="n">{i}</span><div><h3>{esc(h)}</h3><p>{esc(p)}</p></div></li>' for i, (h, p) in enumerate(L["fails"], 1))
    zs, zx, zy = L.get("zoom", (1, 50, 50))
    pins = "".join(f'<span class="apin" style="left:{zx + (x - zx) * zs:.0f}%;top:{zy + (y - zy) * zs:.0f}%">{i}</span>' for i, (x, y) in enumerate(L["pins"], 1))
    anno_img = img(L['anno_photo'], sizes="(max-width: 900px) 100vw, 560px")
    if zs != 1: anno_img = anno_img.replace("<img ", f'<img style="transform:scale({zs});transform-origin:{zx}% {zy}%" ', 1)
    prices = "".join(f"<li><span>{esc(a)}</span><b>{esc(b)}</b></li>" for a, b in L["prices"])
    steps = "".join(f'<div class="step3 rv"><span class="num">{n}</span><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for n, (h, p) in zip(("I", "II", "III"), L["steps"]))
    ticks = "".join(f"<li>{esc(t)}</li>" for t in L["ticks"] + [FIN_LINE])
    always = "".join(f"<span>{esc(t)}</span>" for t in L["always"])
    oh, wl, wh, wt = L["offers_head"], *L["why"][:2], L["why"][2]
    js = {"end": OFFER_END.isoformat(), "endLabel": end_label, "default": k0, "offers": offers, "page": L["page"], "q2": L["q2_key"],
          "ended": L["ended"], "done": L["done"]}
    offers_json = json.dumps(js, ensure_ascii=False).replace("</", "<\\/")
    body = f"""<p class="ribbon"><b id="r-text">{esc(o['ribbon'])}</b> <span id="r-days">Ends {end_label}, {days} days left.</span> <a href="#claim">Claim it →</a></p>
<section class="lp-hero" aria-label="{esc(L['name'])} offer"><div class="wrap lp-grid">
 <div>
  <p class="kicker">{esc(L['kicker'])}</p>
  <h1>{L['h1']}</h1>
  <p class="lede">{esc(L['lede'])}</p>
  <div class="ticket" id="coupon" aria-live="polite">
   <div class="ticket-main"><p class="t-tag" id="c-tag">{esc(o['tag'])}</p><p class="t-big" id="c-big">{esc(o['big'])}</p><p class="t-sub" id="c-sub">{esc(o['sub'])}</p><p class="t-terms" id="c-terms">{esc(o['terms'])}</p></div>
   <div class="ticket-stub"><span class="t-days" id="c-days">{days}</span><span class="t-dlabel">days left</span><span class="t-code" id="c-code">{esc(o['code'])}</span></div>
  </div>
  <ul class="ticks">{ticks}</ul>
 </div>
 <div class="lpform" id="claim">
  <form id="lp-form" data-lp-endpoint="{esc(C['form_endpoint'])}" data-phone="{esc(C['phone'])}" data-thanks="thank-you.html?form=offer" novalidate>
   <div class="fbody">
   <h2>Claim your offer</h2>
   <p class="sub">Three quick steps. Under a minute. No obligation.</p>
   <div class="prog" aria-hidden="true"><i class="on"></i><i></i><i></i></div>
   <p class="prog-l" id="prog-l">Step 1 of 3</p>
   <fieldset class="fstep" data-step="1"><legend>{esc(L['q1'])}</legend>
    <div class="tiles">{problems}</div><p class="ferr" data-err></p>
    <div class="frow"><button class="btn btn-primary" type="button" data-next>Next step →</button></div></fieldset>
   <fieldset class="fstep" data-step="2" hidden><legend>About your home</legend>
    <div class="fgrid"><div class="full"><label class="l" for="f-town">Town or ZIP</label><input type="text" id="f-town" name="town" autocomplete="address-level2" placeholder="e.g. Limerick or 19468" required></div>
     <div class="full"><span class="l" id="q2-l">{esc(L['q2'])}</span><div class="tiles" role="group" aria-labelledby="q2-l">{q2}</div></div>
     <div><label class="l" for="f-day">Best day for a visit (optional)</label><select id="f-day" name="pref_day" data-days="10">{DAY_OPTS}</select></div>
     <div><label class="l" for="f-time">Best time (optional)</label><select id="f-time" name="pref_time">{TIME_OPTS}</select></div></div>
    <p class="ferr" data-err></p>
    <div class="frow"><button class="btn btn-ghost back" type="button" data-back>Back</button><button class="btn btn-primary" type="button" data-next>Next step →</button></div></fieldset>
   <fieldset class="fstep" data-step="3" hidden><legend>Where should we send your price?</legend>
    <div class="fgrid"><div><label class="l" for="f-name">Name</label><input type="text" id="f-name" name="name" autocomplete="name" required></div>
     <div><label class="l" for="f-phone">Phone</label><input type="tel" id="f-phone" name="phone" autocomplete="tel" inputmode="tel" required></div>
     <div class="full"><span class="l" id="reach-l">How should we reach you?</span><div class="tiles tiles3" role="radiogroup" aria-labelledby="reach-l"><label class="tile"><input type="radio" name="contact_pref" value="Text" checked> Text</label><label class="tile"><input type="radio" name="contact_pref" value="Call"> Call</label><label class="tile"><input type="radio" name="contact_pref" value="Email"> Email</label></div></div>
     <div class="full"><label class="l" for="f-email">Email (optional)</label><input type="email" id="f-email" name="email" autocomplete="email"></div>
     <div class="full"><label class="l" for="f-msg">Anything else we should know? (optional)</label><input type="text" id="f-msg" name="note" placeholder="{esc(L['note_ph'])}"></div></div>
    <p class="ferr" data-err></p>
    <div class="frow"><button class="btn btn-ghost back" type="button" data-back>Back</button><button class="btn btn-primary" type="submit" id="f-submit">{esc(o['btn'])}</button></div></fieldset>
   <input type="hidden" name="message" id="f-message"><input type="hidden" name="offer" id="f-offer" value="{k0}"><input type="hidden" name="offer_code" id="f-code" value="{esc(o['code'])}">
   <p class="lp-fine"><b>We reply within one business day.</b> Prefer texting? Text <a href="{SMS}" data-track="text_form">{esc(C['phone'])}</a> anytime. It goes right to the owner. Rather talk? <a href="tel:{TEL}" data-track="call_form">Call</a>, {esc(C['hours'])}.</p>
   </div>
   <div class="form-status" role="status" aria-live="polite"></div>
  </form>
 </div>
</div></section>
<section class="band" id="offers"><div class="wrap">
 {section_head(*oh)}
 <div class="offers">{cards}</div>
 <div class="always">{always}</div>
</div></section>
<section class="band light"><div class="wrap anno">
 <figure class="anno-fig rv"><div class="anno-img{' zoom' if zs != 1 else ''}">{anno_img}{pins}</div>
  <figcaption>{L['anno_caption']}</figcaption></figure>
 <div class="rv">{section_head(*L['fails_head'])}<ol class="fails">{fails_html}</ol></div>
</div></section>
<section class="band"><div class="wrap limebox">
 <div class="rv"><p class="label">{esc(wl)}</p><h2>{esc(wh)}</h2><span class="mline" aria-hidden="true"><i></i></span>
  <p class="lede muted" style="margin-top:18px">{esc(wt)}</p>
  <div class="promise"><b>Your written price is the price.</b><p>If we find hidden damage once we start, we stop, show you photos and agree on any change in writing first.</p></div></div>
 <figure class="rv">{img(L['why_photo'], sizes="(max-width: 900px) 100vw, 480px")}<figcaption>{esc(L['why_caption'])}</figcaption></figure>
</div></section>
<section class="band light tight"><div class="wrap costmini">
 <div class="rv"><p class="label">Straight answers on price</p><h2>{esc(L['cost_title'])}</h2><p class="muted">Typical prices in our area. You get a firm written price, with your bonus already taken off.</p>
  <a class="btn btn-primary" href="#claim" style="margin-top:6px">Get my firm price</a></div>
 <div class="est rv"><div class="est-head"><span>Estimate</span><span>typical prices, 2026</span></div><ul class="pricelist">{prices}</ul>
  <p class="est-foot">$750 minimum · {esc(FIN_LINE)}</p></div>
</div></section>
<section class="band"><div class="wrap">{section_head("After you send the form", "Simple from start to finish", center=True)}
 <div class="g3">{steps}</div>
</div></section>
{faq_block(L['faqs'])}
<section class="band keycta"><div class="wrap">
 <div class="rv"><p class="label">{esc(L['cta_label'])}</p><h2 id="k-title">{esc(o['cta'])}</h2><p class="lede">{esc(L['cta_lede'])}</p>
 <div class="btns"><a class="btn btn-primary" href="#claim">Claim my offer</a><a class="btn btn-ghost" href="{SMS}" data-track="text_cta">Text {esc(C['phone'])}</a></div></div>
 <div class="bench" aria-hidden="true">{art.level("inkline b-level")}{art.brick("inkline b-brick")}{art.trowel("inkline b-trowel")}</div>
</div></section>
<script type="application/json" id="lp-offers">{offers_json}</script>"""
    slug = L["slug"]
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": L["name"].title(), "serviceType": L["name"],
              "provider": {"@id": C["site_url"] + "/#business"}, "url": f'{C["site_url"]}/{slug}.html', "description": L["desc"],
              "areaServed": ["Montgomery County, PA", "Bucks County, PA", "Lehigh County, PA", "Berks County, PA"]}
    return page(f"{slug}.html", L["title"], L["desc"], body,
                schemas=[svc_ld, faq_schema(L["faqs"]), crumbs_schema([("Home", ""), (L["name"], slug + ".html")])])

def build_dist():
    """Copy only the public files into dist/, ready to upload to the host (sources and notes stay behind)."""
    import shutil, glob
    dist = os.path.join(HERE, "dist")
    shutil.rmtree(dist, ignore_errors=True)
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(dist, "assets"))
    for f in glob.glob(os.path.join(HERE, "*.html")) + [os.path.join(HERE, n) for n in ("robots.txt", "sitemap.xml", "llms.txt", ".htaccess", "favicon.ico")]:
        shutil.copy2(f, dist)
    return sum(len(fs) for _, _, fs in os.walk(dist))

def build_extras(paths):
    today = datetime.date.today().isoformat()
    urls = "".join(f'<url><loc>{C["site_url"]}/{"" if p == "index.html" else p}</loc><lastmod>{today}</lastmod></url>\n' for p in paths if p not in NOINDEX)
    open(os.path.join(HERE, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    # Before launch the pages carry a noindex tag; crawlers must still be allowed in to see it, so no Disallow here.
    sitemap_line = "" if C["prelaunch"] else f"\nSitemap: {C['site_url']}/sitemap.xml\n"
    open(os.path.join(HERE, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n{sitemap_line}")
    # Apache / LiteSpeed settings for Hostinger shared hosting
    open(os.path.join(HERE, ".htaccess"), "w").write("""DirectoryIndex index.html
Options -Indexes
ErrorDocument 404 /404.html

<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType text/html "access plus 0 seconds"
  ExpiresByType text/css "access plus 7 days"
  ExpiresByType application/javascript "access plus 7 days"
  ExpiresByType text/javascript "access plus 7 days"
  ExpiresByType image/jpeg "access plus 30 days"
  ExpiresByType image/svg+xml "access plus 30 days"
</IfModule>
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css text/javascript application/javascript image/svg+xml text/plain application/xml
</IfModule>
""")
    svc = "\n".join(f"- [{s['name']}]({C['site_url']}/{s['slug']}.html): {s['card']} Guide covers: {'; '.join(t['h'] for t in s['learn'])}." for s in SERVICES)
    prices = "\n".join(f"- {a}: {b}" for a, b in PRICE_TABLE)
    open(os.path.join(HERE, "llms.txt"), "w").write(f"""# {C['brand']}

> Family-owned masonry based in Linfield, Montgomery County, Pennsylvania: chimney repair and rebuilds, brick and lime mortar repointing, stone veneer installation and repair, steps and walls. The mason who prices a job works on it. Does not sweep chimneys or install liners. Motto: {C['motto']}.

Address: {ADDRESS} (Montgomery County) · Phone: {C['phone']} · Email: {C['email']} · Hours: {C['hours']}
Main service area: Montgomery County, PA. Also Bucks, Lehigh and Berks County.
Towns: {", ".join(t["name"] for t in TOWNS if not t.get("hub"))}.

## Services
{svc}

## Typical 2026 prices (Southeastern PA)
{prices}
- Minimum job: $750.
- Financing: {FIN_LINE}. {C['fin_fine']}
""")
    with open(os.path.join(HERE, "assets/img/favicon.svg"), "w") as f:
        f.write(favicon_svg())
    with open(os.path.join(HERE, "assets/img/logo.svg"), "w") as f:
        f.write(mark(240, light=True).replace('class="mark" ', 'xmlns="http://www.w3.org/2000/svg" ').replace(' aria-hidden="true"', ''))

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "assets/img"), exist_ok=True)
    built = [build_home()] + [build_service(s) for s in SERVICES] + [build_offer_landing(L) for L in OFFER_PAGES]
    built += [build_work(), build_cost(), build_craft(), build_inspection(), build_partners(), build_areas()]
    built += [build_town(t) for t in TOWNS] + [build_credits(), build_privacy(), build_thanks()]
    build_extras(built)
    build_404()
    print(f"Built {len(built)} pages, plus 404.html. {build_dist()} files ready to upload in dist/.")
    import wp_theme
    n, p = wp_theme.build()
    print(f"WordPress theme: {p} pages, {n} files in wp-theme/{wp_theme.SLUG}/ (this is what runs on Hostinger).")
    if C["prelaunch"]: print("  PRE-LAUNCH: pages are marked noindex. Set prelaunch to False on launch day.")
    for k, v in PLACEHOLDERS.items():
        if v in C[k]: print(f"  PLACEHOLDER still in use: {k} = {C[k]}")
    for k in ("booking_url", "form_endpoint", "google_profile"):
        if not C[k]: print(f"  Not set yet: {k}")
