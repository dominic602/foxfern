"""Builds the Lomonaco Masonry Google Ads plan.

Outputs (next to this script):
  Lomonaco-Masonry-Google-Ads-Plan.pdf   the printable plan
  google-ads-editor-keywords.csv         keywords + negatives for Google Ads Editor
  google-ads-editor-ads.csv              responsive search ads for Google Ads Editor

Every headline, description and asset is checked against Google's
character limits before anything is written.
"""
import csv
import html
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
SITE = "https://www.YOURSITE.com"  # replace with the real domain before importing

# ---------------------------------------------------------------- towns
TOWNS = [
    "Lansdale", "Norristown", "Pottstown", "King of Prussia", "Ambler",
    "Collegeville", "Royersford", "Limerick", "Linfield", "Schwenksville",
    "Skippack", "Harleysville", "Souderton", "Telford", "Hatfield",
    "North Wales", "Blue Bell", "Plymouth Meeting", "Conshohocken",
    "Lower Merion", "Ardmore", "Bryn Mawr", "Narberth", "Gladwyne",
    "Jenkintown", "Abington", "Glenside", "Willow Grove", "Horsham",
    "Elkins Park",
]
CHIMNEY_TOWNS = [
    "Lansdale", "Norristown", "Pottstown", "Collegeville", "Royersford",
    "Limerick", "Skippack", "Harleysville", "Souderton", "Blue Bell",
    "Ambler", "Lower Merion",
]

# ---------------------------------------------------------------- shared copy
REP_SHARED_H = [
    "Free On-Site Estimates", "Family-Owned Masonry Crew", "Made To Be Leaned On",
    "Mortar Matched To Your Home", "Serving All Montgomery County",
    "Local Masons Based In Linfield", "Book Your Spring Repointing",
    "Clear Written Quotes", "Lomonaco Masonry",
]
REP_D = [
    "Crumbling mortar lets water in. We grind out old joints and repoint with matched mortar.",
    "Family-owned masons serving Montgomery County. Free on-site estimates, written quotes.",
    "Brick or stone, old or new: we match mortar strength and color so repairs blend in.",
    "Serving Lansdale, Norristown, Pottstown, Collegeville and the Main Line. Call us today.",
]
LIME_D = "Old stone homes need soft lime mortar. We use the right mix so your walls can breathe."
COST_D = "Every quote is itemized and in writing. No pressure, no surprise add-ons. Call us today."

CH_SHARED_H = [
    "Masons, Not Just Sweeps", "Free Chimney Estimates", "Family-Owned Masonry Crew",
    "Made To Be Leaned On", "Stone & Mortar Matched", "Serving All Montgomery County",
    "Stop Freeze-Thaw Damage", "Clear Written Quotes", "Lomonaco Masonry",
]
CH_D = [
    "Loose stones and crumbling joints let water in. We repoint, rebuild and recap chimneys.",
    "We're masons, not a sweep service. Stone and brick matched so your chimney looks original.",
    "Family-owned and serving Montgomery County. Free estimates and clear written quotes.",
    "Fix it before another freeze-thaw season makes it worse. Call or request an estimate.",
]
LEAK_D = "Most leaks start at cracked crowns or failed mortar. We find the source and fix it right."
REBUILD_D = "Leaning or crumbling above the roof? We take it down and rebuild it plumb and tight."


def ex(*kws):
    return [(k, "Exact") for k in kws]


def ph(*kws):
    return [(k, "Phrase") for k in kws]


