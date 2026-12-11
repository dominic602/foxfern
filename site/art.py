"""Hand-drawn line art for the site: mason's tools, materials, a folding rule, a maker's stamp and a county map.

Every drawing is plain SVG written by hand (no generated images). Colours come from CSS classes so the same
drawing works on white, cream, terracotta and black:
  .ln  outline stroke        .fa light fill (limestone)   .fb mid fill (sandstone / wood)
  .fc  terracotta fill       .fd deep terracotta fill     .s1 / .s2 heavy strokes for outlined bars
"""

def _svg(vb, body, cls="", label=""):
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="art {cls}" viewBox="{vb}" {aria}>{body}</svg>'

def trowel(cls=""):
    # brick trowel: terracotta blade like the keystone in the logo, wooden handle
    return _svg("0 0 200 60", """
<path class="fc ln" d="M4 30 L108 8 Q119 30 108 52 Z"/>
<path class="ln thin" d="M16 30 H104"/>
<path class="fa ln" d="M111 27 H134 V33 H111 Z"/>
<path class="fd ln" d="M134 24 H143 V36 H134 Z"/>
<path class="fb ln" d="M143 23 C162 20 186 21 194 26 C198 28.5 198 31.5 194 34 C186 39 162 40 143 37 Z"/>
<path class="ln thin" d="M152 27 C168 25.5 182 26 190 28.5"/>""", cls)

def level(cls=""):
    return _svg("0 0 220 44", """
<rect class="fa ln" x="3" y="8" width="214" height="28" rx="2"/>
<path class="fb ln" d="M3 10 Q3 8 5 8 H19 V36 H5 Q3 36 3 34 Z"/><path class="fb ln" d="M217 10 Q217 8 215 8 H201 V36 H215 Q217 36 217 34 Z"/>
<rect class="ln" fill="#fff" x="92" y="13" width="36" height="18" rx="2"/>
<rect class="fc" x="96" y="18" width="28" height="8" rx="4" opacity=".35"/>
<ellipse class="ln" fill="#fff" cx="110" cy="22" rx="5" ry="3.2"/>
<path class="ln thin" d="M102 15 V29 M118 15 V29"/>
<rect class="ln" fill="none" x="38" y="15" width="34" height="14" rx="7"/><rect class="ln" fill="none" x="148" y="15" width="34" height="14" rx="7"/>""", cls)

def plumb(cls=""):
    return _svg("0 0 60 150", """
<path class="ln" d="M30 0 V44"/>
<rect class="fb ln" x="22" y="44" width="16" height="8" rx="1"/>
<path class="fc ln" d="M16 52 H44 C44 78 37 104 30 140 C23 104 16 78 16 52 Z"/>
<path class="ln thin" d="M17 63 H43 M19 74 H41"/>""", cls)

def jointer(cls=""):
    d = "M10 36 C40 36 52 14 84 14 H116 C148 14 160 36 190 36"
    return _svg("0 0 200 50", f'<path class="s1" d="{d}"/><path class="s2" d="{d}"/>', cls)

def hammer(cls=""):
    return _svg("0 0 200 80", """
<path class="fb ln" d="M46 31 H184 Q196 31 196 38 Q196 45 184 45 H46 Z"/>
<path class="fc ln" d="M150 31 H184 Q196 31 196 38 Q196 45 184 45 H150 Z"/>
<path class="ln thin" d="M160 31 V45 M170 31 V45 M180 31 V45"/>
<path class="fa ln" d="M20 6 H46 V30 L44 48 L40 74 H26 L22 48 L20 30 Z"/>
<path class="ln thin" d="M20 30 H46"/>""", cls)

def brick(cls=""):
    return _svg("0 0 190 90", """
<path class="fc ln" d="M8 42 L38 22 H180 L150 42 Z"/>
<path class="fd ln" d="M52 36 L65 27 H138 L125 36 Z"/>
<path class="fc ln" d="M8 42 H150 V82 H8 Z"/>
<path class="fd ln" d="M150 42 L180 22 V62 L150 82 Z"/>""", cls)

def bucket(cls=""):
    return _svg("0 0 120 120", """
<path class="ln" fill="none" d="M24 40 C24 2 96 2 96 40"/>
<path class="fb ln" d="M26 38 C36 24 50 30 60 24 C72 18 86 28 94 38 Z"/>
<path class="fa ln" d="M22 40 H98 L90 112 H30 Z"/>
<rect class="fc ln" x="18" y="36" width="84" height="8"/>
<path class="ln thin" d="M24.5 62 H95.5 M27 92 H93"/>""", cls)