# ---------------------------------------------------------------- account
# Each ad group: name, keywords, tier, est CPC range (planning estimate),
# start max CPC, ad-group headlines (pinned to position 1), shared set,
# descriptions, final URL slug, display paths.
CAMPAIGNS = [
    {
        "name": "Repointing | Core Exact",
        "budget": {"starter": 16, "aggressive": 32, "dominant": 48},
        "bidding": "Target impression share: top of page, 85%. Max CPC cap $16.",
        "phase2": "Keep impression share if cost per lead is on target; otherwise move to Maximize Conversions.",
        "groups": [
            {
                "name": "Brick Repointing",
                "kw": ex("brick repointing", "repointing brick", "repointing", "repointing near me",
                         "brick repointing near me", "repointing contractor", "repointing company",
                         "repointing services", "brick pointing", "brick pointing near me",
                         "brick mortar repair", "mortar repair", "mortar joint repair"),
                "tier": "1 Ready to hire", "est": "$6 – $14", "bid": 12,
                "h": ["Brick Repointing Experts", "Repointing in Montgomery Co",
                      "Montgomery County Repointing", "Crumbling Mortar? Call Today",
                      "Brick & Stone Repointing", "Repointing Done The Right Way"],
                "shared": REP_SHARED_H, "d": REP_D,
                "url": "/repointing-montgomery-county-pa", "p": ("repointing", "montgomery-co"),
            },
            {
                "name": "Tuckpointing",
                "kw": ex("tuckpointing", "tuck pointing", "tuckpointing near me", "tuck pointing near me",
                         "tuckpointing contractor", "tuckpointing company", "brick tuckpointing",
                         "tuckpointing services", "tuck pointing brick"),
                "tier": "1 Ready to hire", "est": "$6 – $13", "bid": 11,
                "h": ["Tuckpointing Experts", "Tuckpointing Montgomery Co", "Brick Tuckpointing & Repair",
                      "Crumbling Mortar? Call Today", "Tuck Pointing Near You", "Tuckpointing Done Right"],
                "shared": REP_SHARED_H, "d": REP_D,
                "url": "/repointing-montgomery-county-pa", "p": ("tuckpointing", "montgomery-co"),
            },
            {
                "name": "Stone Repointing",
                "kw": ex("stone repointing", "stone pointing", "repointing stone", "stone house repointing",
                         "repointing stone house", "stone wall repointing", "fieldstone repointing",
                         "stone foundation repointing", "stone mortar repair", "stone pointing near me",
                         "stone repointing near me"),
                "tier": "1 Ready to hire", "est": "$6 – $14", "bid": 12,
                "h": ["Stone House Repointing", "Fieldstone Repointing Experts", "Old Stone Homes Repointed",
                      "Lime Mortar For Old Stone", "Stone Wall Pointing & Repair", "Historic Stone Done Right"],
                "shared": REP_SHARED_H, "d": [REP_D[0], REP_D[1], LIME_D, REP_D[3]],
                "url": "/stone-repointing-montgomery-county-pa", "p": ("stone-pointing", "montgomery-co"),
            },
        ],
    },
    {
        "name": "Repointing | Extended",
        "budget": {"starter": 8, "aggressive": 16, "dominant": 24},
        "bidding": "Manual CPC (bids below). Raise bids on ad groups that convert.",
        "phase2": "Maximize Conversions once the campaign logs about 15 leads in 30 days; Target CPA 2–3 weeks later.",
        "groups": [
            {
                "name": "Repointing Phrase",
                "kw": ph("brick repointing", "repointing contractor", "tuckpointing", "tuck pointing",
                         "stone repointing", "brick pointing", "mortar repair", "repoint brick", "repoint stone"),
                "tier": "1 Ready to hire", "est": "$6 – $14", "bid": 9,
                "h": ["Brick Repointing Experts", "Repointing in Montgomery Co", "Tuckpointing Experts",
                      "Crumbling Mortar? Call Today", "Brick & Stone Repointing", "Stone House Repointing"],
                "shared": REP_SHARED_H, "d": REP_D,
                "url": "/repointing-montgomery-county-pa", "p": ("repointing", "montgomery-co"),
            },
            {
                "name": "Repointing + Town",
                "kw": ph("repointing montgomery county", "tuckpointing montgomery county", "repointing montgomery county pa")
                + [(f"{svc} {t.lower()}", "Phrase") for t in TOWNS for svc in ("repointing", "tuckpointing", "brick pointing")],
                "tier": "1 Ready to hire", "est": "$4 – $10", "bid": 8,
                "h": ["Local Repointing Near You", "Your Montgomery County Masons", "Repointing in Montgomery Co",
                      "Brick & Stone Repointing", "Crumbling Mortar? Call Today", "Tuckpointing Montgomery Co"],
                "shared": REP_SHARED_H, "d": REP_D,
                "url": "/repointing-montgomery-county-pa", "p": ("repointing", "near-you"),
            },
            {
                "name": "Historic & Lime Mortar",
                "kw": ph("lime mortar repointing", "lime pointing", "historic repointing", "historic masonry repair",
                         "historic stone repair", "lime mortar contractor", "repointing old stone house",
                         "stone farmhouse repair", "old stone house repair"),
                "tier": "1 Ready to hire", "est": "$5 – $11", "bid": 8,
                "h": ["Lime Mortar Repointing", "Historic Masonry Repointing", "Soft Lime Mortar, Done Right",
                      "Protect Your Old Stone Home", "Breathable Lime Mortar", "Old Homes, Right Materials"],
                "shared": REP_SHARED_H, "d": [LIME_D, REP_D[1], REP_D[2], REP_D[3]],
                "url": "/stone-repointing-montgomery-county-pa", "p": ("lime-mortar", "historic"),
            },
            {
                "name": "Repointing Cost",
                "kw": ph("repointing cost", "tuckpointing cost", "cost to repoint", "repointing estimate",
                         "tuckpointing estimate", "repointing quote", "repointing price", "cost to repoint brick"),
                "tier": "2 Comparing prices", "est": "$4 – $9", "bid": 6,
                "h": ["Repointing Cost? Free Quote", "Know Your Price Up Front", "Free Repointing Estimates",
                      "No-Pressure Estimates", "Fair, Itemized Pricing", "Fast Estimate Scheduling"],
                "shared": REP_SHARED_H, "d": [COST_D, REP_D[1], REP_D[2], REP_D[3]],
                "url": "/repointing-montgomery-county-pa", "p": ("repointing", "free-estimate"),
            },
            {
                "name": "Brick & Masonry Repair",
                "kw": ph("brick repair", "brick wall repair", "brick repair near me", "loose brick repair",
                         "masonry repair", "masonry repair near me", "brick and stone repair"),
                "tier": "3 Broad / adjacent", "est": "$7 – $16", "bid": 7,
                "h": ["Brick & Mortar Repair", "Brick Wall Repair Experts", "Masonry Repair Near You",
                      "Cracked Or Loose Bricks?", "Brick Repair Montgomery Co", "Repairs That Match Your Brick"],
                "shared": REP_SHARED_H, "d": REP_D,
                "url": "/repointing-montgomery-county-pa", "p": ("brick-repair", "montgomery-co"),
            },
        ],
    },
    {
        "name": "Chimney Stone Repair",
        "budget": {"starter": 14, "aggressive": 28, "dominant": 42},
        "bidding": "Manual CPC (bids below). Generic “chimney repair” is bid low on purpose.",
        "phase2": "Maximize Conversions once the campaign logs about 15 leads in 30 days; Target CPA 2–3 weeks later.",
        "groups": [
            {
                "name": "Stone Chimney Repair",
                "kw": ex("stone chimney repair", "stone chimney repair near me", "fieldstone chimney repair",
                         "stone chimney restoration")
                + ph("stone chimney repair", "stone chimney repointing", "stone chimney rebuild",
                     "stone chimney leaking", "rock chimney repair"),
                "tier": "1 Ready to hire", "est": "$8 – $18", "bid": 12,
                "h": ["Stone Chimney Repair", "Stone Chimney Repointing", "Fieldstone Chimney Repair",
                      "Loose Stones On Your Chimney?", "Chimney Repair Montgomery Co", "Stone Chimneys Rebuilt Right"],
                "shared": CH_SHARED_H, "d": CH_D,
                "url": "/chimney-stone-repair-montgomery-county-pa", "p": ("stone-chimney", "repair"),
            },
            {
                "name": "Chimney Repointing & Masonry",
                "kw": ex("chimney repointing", "chimney tuckpointing", "chimney mortar repair",
                         "chimney masonry repair near me", "chimney mason")
                + ph("chimney repointing", "chimney tuck pointing", "chimney masonry repair",
                     "chimney brick repair", "chimney mason near me", "chimney masonry contractor"),
                "tier": "1 Ready to hire", "est": "$8 – $18", "bid": 11,
                "h": ["Chimney Repointing Experts", "Chimney Mortar Repair", "Chimney Masonry Repair",
                      "Crumbling Chimney Mortar?", "Chimney Brick & Stone Repair", "Chimney Repair Montgomery Co"],
                "shared": CH_SHARED_H, "d": CH_D,
                "url": "/chimney-stone-repair-montgomery-county-pa", "p": ("chimney", "repointing"),
            },
            {
                "name": "Chimney Rebuild",
                "kw": ex("chimney rebuild")
                + ph("chimney rebuild", "rebuild chimney", "chimney rebuilding", "chimney rebuild near me",
                     "rebuild chimney above roofline", "chimney rebuild cost", "leaning chimney repair",
                     "crumbling chimney repair"),
                "tier": "1 Ready to hire", "est": "$9 – $20", "bid": 12,
                "h": ["Chimney Rebuilds Done Right", "Rebuild Above The Roofline", "Leaning Or Crumbling Chimney?",
                      "Partial & Full Rebuilds", "Chimney Rebuild Estimates", "Chimney Repair Montgomery Co"],
                "shared": CH_SHARED_H, "d": [REBUILD_D, CH_D[1], CH_D[2], CH_D[3]],
                "url": "/chimney-stone-repair-montgomery-county-pa", "p": ("chimney", "rebuild"),
            },
            {
                "name": "Chimney Crown",
                "kw": ex("cracked chimney crown")
                + ph("chimney crown repair", "chimney crown replacement", "chimney crown",
                     "chimney cap repair", "chimney wash repair"),
                "tier": "1 Ready to hire", "est": "$7 – $15", "bid": 9,
                "h": ["Chimney Crown Repair", "New Chimney Crowns Poured", "Cracked Chimney Crown?",
                      "Keep Water Out Of Chimney", "Crown & Cap Repairs", "Chimney Repair Montgomery Co"],
                "shared": CH_SHARED_H, "d": [LEAK_D, CH_D[1], CH_D[2], CH_D[3]],
                "url": "/chimney-stone-repair-montgomery-county-pa", "p": ("chimney", "crown-repair"),
            },
            {
                "name": "Chimney Leak",
                "kw": ph("chimney leak repair", "leaking chimney", "chimney leaking", "chimney leak",
                         "water leaking from chimney"),
                "tier": "1 Ready to hire", "est": "$8 – $18", "bid": 9,
                "h": ["Leaking Chimney Repair", "Water Coming Down Chimney?", "Chimney Leak Repair",
                      "Find & Fix Chimney Leaks", "Masonry Leak Repairs", "Chimney Repair Montgomery Co"],
                "shared": CH_SHARED_H, "d": [LEAK_D, CH_D[1], CH_D[2], CH_D[3]],
                "url": "/chimney-stone-repair-montgomery-county-pa", "p": ("chimney", "leak-repair"),
            },
            {
                "name": "Chimney Repair General",
                "kw": ex("chimney repair", "chimney repair near me", "chimney repair contractor", "chimney repairs")
                + ph("chimney repair company"),
                "tier": "3 Broad / adjacent", "est": "$10 – $25", "bid": 9,
                "h": ["Chimney Repair Near You", "Chimney Masonry Repair", "Chimney Repair Montgomery Co",
                      "Brick & Stone Chimney Repair", "Chimney Repairs By Masons", "Loose Bricks Or Stones?"],
                "shared": CH_SHARED_H, "d": CH_D,
                "url": "/chimney-stone-repair-montgomery-county-pa", "p": ("chimney", "repair"),
            },
            {
                "name": "Chimney Repair + Town",
                "kw": ph("chimney repair montgomery county", "chimney repair montgomery county pa")
                + [(f"chimney repair {t.lower()}", "Phrase") for t in CHIMNEY_TOWNS],
                "tier": "1 Ready to hire", "est": "$6 – $14", "bid": 10,
                "h": ["Chimney Repair Near You", "Local Chimney Masons", "Chimney Repair Montgomery Co",
                      "Stone Chimney Repair", "Chimney Masonry Repair", "Your Montgomery County Masons"],
                "shared": CH_SHARED_H, "d": CH_D,
                "url": "/chimney-stone-repair-montgomery-county-pa", "p": ("chimney", "near-you"),
            },
        ],
    },
    {
        "name": "Brand",
        "budget": {"starter": 2, "aggressive": 3, "dominant": 4},
        "bidding": "Target impression share: absolute top, 95%. Max CPC cap $3.",
        "phase2": "No change. Brand clicks are cheap and protect your name.",
        "groups": [
            {
                "name": "Lomonaco Masonry",
                "kw": ex("lomonaco masonry", "lomonaco masonry linfield") + ph("lomonaco masonry", "lomonaco mason"),
                "tier": "Brand", "est": "$1 – $3", "bid": 2,
                "h": ["Lomonaco Masonry", "Lomonaco Masonry Official Site", "Made To Be Leaned On"],
                "shared": ["Brick & Stone Repointing", "Stone Chimney Repair", "Family-Owned Masonry Crew",
                           "Free On-Site Estimates", "Serving All Montgomery County", "Local Masons Based In Linfield"],
                "d": [REP_D[1], REP_D[2], CH_D[1], "Repointing, stone chimney repair and rebuilds. Call or request a free estimate today."],
                "url": "/", "p": ("", ""),
            },
        ],
    },
]

NEG_UNIVERSAL = [
    "diy", "how to", "how do", "tutorial", "video", "youtube", "tool", "tools", "grinder",
    "blade", "trowel", "raker", "mortar mix", "quikrete", "sakrete", "home depot", "lowes",
    "menards", "jobs", "job", "hiring", "career", "careers", "salary", "apprentice",
    "course", "training", "school", "class", "definition", "meaning", "what is", "pdf",
    "wiki", "rental", "uk", "london", "australia", "canada", "new jersey", "nj",
    "delaware", "pittsburgh", "pavers", "paver", "concrete driveway", "tile", "grout",
]
NEG_REPOINTING = [
    "pointing gun", "repointing gun", "grout bag", "pointing trowel", "roof", "ridge",
    "pointing device", "laser", "chimney",
]
NEG_CHIMNEY = [
    "sweep", "sweeping", "cleaning", "cleaner", "clean", "creosote", "inspection",
    "liner", "relining", "chimney fire", "damper", "chase cover", "prefab", "metal chimney",
    "flue pipe", "balloon", "swift", "bird", "animal", "raccoon", "santa", "chimney rock",
    "chimney starter", "grill", "fireplace insert", "gas fireplace", "pellet stove", "wood stove",
]

SITELINKS = [
    ("Brick & Stone Repointing", "Matched mortar, tight joints", "Free on-site estimates", "/repointing-montgomery-county-pa"),
    ("Stone Chimney Repair", "Repointing, crowns and rebuilds", "Masons, not a sweep service", "/chimney-stone-repair-montgomery-county-pa"),
    ("Get A Free Estimate", "Tell us about your wall", "We call back the same day", "/estimate"),
    ("See Our Work", "Real local projects", "Before and after photos", "/our-work"),
    ("Towns We Serve", "All of Montgomery County", "Based in Linfield, PA", "/service-area"),
    ("About Our Family", "Family-owned and local", "Made to be leaned on", "/about"),
]
CALLOUTS = [
    "Free Estimates", "Family Owned & Operated", "Mortar Color Matching", "Brick & Stone Masons",
    "Clean Jobsite Every Day", "Written, Itemized Quotes", "Serving Montgomery County", "Fully Insured",
]
SNIPPET_SERVICES = [
    "Brick Repointing", "Stone Repointing", "Tuckpointing", "Lime Mortar Work",
    "Stone Chimney Repair", "Chimney Rebuilds", "Chimney Crowns",
]
SNIPPET_AREAS = [
    "Lansdale", "Norristown", "Pottstown", "Collegeville", "King of Prussia",
    "Blue Bell", "Ambler", "Lower Merion",
]