def clipboard(cls=""):
    rows = "".join(f'<rect class="ln" fill="none" x="28" y="{y}" width="9" height="9"/><path class="ln thin" d="M44 {y+4.5} H76"/>' for y in (46, 70, 94))
    return _svg("0 0 104 130", f"""
<rect class="fb ln" x="8" y="12" width="88" height="114" rx="3"/>
<rect class="fa ln" x="18" y="26" width="68" height="92"/>
<path class="fc ln" d="M36 6 H68 V20 H36 Z"/>
{rows}
<path class="ln" fill="none" stroke-width="3" d="M29 50 L32 53 L38 45"/>""", cls)

def lime_sack(cls=""):
    return _svg("0 0 110 130", """
<path class="fa ln" d="M18 20 L92 20 L99 120 Q55 127 11 120 Z"/>
<path class="fb ln" d="M18 20 L27 6 H83 L92 20 Z"/>
<rect class="fc ln" x="22" y="56" width="66" height="30"/>
<text x="55" y="78" text-anchor="middle" class="tx">LIME</text>""", cls)

def fieldstone(cls=""):
    return _svg("0 0 170 100", """
<path class="fb ln" d="M10 64 C8 46 26 38 48 40 C66 41 74 52 72 66 C70 82 50 90 30 88 C16 86 11 78 10 64 Z"/>
<path class="fa ln" d="M66 44 C70 26 90 14 112 18 C132 22 140 36 134 52 C128 66 108 70 88 66 C74 63 64 56 66 44 Z"/>
<path class="fb ln" d="M76 74 C84 66 104 66 120 70 C140 74 160 72 162 84 C164 94 146 96 122 96 C96 96 74 92 76 74 Z"/>
<path class="fc ln" d="M134 30 C140 18 156 16 162 28 C166 38 160 52 148 52 C138 52 130 42 134 30 Z"/>""", cls)

def flashing(cls=""):
    return _svg("0 0 150 100", """
<path class="fc ln" d="M40 30 H120 V72 H40 Z"/>
<path class="fd ln" d="M120 72 L146 92 H66 L40 72 Z"/>
<ellipse class="fc ln" cx="40" cy="51" rx="14" ry="21"/>
<path class="ln thin" fill="none" d="M40 44 C46 44 47 58 40 58 C35 58 34 47 40 47"/>
<path class="ln thin" d="M60 30 V72 M80 30 V72 M100 30 V72"/>""", cls)

def fireplace(cls=""):
    # stone surround with a wooden mantel, an arched firebox with the logo's keystone, and a stone hearth
    return _svg("0 0 160 132", """
<rect class="fb ln" x="6" y="18" width="148" height="11" rx="1.5"/>
<rect class="fa ln" x="16" y="29" width="128" height="88"/>
<path class="ln thin" d="M16 52 H48 M112 52 H144 M34 29 V52 M126 29 V52 M16 84 H46 M114 84 H144 M30 52 V84 M130 52 V84 M24 84 V117 M136 84 V117"/>
<path class="fd ln" d="M48 117 V80 A32 32 0 0 1 112 80 V117 Z"/>
<path class="fc ln" d="M72 46 H88 L84.5 61 H75.5 Z"/>
<path class="fc ln" d="M80 82 C90 92 93 101 87 110 C85 104 82 102 80 98 C78 103 74 105 73 110 C67 101 70 92 80 82 Z"/>
<rect class="fb ln" x="62" y="108" width="36" height="7" rx="3.5"/>
<rect class="fa ln" x="4" y="117" width="152" height="11" rx="1"/>""", cls)

def lintel(cls=""):
    # a window in a brick wall, with the steel lintel bearing on the brick past each side of the opening
    courses = "".join(f'<path class="ln thin" d="M6 {y} H174"/>' for y in range(18, 116, 14))
    heads = "".join(f'<path class="ln thin" d="M{x} {y} V{y+14}"/>' for i, y in enumerate(range(4, 116, 14))
                    for x in range(22 + (i % 2) * 14, 174, 28))
    return _svg("0 0 180 120", f"""
<rect class="fc ln" x="6" y="4" width="168" height="112"/>
{courses}{heads}
<rect class="fa ln" x="54" y="54" width="72" height="62"/>
<path class="ln thin" d="M90 54 V116 M54 85 H126"/>
<path class="fd ln" d="M38 44 H142 V54 H38 Z"/>
<path class="ln" d="M38 44 V54 M142 44 V54"/>""", cls)