# ---------------------------------------------------------------- validation
errors = []


def check(label, text, limit):
    if len(text) > limit:
        errors.append(f"{label}: {len(text)} > {limit}: {text!r}")


for c in CAMPAIGNS:
    for g in c["groups"]:
        heads = g["h"] + [h for h in g["shared"] if h not in g["h"]]
        g["all_h"] = heads
        if len(set(heads)) != len(heads):
            errors.append(f"{g['name']}: duplicate headline")
        if not (3 <= len(heads) <= 15):
            errors.append(f"{g['name']}: {len(heads)} headlines")
        if c["name"] != "Brand" and len(heads) != 15:
            errors.append(f"{g['name']}: wants 15 headlines, has {len(heads)}")
        for h in heads:
            check(f"{g['name']} headline", h, 30)
            if "!" in h:
                errors.append(f"{g['name']}: '!' not allowed in headline: {h}")
        if len(g["d"]) != 4 or len(set(g["d"])) != 4:
            errors.append(f"{g['name']}: needs 4 unique descriptions")
        for d in g["d"]:
            check(f"{g['name']} description", d, 90)
        for p in g["p"]:
            check(f"{g['name']} path", p, 15)
        kws = [k for k, _ in g["kw"]]
        if len(set(g["kw"])) != len(g["kw"]):
            errors.append(f"{g['name']}: duplicate keyword")
for t, d1, d2, _ in SITELINKS:
    check("sitelink", t, 25); check("sitelink line", d1, 35); check("sitelink line", d2, 35)
for x in CALLOUTS:
    check("callout", x, 25)
for x in SNIPPET_SERVICES + SNIPPET_AREAS:
    check("snippet", x, 25)

if errors:
    print("\n".join(errors))
    sys.exit(1)

# ---------------------------------------------------------------- CSV export
with open(HERE / "google-ads-editor-keywords.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Campaign", "Ad group", "Keyword", "Criterion Type", "Max CPC"])
    core_exact = set()
    for c in CAMPAIGNS:
        for g in c["groups"]:
            for k, m in g["kw"]:
                w.writerow([c["name"], g["name"], k, m, f"{g['bid']:.2f}"])
                if c["name"] == "Repointing | Core Exact":
                    core_exact.add(k)
    for c in CAMPAIGNS:
        if c["name"] == "Brand":
            continue
        negs = NEG_UNIVERSAL + (NEG_CHIMNEY if c["name"].startswith("Chimney") else NEG_REPOINTING)
        for n in negs:
            w.writerow([c["name"], "", n, "Campaign Negative Phrase", ""])
        if c["name"] != "Brand":
            w.writerow([c["name"], "", "lomonaco", "Campaign Negative Phrase", ""])
    # funnel exact traffic to the Core campaign
    for k in sorted(core_exact):
        w.writerow(["Repointing | Extended", "", k, "Campaign Negative Exact", ""])

with open(HERE / "google-ads-editor-ads.csv", "w", newline="") as f:
    w = csv.writer(f)
    cols = ["Campaign", "Ad group", "Ad type"]
    for i in range(1, 16):
        cols += [f"Headline {i}", f"Headline {i} position"]
    cols += [f"Description {i}" for i in range(1, 5)] + ["Final URL", "Path 1", "Path 2"]
    w.writerow(cols)
    for c in CAMPAIGNS:
        for g in c["groups"]:
            row = [c["name"], g["name"], "Responsive search ad"]
            pinned = set(g["h"][:3]) if c["name"] != "Brand" else {"Lomonaco Masonry", "Lomonaco Masonry Official Site"}
            for i in range(15):
                if i < len(g["all_h"]):
                    h = g["all_h"][i]
                    row += [h, "1" if h in pinned else ""]
                else:
                    row += ["", ""]
            row += g["d"] + [SITE + g["url"], g["p"][0], g["p"][1]]
            w.writerow(row)

# ---------------------------------------------------------------- HTML
E = html.escape
TOTAL = {t: sum(c["budget"][t] for c in CAMPAIGNS) for t in ("starter", "aggressive", "dominant")}
n_kw = sum(len(g["kw"]) for c in CAMPAIGNS for g in c["groups"])
n_groups = sum(len(c["groups"]) for c in CAMPAIGNS)


def money(x):
    return f"${x:,.0f}"


def proj(monthly, cpc_lo=10, cpc_hi=13, cvr_lo=0.07, cvr_hi=0.12):
    clicks_lo, clicks_hi = monthly / cpc_hi, monthly / cpc_lo
    leads_lo, leads_hi = clicks_lo * cvr_lo, clicks_hi * cvr_hi
    return clicks_lo, clicks_hi, leads_lo, leads_hi, monthly / leads_hi, monthly / leads_lo


def table(headers, rows, cls=""):
    th = "".join(f"<th>{h}</th>" for h in headers)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>'


def kw_cell(g):
    if g["name"] == "Repointing + Town":
        base = [k for k, _ in g["kw"] if "montgomery" in k]
        return ("".join(f'<span class="kw ph">"{E(k)}"</span>' for k in base)
                + '<div class="note">Plus <b>"repointing [town]"</b>, <b>"tuckpointing [town]"</b> and '
                  f'<b>"brick pointing [town]"</b> for {len(TOWNS)} towns: {E(", ".join(TOWNS))}.</div>')
    if g["name"] == "Chimney Repair + Town":
        base = [k for k, _ in g["kw"] if "montgomery" in k]
        return ("".join(f'<span class="kw ph">"{E(k)}"</span>' for k in base)
                + f'<div class="note">Plus <b>"chimney repair [town]"</b> for: {E(", ".join(CHIMNEY_TOWNS))}.</div>')
    out = []
    for k, m in g["kw"]:
        out.append(f'<span class="kw ex">[{E(k)}]</span>' if m == "Exact" else f'<span class="kw ph">"{E(k)}"</span>')
    return "".join(out)


kw_sections = []
for c in CAMPAIGNS:
    rows = []
    for g in c["groups"]:
        rows.append([f"<b>{E(g['name'])}</b><div class='note'>{E(g['tier'])}</div>", kw_cell(g),
                     E(g["est"]), f"${g['bid']}"])
    kw_sections.append(
        f"<h3>{E(c['name'])}</h3>"
        + table(["Ad group", "Keywords &nbsp;<span class='note'>[exact] &nbsp;\"phrase\"</span>", "Est. CPC", "Start bid"],
                rows, "kwt"))

ad_sections = []
for c in CAMPAIGNS:
    for g in c["groups"]:
        pinned = g["h"][:3] if c["name"] != "Brand" else ["Lomonaco Masonry", "Lomonaco Masonry Official Site"]
        hl = "".join(
            f'<li class="{"pin" if h in pinned else ""}">{E(h)}<span class="n">{len(h)}</span></li>' for h in g["all_h"])
        ds = "".join(f'<li>{E(d)}<span class="n">{len(d)}</span></li>' for d in g["d"])
        path = "/".join(p for p in g["p"] if p)
        ad_sections.append(f"""
<div class="ad">
  <div class="adhead"><span class="camp">{E(c['name'])}</span> <b>{E(g['name'])}</b>
  <span class="url">yoursite.com/{E(path)}</span></div>
  <div class="adcols"><ol class="hl">{hl}</ol><ol class="ds">{ds}</ol></div>
</div>""")

camp_rows = []
for c in CAMPAIGNS:
    camp_rows.append([f"<b>{E(c['name'])}</b>", ", ".join(E(g["name"]) for g in c["groups"]), E(c["bidding"]),
                      f"${c['budget']['aggressive']}/day"])

budget_rows = []
for c in CAMPAIGNS:
    budget_rows.append([E(c["name"])] + [f"${c['budget'][t]}/day" for t in ("starter", "aggressive", "dominant")])
budget_rows.append(["<b>Total per day</b>"] + [f"<b>${TOTAL[t]}/day</b>" for t in ("starter", "aggressive", "dominant")])
budget_rows.append(["<b>About per month</b>"] + [f"<b>{money(TOTAL[t] * 30.4)}</b>" for t in ("starter", "aggressive", "dominant")])

proj_rows = []
for t, label in (("starter", "Starter"), ("aggressive", "Aggressive"), ("dominant", "Dominant")):
    m = TOTAL[t] * 30.4
    cl, ch, ll, lh, cpl_lo, cpl_hi = proj(m)
    proj_rows.append([label, money(m), f"{cl:.0f} – {ch:.0f}", f"{ll:.0f} – {lh:.0f}", f"{money(cpl_lo)} – {money(cpl_hi)}"])

sitelink_rows = [[E(t), E(a), E(b), E(u)] for t, a, b, u in SITELINKS]

css = """
@page { size: Letter; margin: 0.6in 0.6in 0.7in; }
* { box-sizing: border-box; }
body { font-family: 'Inter', sans-serif; color: #1A1817; font-size: 9.6pt; line-height: 1.45; background: #fff; margin: 0; }
h1, h2, h3 { font-family: 'Cinzel', serif; color: #1A1817; margin: 0; }
h1 { font-size: 25pt; letter-spacing: .02em; line-height: 1.15; }
h2 { font-size: 15pt; margin: 22px 0 4px; padding-bottom: 6px; border-bottom: 1.5px dashed #B4532F; break-after: avoid; }
h3 { font-size: 11pt; margin: 14px 0 6px; color: #B4532F; break-after: avoid; }
p { margin: 6px 0; }
.brand { font-family: 'Cinzel'; font-weight: 700; letter-spacing: .14em; font-size: 10pt; }
.brand span { color: #B4532F; font-weight: 600; }
.sub { font-size: 11pt; color: #4a4542; margin-top: 8px; max-width: 6.2in; }
.meta { font-size: 8.5pt; color: #6b645e; margin-top: 10px; }
.cover { border-left: 4px solid #B4532F; padding: 4px 0 6px 18px; margin: 6px 0 18px; }
.grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin: 12px 0; }
.stat { border: 1px solid #B9AE9C; padding: 10px 12px; box-shadow: 3px 3px 0 #F2EBDF; }
.stat b { display: block; font-family: 'Cinzel'; font-size: 15pt; color: #B4532F; }
.stat span { font-size: 8.2pt; color: #4a4542; }
table { width: 100%; border-collapse: collapse; margin: 6px 0 10px; font-size: 8.6pt; }
th { text-align: left; font-weight: 600; border-bottom: 1.5px solid #1A1817; padding: 5px 6px; font-size: 8pt; text-transform: uppercase; letter-spacing: .04em; }
td { border-bottom: 1px solid #ddd5c8; padding: 5px 6px; vertical-align: top; }
tr { break-inside: avoid; }
table:not(.kwt) { break-inside: avoid; }
.kwt td:nth-child(1) { width: 1.35in; }
.kwt td:nth-child(3), .kwt td:nth-child(4) { white-space: nowrap; width: .7in; }
.kw { display: inline-block; margin: 1px 3px 1px 0; padding: 0 4px; font-size: 8pt; border: 1px solid #ddd5c8; }
.kw.ex { border-color: #B4532F; }
.note { font-size: 7.8pt; color: #6b645e; margin-top: 2px; }
.box { border: 1px solid #B9AE9C; padding: 10px 14px; margin: 10px 0; break-inside: avoid; }
.box.warn { border: 1.5px solid #B4532F; }
.box h4 { margin: 0 0 4px; font-size: 9.6pt; color: #B4532F; text-transform: uppercase; letter-spacing: .05em; }
ul, ol { margin: 4px 0; padding-left: 18px; }
li { margin: 2px 0; }
.two { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.ad { border: 1px solid #ddd5c8; padding: 8px 10px; margin: 0 0 10px; break-inside: avoid; }
.adhead { font-size: 9pt; margin-bottom: 4px; }
.adhead .camp { font-size: 7.5pt; text-transform: uppercase; letter-spacing: .05em; color: #6b645e; margin-right: 6px; }
.adhead .url { float: right; font-size: 8pt; color: #6b645e; }
.adcols { display: grid; grid-template-columns: 1fr 1.45fr; gap: 14px; }
.adcols ol { margin: 0; padding-left: 20px; font-size: 8.3pt; }
.adcols li { margin: 0; }
.adcols li.pin { font-weight: 600; }
.adcols li.pin::after { content: ' \\2022 pin 1'; color: #B4532F; font-size: 7pt; font-weight: 500; }
.n { color: #a39b91; font-size: 7pt; margin-left: 5px; }
.page { break-before: page; }
.src li { font-size: 8pt; word-break: break-all; }
.chk li { list-style: none; margin-left: -16px; }
.chk li::before { content: '\\2610  '; color: #B4532F; }
.mason { height: 0; border-top: 1px dashed #B9AE9C; margin: 14px 0; }
"""

def ul(items, cls=""):
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


agg = TOTAL["aggressive"] * 30.4
a_cl, a_ch, a_ll, a_lh, a_cpl_lo, a_cpl_hi = proj(agg)

doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&display=swap" rel="stylesheet">
<style>{css}</style></head><body>

<div class="brand">LOMONACO <span>MASONRY</span></div>
<div class="cover">
  <h1>Google Ads Plan:<br>Repointing &amp; Chimney Stone Repair</h1>
  <div class="sub">Keyword research, bidding, budgets and ad copy for showing up first in Montgomery County, PA, with repointing as the lead service and stone chimney repair close behind.</div>
  <div class="meta">Prepared December 10, 2026 &nbsp;·&nbsp; Target area: Montgomery County, PA &nbsp;·&nbsp; Home base: Linfield, PA</div>