TOOLS = {"trowel": trowel, "level": level, "plumb": plumb, "jointer": jointer, "hammer": hammer, "brick": brick,
         "bucket": bucket, "clipboard": clipboard, "lime": lime_sack, "stone": fieldstone, "flashing": flashing,
         "fireplace": fireplace, "lintel": lintel}

def folding_rule(width=2400):
    """A wooden folding rule laid along a section edge: ticks every 1/4 inch, a number every inch, hinges every 6."""
    inch = 48
    parts = [f'<rect width="{width}" height="40" class="rule-bg"/>', '<path class="rule-edge" d="M0 0.5 H%d M0 39.5 H%d"/>' % (width, width)]
    ticks = []
    for i in range(0, width // (inch // 4) + 1):
        x = i * inch / 4
        h = 14 if i % 4 == 0 else (9 if i % 2 == 0 else 6)
        ticks.append(f"M{x:.1f} 0 V{h} M{x:.1f} 40 V{40 - h}")
    parts.append(f'<path class="rule-tick" d="{" ".join(ticks)}"/>')
    for n in range(1, width // inch + 1):
        x = n * inch
        if n % 6 == 0:
            parts.append(f'<circle class="rule-hinge" cx="{x}" cy="20" r="5"/>')
        else:
            parts.append(f'<text class="rule-num" x="{x}" y="25" text-anchor="middle">{n}</text>')
    return (f'<svg class="rule" viewBox="0 0 {width} 40" preserveAspectRatio="xMinYMid slice" aria-hidden="true">'
            + "".join(parts) + "</svg>")

def stamp(mark_svg, text="LOMONACO MASONRY · MADE TO BE LEANED ON · ", uid="st"):
    """A maker's stamp, like the name pressed into the frog of an old brick."""
    return f"""<svg class="stamp" viewBox="0 0 200 200" aria-hidden="true">
<defs><path id="{uid}" d="M100 100 m-74 0 a74 74 0 1 1 148 0 a74 74 0 1 1 -148 0"/></defs>
<circle cx="100" cy="100" r="96" class="st-fill"/>
<circle cx="100" cy="100" r="92" class="st-ring"/><circle cx="100" cy="100" r="56" class="st-ring"/>
<text class="st-text"><textPath href="#{uid}" textLength="452" lengthAdjust="spacing">{text}</textPath></text>
<g transform="translate(58 58)">{mark_svg}</g></svg>"""

# ---------------------------------------------------------------- county map
# Approximate county outlines (lon, lat), projected x=(lon+76.45)*400, y=(40.85-lat)*520. A sketch, not survey-accurate.
COUNTIES = {
    "berks": [(-76.44, 40.50), (-76.15, 40.58), (-75.89, 40.67), (-75.73, 40.54), (-75.53, 40.44), (-75.70, 40.25),
              (-75.88, 40.17), (-76.15, 40.18), (-76.30, 40.28), (-76.44, 40.37)],
    "lehigh": [(-75.89, 40.67), (-75.55, 40.79), (-75.47, 40.76), (-75.40, 40.65), (-75.33, 40.56), (-75.40, 40.50),
               (-75.48, 40.44), (-75.53, 40.44), (-75.73, 40.54)],
    "montgomery": [(-75.53, 40.44), (-75.48, 40.44), (-75.33, 40.32), (-75.10, 40.17), (-75.01, 40.13), (-75.10, 40.05),
                   (-75.21, 40.05), (-75.28, 39.98), (-75.36, 40.04), (-75.45, 40.10), (-75.54, 40.18), (-75.62, 40.23),
                   (-75.70, 40.25)],
    "bucks": [(-75.48, 40.44), (-75.40, 40.50), (-75.33, 40.56), (-75.19, 40.61), (-75.06, 40.48), (-74.94, 40.34),
              (-74.85, 40.24), (-74.73, 40.16), (-74.84, 40.10), (-74.97, 40.05), (-75.01, 40.13), (-75.10, 40.17),
              (-75.33, 40.32)],
}
COUNTY_NAMES = {"montgomery": "Montgomery", "bucks": "Bucks", "lehigh": "Lehigh", "berks": "Berks"}
COUNTY_LABEL_AT = {"berks": (-76.02, 40.40, 0), "lehigh": (-75.62, 40.64, 0), "montgomery": (-75.262, 40.088, 0), "bucks": (-74.99, 40.235, 0)}
PLACE_LEFT = {"Lansdale", "Ambler", "Souderton", "Royersford", "Pottstown"}
PLACES = {"Linfield": (-75.575, 40.21), "Lansdale": (-75.28, 40.24), "Doylestown": (-75.13, 40.31),
          "Allentown": (-75.49, 40.60), "Reading": (-75.93, 40.34), "Collegeville": (-75.45, 40.19), "Ambler": (-75.22, 40.155),
          "Souderton": (-75.325, 40.31), "Perkasie": (-75.29, 40.37), "Pottstown": (-75.65, 40.245), "Emmaus": (-75.50, 40.54),
          "Boyertown": (-75.64, 40.335), "Royersford": (-75.54, 40.185), "Limerick": (-75.52, 40.235),
          "North Wales": (-75.278, 40.211), "Telford": (-75.328, 40.322)}
FEATURE_POS = {"Pottstown": "left", "Souderton": "left", "Lansdale": "above", "North Wales": "below"}  # label side, default right

def _xy(lon, lat):
    return round((lon + 76.45) * 400, 1), round((40.85 - lat) * 520, 1)

def county_map(highlight="montgomery", places=("Lansdale", "Doylestown", "Allentown", "Reading"), links=None, feature=None):
    """A stone-wall map: each county is a stone, the joints are mortar, home county in terracotta."""
    links = links or {}
    out = ['<svg class="cmap" viewBox="-6 14 712 450" role="img" aria-label="Sketch map of Montgomery, Bucks, Lehigh and Berks County, with Linfield marked">',
           '<defs><pattern id="grain" width="7" height="7" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r=".9" class="grain"/><circle cx="5.5" cy="5" r=".6" class="grain"/></pattern></defs>']
    for key, pts in COUNTIES.items():
        d = "M" + " L".join("%s %s" % _xy(*p) for p in pts) + " Z"
        cls = "cty home" if key == highlight else "cty"
        shape = f'<path class="{cls}" d="{d}"/><path class="cty-grain" d="{d}"/>'
        lon, lat, rot = COUNTY_LABEL_AT[key]
        lx, ly = _xy(lon, lat)
        h = " home" if key == highlight else ""
        label = (f'<g class="lbl-{key}" transform="translate({lx} {ly}) rotate({rot})"><text class="cty-name{h}" text-anchor="middle">{COUNTY_NAMES[key].upper()}</text>'
                 f'<text class="cty-sub{h}" y="19" text-anchor="middle">COUNTY</text></g>')
        g = shape + label
        if key in links:
            g = f'<a href="{links[key]}" aria-label="{COUNTY_NAMES[key]} County">{g}</a>'
        out.append(g)
    for name in places:
        x, y = _xy(*PLACES[name])
        left = name in PLACE_LEFT
        out.append(f'<circle class="town" cx="{x}" cy="{y}" r="4"/><text class="town-name" x="{x - 8 if left else x + 8}" y="{y + 4}"'
                   f'{" text-anchor=\"end\"" if left else ""}>{name}</text>')
    if feature and feature != "Linfield":   # the town a page is about: a terracotta stone, labelled, shown on phones too
        x, y = _xy(*PLACES[feature])
        pos = FEATURE_POS.get(feature, "right")
        tx, ty, anchor = {"left": (x - 14, y + 5, "end"), "right": (x + 14, y + 5, "start"),
                          "above": (x, y - 14, "middle"), "below": (x, y + 26, "middle")}[pos]
        out.append(f'<rect class="feat" x="{x - 7}" y="{y - 7}" width="14" height="14" transform="rotate(45 {x} {y})"/>'
                   f'<text class="feat-name" x="{tx}" y="{ty}" text-anchor="{anchor}">{feature.upper()}</text>')
    x, y = _xy(*PLACES["Linfield"])
    out.append(f'<g class="pin" transform="translate({x} {y})"><path d="M0 0 C-11 -14 -14 -20 -14 -27 A14 14 0 0 1 14 -27 C14 -20 11 -14 0 0 Z"/>'
               f'<circle cy="-27" r="5" class="pin-dot"/></g>'
               f'<text class="pin-name" x="{x - 22}" y="{y + 20}" text-anchor="end">LINFIELD</text>'
               f'<text class="pin-sub" x="{x - 22}" y="{y + 36}" text-anchor="end">home base</text>')
    out.append('</svg>')
    return "".join(out)