</div>

<div class="grid">
  <div class="stat"><b>4</b><span>campaigns: Repointing Core, Repointing Extended, Chimney Stone Repair, Brand</span></div>
  <div class="stat"><b>{n_groups}</b><span>ad groups with {n_kw} keywords, each with its own ad</span></div>
  <div class="stat"><b>{money(agg)}</b><span>per month at the recommended Aggressive level (${TOTAL['aggressive']}/day)</span></div>
  <div class="stat"><b>{a_ll:.0f}–{a_lh:.0f}</b><span>estimated leads a month at that level (calls + forms)</span></div>
</div>

<h2>The plan in one page</h2>
<ul>
<li><b>Own the repointing searches.</b> Your core repointing, tuckpointing and stone-pointing keywords run in their own exact-match campaign on <b>Target Impression Share</b> (top of page, 85%, max $16 a click). That is the setting for &ldquo;aggressive&rdquo;: Google bids whatever it takes, up to your cap, to keep you near the top.</li>
<li><b>Catch the long tail cheaply.</b> A second repointing campaign picks up town searches (&ldquo;repointing Lansdale&rdquo;), historic and lime-mortar work, price shoppers and general brick repair on manual bids.</li>
<li><b>Lead chimney work with &ldquo;stone&rdquo; and &ldquo;mason.&rdquo;</b> Generic &ldquo;chimney repair&rdquo; is crowded with sweep companies and lead-sellers. We bid hardest on stone chimney repair, chimney repointing, rebuilds and crowns, and keep generic chimney bids low.</li>
<li><b>Only Montgomery County.</b> Ads show only to people physically in the county (not people just interested in it), with bid boosts near Linfield and on the Main Line.</li>
<li><b>Seasonal budget.</b> Start at Starter level now (winter), with &ldquo;book your spring repointing&rdquo; messaging and winter chimney leaks. Go Aggressive March 1, and Dominant April–June if leads cost what we want.</li>
<li><b>Move to smart bidding once the data is there.</b> After roughly 15 leads per campaign in 30 days, switch to Maximize Conversions, then Target CPA.</li>
</ul>

<div class="box warn"><h4>Read first: where these numbers come from</h4>
Search volumes and click prices for single counties are not public, and the Ahrefs account connected here is on a free plan that can&rsquo;t return keyword data. The CPC ranges in this plan are <b>planning estimates</b>, based on published 2025–2026 home-services benchmarks (contractor clicks commonly run $10–$35, with roofing-type trades at the high end) and how masonry terms usually price. Before launch, open <b>Google Keyword Planner</b> (free inside any Google Ads account), set the location to Montgomery County, PA, paste in the keywords from the attached sheet, and use its &ldquo;top of page bid (high range)&rdquo; column to tune the start bids.</div>

<h2>Who you are bidding against</h2>
<p>A look at local listings shows three kinds of advertisers on these searches:</p>
<ul>
<li><b>Chimney service companies</b>, such as Gannon Chimney Repair (Willow Grove) and Estates Chimney (Upper Bucks and Montgomery County). They own &ldquo;chimney repair&rdquo; and lean on sweeping and inspections.</li>
<li><b>Pointing and restoration specialists</b>, such as DiMaria Masonry Restoration (Abington), Disciple Masonry (Ambler area), Anthony Verderame Brick &amp; Stone Pointing and Premier Pointing, mostly working the eastern county and the Main Line.</li>
<li><b>Lead marketplaces</b> (Angi, HomeAdvisor), which buy the same keywords and resell the lead to several contractors.</li>
</ul>
<p><b>Your angles:</b> (1) stone. Montgomery County is full of 1700s–1900s fieldstone homes and stone chimneys, and few ads speak to them directly. (2) &ldquo;Masons, not just sweeps&rdquo; for chimney work. (3) Family-owned, one crew, a written quote. (4) A home base in western Montgomery County, where fewer specialists are based. After two weeks, check <b>Auction Insights</b> in Google Ads to see who is actually showing next to you.</p>

<div class="page"></div>
<h2>Account structure</h2>
{table(["Campaign", "Ad groups", "Bidding (launch)", "Aggressive budget"], camp_rows)}
<p class="note">Why split Core and Extended: the core exact-match keywords get their own budget and the impression-share bidding, so cheaper long-tail traffic never starves them. The Core keywords are also added as negatives in Extended so each search goes to one place.</p>

<h2>Keyword research</h2>
<p><b>Tier 1</b> means ready to hire, <b>Tier 2</b> means comparing prices, and <b>Tier 3</b> means broad or related. [Brackets] are exact match and &ldquo;quotes&rdquo; are phrase match. Broad match stays off until smart bidding has conversion data.</p>
{''.join(kw_sections)}

<h3>Negative keywords</h3>
<p>Load these as shared negative lists before launch, then add more from the search-terms report every few days for the first month.</p>
<div class="two">
<div><b>All campaigns</b><p class="note">{E(", ".join(NEG_UNIVERSAL))}</p>
<b>Repointing campaigns</b><p class="note">{E(", ".join(NEG_REPOINTING))}. &ldquo;Chimney&rdquo; is blocked here so chimney searches go to the chimney campaign.</p></div>
<div><b>Chimney campaign</b><p class="note">{E(", ".join(NEG_CHIMNEY))}</p>
<p class="note">If you do chimney flashing or liners, take &ldquo;liner&rdquo; off this list. Philadelphia is not blocked, because location targeting already limits ads to people in the county. Watch the search terms report for it.</p></div>
</div>

<div class="page"></div>
<h2>Bidding strategy</h2>
<h3>Phase 1: launch (weeks 1–6)</h3>
<ul>
<li><b>Repointing Core:</b> Target Impression Share, top of page, 85%, max CPC limit $16. If the cost per lead gets too high, lower the target to 70% before you lower the cap.</li>
<li><b>Repointing Extended and Chimney:</b> Manual CPC with the start bids in the keyword tables. Each week, raise bids 10–15% on ad groups that bring leads and lose impression share to <i>rank</i>, and cut bids on ones that spend without leads.</li>
<li><b>Brand:</b> Target Impression Share, absolute top, 95%, $3 cap.</li>
<li>Enhanced CPC is no longer offered on Search campaigns, so manual bids are true manual.</li>
</ul>
<h3>Phase 2: smart bidding (about month 2–3)</h3>
<ul>
<li>When a campaign records about <b>15 or more leads in 30 days</b>, switch it to <b>Maximize Conversions</b>.</li>
<li>After 2–3 stable weeks, add a <b>Target CPA</b> set at your real cost per lead (start 10–20% above it, then tighten).</li>
<li>If a campaign never reaches 15 leads a month, merge its best ad groups into a sibling campaign rather than running smart bidding on thin data.</li>
<li>Later, import <b>booked jobs</b> with their dollar value (offline conversions) so Google learns which searches turn into real work, not only phone calls.</li>
</ul>

<h3>Bid adjustments</h3>
{table(["Adjustment", "Setting", "Why"], [
    ["Near home base", "+15% within 15 miles of 1153 Main St, Linfield", "Shorter drives and more jobs per day around Limerick, Royersford, Collegeville, Pottstown and Schwenksville"],
    ["Main Line ZIPs (test)", "+15% on 19003, 19010, 19035, 19072, 19096", "Older stone homes and larger budgets in Ardmore, Bryn Mawr, Gladwyne, Narberth and Wynnewood"],
    ["Mobile", "No change at launch", "Most of these searches happen on phones. Make sure the call button works."],
    ["Overnight", "Pause ads 10pm–6am", "Night clicks rarely turn into booked work, and no one answers the phone then"],
    ["Weekday mornings", "+10% 7–11am Mon–Fri", "Homeowners call contractors early. Check after 30 days and keep it only if it holds up."],
])}

<div class="page"></div>
<h2>Budget</h2>
{table(["Campaign", "Starter", "Aggressive (recommended)", "Dominant"], budget_rows)}
<h3>What each level could produce</h3>
{table(["Level", "Per month", "Clicks", "Leads", "Cost per lead"], proj_rows)}
<p class="note">These are estimates, not guarantees. They assume an average click of $10–$13 and 7–12% of clicks turning into a call or form, which is typical for well-built home-service accounts with a dedicated landing page. Published benchmarks for contractor cost per lead range widely, from about $45 to over $160. In practice, cost per lead usually climbs somewhat at higher budgets, because the extra clicks come from pricier positions and broader searches.</p>
<div class="box"><h4>Is it worth it? Plug in your own numbers</h4>
Monthly ad spend &divide; leads = cost per lead. Leads &times; your close rate &times; your average job = revenue.<br>
<i>Example only:</i> {a_ll:.0f}–{a_lh:.0f} leads &times; 25% close rate &times; $3,500 average job &asymp; <b>{money(a_ll*.25*3500)}–{money(a_lh*.25*3500)}</b> in work from {money(agg)} of ads. Replace the 25% and $3,500 with your real close rate and job size.</div>

<h2>Targeting &amp; settings checklist</h2>
<div class="two"><div>
<ul class="chk">
<li>Network: <b>Search only.</b> Turn off Display Network and Search Partners.</li>
<li>Location: <b>Montgomery County, Pennsylvania</b> (target it as a county).</li>
<li>Location option: <b>&ldquo;Presence: people in or regularly in your targeted locations&rdquo;</b>, not &ldquo;interest&rdquo;.</li>
<li>Language: English.</li>
<li>Ad schedule: 6am–10pm, every day. Call ads only when someone can answer.</li>
<li>Ad rotation: Optimize (default).</li>
</ul></div><div>
<ul class="chk">
<li><b>Turn off auto-apply recommendations</b> (they add broad match and raise budgets).</li>
<li><b>Turn off automatically created assets</b> and any AI-generated images. Use only real photos of real jobs.</li>
<li>Link your <b>Google Business Profile</b> for the location asset.</li>
<li>Set up conversion tracking before spending a dollar (next page).</li>
<li>Complete <b>advertiser verification</b> when Google asks for it.</li>
</ul></div></div>

<div class="page"></div>
<h2>Ad copy: responsive search ads</h2>
<p>One ad per ad group, with 15 headlines (30 characters max) and 4 descriptions (90 max). <b>Bold</b> headlines are pinned to position 1 so the search term always shows first. The rest rotate freely. Small grey numbers are character counts. Run each ad unchanged for 30 days before testing a second version.</p>
{''.join(ad_sections)}

<div class="page"></div>
<h2>Ad assets (extensions)</h2>
<h3>Sitelinks</h3>
{table(["Link text", "Line 1", "Line 2", "Page"], sitelink_rows)}
<div class="two"><div>
<h3>Callouts</h3>{ul([E(x) for x in CALLOUTS])}
<p class="note">Only use &ldquo;Fully Insured&rdquo; if you carry liability insurance and can show proof.</p>
</div><div>
<h3>Structured snippets</h3>
<p><b>Services:</b> {E(", ".join(SNIPPET_SERVICES))}</p>
<p><b>Neighborhoods:</b> {E(", ".join(SNIPPET_AREAS))}</p>
<h3>Also add</h3>
{ul(["<b>Call asset</b> with your business number, shown only during business hours", "<b>Location asset</b> from your Google Business Profile", "<b>Image assets:</b> 4–6 real photos of finished repointing and stone chimney jobs (square and landscape)", "<b>Lead form asset</b> (optional test): name, phone, town, &ldquo;brick, stone or chimney?&rdquo;"])}
</div></div>

<div class="page"></div>
<h2>Landing pages</h2>
<p>Don&rsquo;t send ads to the home page. Build two pages, plus a stone-repointing variant:</p>
{table(["Page", "Headline (H1)", "Used by"], [
    ["/repointing-montgomery-county-pa", "Brick &amp; Stone Repointing in Montgomery County, PA", "Brick Repointing, Tuckpointing, Phrase, Town, Cost, Brick Repair"],
    ["/stone-repointing-montgomery-county-pa", "Stone House Repointing with Matched &amp; Lime Mortar", "Stone Repointing, Historic &amp; Lime Mortar"],
    ["/chimney-stone-repair-montgomery-county-pa", "Stone Chimney Repair, Repointing &amp; Rebuilds", "All chimney ad groups"],
])}
<ul>
<li><b>At the top:</b> a tap-to-call button, a short form (name, phone, town, service, optional photo upload) and one real project photo.</li>
<li><b>Then:</b> the problem (crumbling mortar lets water in), how you fix it (grind out, mortar matched in strength and color, cure), 3–4 real before-and-after photos, the list of towns you serve, and an FAQ covering price factors and when in the year the work can be done.</li>
<li><b>Trust:</b> family-owned, insurance, written quotes, the motto &ldquo;Made to be leaned on.&rdquo;</li>
<li><b>Speed:</b> under 3 seconds on a phone. Compress photos.</li>
</ul>

<h2>Conversion tracking</h2>
{table(["Conversion", "Type", "Count as lead?"], [
    ["Calls from ads (call asset), 60 seconds or longer", "Primary", "Yes"],
    ["Calls from the website via a Google forwarding number, 60 seconds or longer", "Primary", "Yes"],
    ["Estimate form submitted (thank-you page)", "Primary", "Yes, with enhanced conversions for leads"],
    ["Tap-to-call clicks, Business Profile calls and directions", "Secondary", "Watch only"],
    ["Booked job, with its value (imported later from your job list)", "Primary (phase 2)", "Yes, the best signal"],
])}

<div class="page"></div>
<h2>Seasonal calendar</h2>
<p>Most masonry guidance calls for temperatures above about 40&deg;F for mortar work, so repointing demand follows the weather. Chimney work peaks before and after heating season.</p>
{table(["Months", "Budget level", "Focus"], [
    ["Dec – Feb", "Starter", "&ldquo;Book your spring repointing&rdquo; and free estimates. Chimney leaks and winter damage. Build the waiting list."],
    ["March", "Aggressive", "Spring push. Freeze-thaw damage is visible. Turn on all repointing ad groups at full bids."],
    ["Apr – Jun", "Dominant (if cost per lead is on target)", "Peak repointing season. Raise the Core impression share target to 90%."],
    ["Jul – Aug", "Aggressive", "Steady repointing. Start chimney &ldquo;before heating season&rdquo; messaging in late August."],
    ["Sep – Nov", "Aggressive, chimney-heavy", "Move about 10% of the budget from Extended to Chimney. Crowns, repointing and rebuilds before winter."],
])}

<h2>Launch roadmap: first 90 days</h2>
{table(["When", "What to do"], [
    ["Before launch", "Build the landing pages. Set up conversion tracking and call tracking. Link Business Profile. Import the keyword and ad sheets. Load negatives. Check bids in Keyword Planner. Upload real photos. Work through the compliance box below."],
    ["Week 1–2", "Launch at Starter. Read the search-terms report every 2–3 days and add negatives. Answer every call, since ads stop working when calls go to voicemail."],
    ["Week 3–4", "Look at impression share lost to rank vs. budget. Raise bids where you lose to rank and leads are good; raise the budget where you lose to budget. Check Auction Insights."],
    ["Month 2", "Go to Aggressive (March 1). Review results by town and ZIP and adjust bids. Pause keywords with 40+ clicks and no leads."],
    ["Month 3", "Switch campaigns with 15+ leads/month to Maximize Conversions. Test a second ad in your two biggest ad groups. Start recording which leads became booked jobs."],
])}
<h3>Weekly routine (20 minutes)</h3>
{ul(["Search terms: add negatives, and move good new terms into the right ad group as keywords", "Spend vs. leads by ad group; adjust bids 10–15% at a time, never more than once a week per ad group", "Impression share on Core: aim for 70%+ top of page", "Listen to a few call recordings or check form quality, and mark junk leads"])}

<h3>Targets to judge it by</h3>
{table(["Metric", "Target"], [
    ["Top-of-page impression share, Repointing Core", "70%+ (85% goal)"],
    ["Click-through rate", "6%+ on Tier 1 ad groups"],
    ["Click-to-lead rate", "8%+"],
    ["Cost per lead", "Under $130 repointing, under $160 chimney (starting targets; revise after 60 days)"],
    ["Booked jobs from ads", "Track monthly. This is the number that matters."],
])}

<div class="box warn"><h4>Compliance &amp; claims: check before launch</h4>
<ul>
<li><b>PA home improvement registration number.</b> The Pennsylvania Attorney General says registered contractors must include their HIC registration number in all advertisements, contracts, estimates and proposals used in Pennsylvania. Paid ads and their landing pages are advertising, which conflicts with the plan to leave the number off the website. A callout such as &ldquo;PA HIC #PA0XXXXX&rdquo; fits Google&rsquo;s 25-character limit. Confirm with the AG&rsquo;s office (1-888-520-6680) or your attorney how this applies to you.</li>
<li><b>Only claim what&rsquo;s true:</b> free estimates, fully insured, any warranty. Remove any callout or headline you can&rsquo;t back up.</li>
<li><b>No &ldquo;#1&rdquo; or &ldquo;best&rdquo;</b> unless a third party verifies it. Google rejects those claims.</li>
<li><b>Google Local Services Ads:</b> I couldn&rsquo;t confirm that masonry or chimney repair is an eligible category. Check eligibility with your Linfield address on Google&rsquo;s Local Services site. If it is, it can run alongside this plan.</li>
</ul></div>

<h2>Sources</h2>
<ol class="src">
<li>LocaliQ, Home Services Search Advertising Benchmarks: localiq.com/blog/home-services-search-advertising-benchmarks/</li>
<li>WordStream, Home Services Benchmarks 2025: wordstream.com/wp-content/uploads/2025/06/ws-guide-home-services-benchmarks-2025.pdf</li>
<li>Search Engine Land, Google Ads costs rising but conversion rates improved in 2025: searchengineland.com/google-ads-costs-rising-but-conversion-rates-improved-in-2025-477927</li>
<li>Hook Agency, Google Ads cost for contractors: hookagency.com/blog/google-ads-cost-for-contractors/</li>
<li>PA Attorney General, Contractor FAQ and HICPA: attorneygeneral.gov/protect-yourself/home-improvement/ &middot; hic.attorneygeneral.gov</li>
<li>Google, Getting started with Local Services Ads: support.google.com/localservices/answer/6224841</li>
<li>Competitor listings: angi.com/companylist/us/pa/montgomery/masonry.htm &middot; angi.com/companylist/us/pa/montgomery/chimney-repair.htm &middot; homeadvisor.com (Montgomery County tuckpointing pages)</li>
</ol>
<div class="mason"></div>
<p class="note">Companion files: google-ads-editor-keywords.csv and google-ads-editor-ads.csv, ready to import in Google Ads Editor once the four campaigns exist. Replace &ldquo;YOURSITE.com&rdquo; with your domain first.</p>
</body></html>"""

(HERE / "plan.html").write_text(doc)

# ---------------------------------------------------------------- PDF
render = f"""
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://{HERE / "plan.html"}', {{ waitUntil: 'networkidle' }});
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({{ path: '{HERE / "Lomonaco-Masonry-Google-Ads-Plan.pdf"}', format: 'Letter', printBackground: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="font-family:Inter,sans-serif;font-size:7pt;color:#8a8279;width:100%;padding:0 0.6in;display:flex;justify-content:space-between"><span>Lomonaco Masonry · Google Ads Plan · December 2026</span><span><span class=pageNumber></span> / <span class=totalPages></span></span></div>',
    margin: {{ top: '0.6in', bottom: '0.7in', left: '0.6in', right: '0.6in' }} }});
  await b.close();
}})();
"""
subprocess.run(["node", "-e", render], check=True)
print("ok:", n_groups, "ad groups,", n_kw, "keywords; totals", TOTAL)
