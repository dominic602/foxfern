#!/usr/bin/env python3
"""Turns the built site into the WordPress theme that runs lomonacomasonry.com (Hostinger).

Run after build.py (build.py calls it for you):  python3 wp_theme.py
Output: wp-theme/lomonaco-masonry/  (upload to public_html/wp-content/themes/lomonaco-masonry/)
        wp-theme/llms.txt           (upload to public_html/llms.txt)
        wp-theme/favicon.ico        (upload to public_html/favicon.ico)

What goes where:
- wp/*.php                the theme's own code (hand-written, kept in git)
- parts/nav|footer|404    header, footer and 404 page, taken from the build
- content/<page>.html     each page's content, one Custom HTML block per section
- content/<page>.head.html  the page's description, social tags and search-engine data
- content/pages.json      page list; the theme creates the WordPress pages from it
Pages edited in WordPress are never overwritten when the theme is updated (see wp/functions.php).
"""
import glob, hashlib, html.parser, json, os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = "lomonaco-masonry"
OUT_ROOT = os.path.join(HERE, "wp-theme")
OUT = os.path.join(OUT_ROOT, SLUG)
BASE = f"/wp-content/themes/{SLUG}"          # theme files, from the site root
FORM_ENDPOINT = "/wp-admin/admin-post.php?action=lm_request"
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


def site_url():
    import build
    return build.C["site_url"].rstrip("/")


def rw_links(s):
    """Static file links -> WordPress page addresses and theme file paths."""
    s = re.sub(r'(href|action)="index\.html(#[^"]*)?"', lambda m: f'{m[1]}="/{m[2] or ""}"', s)
    s = re.sub(r'(href|action|data-thanks)="([a-z0-9-]+)\.html(\?[^"#]*)?(#[^"]*)?"', lambda m: f'{m[1]}="/{m[2]}/{m[3] or ""}{m[4] or ""}"', s)
    s = re.sub(r'(?<=["\s,])assets/', BASE + "/assets/", s)
    # Version every image address by its content, so a changed photo shows at once even though
    # browsers and Hostinger's CDN keep images for up to a year.
    s = re.sub(re.escape(BASE) + r'/assets/img/([\w.-]+\.(?:jpe?g|png|webp|avif|gif|svg))(?=["\s,])',
               lambda m: f"{BASE}/assets/img/{m[1]}?v={img_v(m[1])}", s)
    return s


_IMG_V = {}
def img_v(name):
    if name not in _IMG_V:
        _IMG_V[name] = hashlib.sha1(open(os.path.join(HERE, "assets", "img", name), "rb").read()).hexdigest()[:8]
    return _IMG_V[name]


def rw_site(s, site):
    """Absolute links in the head (canonical, social tags, schema) -> %%HOME%%, filled in by WordPress."""
    s = re.sub(re.escape(site) + r'/index\.html', "%%HOME%%/", s)
    s = re.sub(re.escape(site) + r'/([a-z0-9-]+)\.html', r"%%HOME%%/\1/", s)
    s = s.replace(site + "/assets/", "%%HOME%%" + BASE + "/assets/")
    return s.replace(site, "%%HOME%%")


def rw_form(s):
    trap = ('<div aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden">'
            '<label>Leave this empty <input name="company_site" tabindex="-1" autocomplete="off"></label></div>')
    s = s.replace('data-endpoint=""', f'data-endpoint="{FORM_ENDPOINT}"')
    s = s.replace('data-lp-endpoint=""', f'data-lp-endpoint="{FORM_ENDPOINT}"')  # offer landing page's three-step form
    s = s.replace('name="service"', 'name="service[]"')
    return re.sub(r'(<form (?:class="form"|id="lp-form")[^>]*>)', r"\1" + trap, s)


class TopLevel(html.parser.HTMLParser):
    """Finds where each top-level element starts and ends, so each section becomes one block."""
    def __init__(self, text):
        super().__init__(convert_charrefs=False)
        self.lines = [0]
        for line in text.splitlines(keepends=True):
            self.lines.append(self.lines[-1] + len(line))
        self.depth, self.spans, self.start = 0, [], None

    def off(self):
        ln, col = self.getpos()
        return self.lines[ln - 1] + col

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            if self.depth == 0:
                self.spans.append((self.off(), self.off() + len(self.get_starttag_text())))
            return
        if self.depth == 0:
            self.start = self.off()
        self.depth += 1

    def handle_startendtag(self, tag, attrs):
        if self.depth == 0:
            self.spans.append((self.off(), self.off() + len(self.get_starttag_text())))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        self.depth -= 1
        if self.depth == 0:
            end = self.off() + len(f"</{tag}>")
            self.spans.append((self.start, end))


def blocks(main):
    p = TopLevel(main)
    p.feed(main)
    p.close()
    assert p.depth == 0, "unbalanced HTML in page content"
    chunks = [main[a:b] for a, b in p.spans]
    left = main
    for c in chunks:
        left = left.replace(c, "", 1)
    assert not left.strip(), "page content outside a block: " + left.strip()[:80]
    return "\n\n".join(f"<!-- wp:html -->\n{c}\n<!-- /wp:html -->" for c in chunks) + "\n"


def parse(path):
    s = open(path, encoding="utf-8").read()
    head = s.split("</title>", 1)[1].split("</head>", 1)[0]
    title = re.search(r"<title>(.*?)</title>", s, re.S)[1]
    body = s.split("<body>", 1)[1]
    nav, rest = body.split('<main id="main">', 1)
    main, rest = rest.split("</main>", 1)
    footer = rest.split('<script src="assets/js/site.js"', 1)[0]
    return dict(head=head, title=title, nav=nav.strip(), main=main.strip(), footer=footer.strip())


def clean_head(head, site):
    drop = (r'<meta name="robots"[^>]*>', r'<base [^>]*>', r'<link rel="icon"[^>]*>', r'<link rel="apple-touch-icon"[^>]*>',
            r'<script async src="https://www\.googletagmanager\.com/[^"]*"></script>\n?', r'<script>window\.dataLayer=[^<]*</script>\n?', r'<link rel="preconnect"[^>]*>',
            r'<link href="https://fonts\.googleapis\.com[^>]*>', r'<link rel="stylesheet" href="assets/css/site\.css">')
    for d in drop:
        head = re.sub(d, "", head)
    head = rw_links(rw_site(head, site))
    return "\n".join(l for l in head.splitlines() if l.strip())


def doc_title_to_page_title(t, key):
    if key == "index":
        return "Home"
    return html.unescape(t.split(" | ")[0])


def build():
    site = site_url()
    shutil.rmtree(OUT_ROOT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, "content"))
    os.makedirs(os.path.join(OUT, "parts"))
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(OUT, "assets"))
    for f in glob.glob(os.path.join(HERE, "wp", "*")):
        shutil.copy2(f, OUT)

    # page order: the sitemap's order (home first)
    locs = re.findall(r"<loc>([^<]+)</loc>", open(os.path.join(HERE, "sitemap.xml")).read())
    order = ["index" if l.rstrip("/") == site else l.rsplit("/", 1)[1][:-5] for l in locs]
    import build
    order += [p[:-5] for p in sorted(build.NOINDEX) if p != "404.html"]   # real pages kept out of the sitemap (thank-you)

    home = parse(os.path.join(HERE, "index.html"))
    open(os.path.join(OUT, "parts", "nav.html"), "w").write(rw_links(home["nav"]) + "\n")
    open(os.path.join(OUT, "parts", "footer.html"), "w").write(rw_links(home["footer"]) + "\n")
    nf = parse(os.path.join(HERE, "404.html"))
    open(os.path.join(OUT, "parts", "404.html"), "w").write(rw_links(nf["main"]) + "\n")

    pages = []
    for key in order:
        p = parse(os.path.join(HERE, key + ".html"))
        cur = re.search(r'href="([^"]+)" aria-current="page"', p["nav"])
        main = rw_form(rw_links(p["main"]))
        open(os.path.join(OUT, "content", key + ".html"), "w").write(blocks(main))
        open(os.path.join(OUT, "content", key + ".head.html"), "w").write(clean_head(p["head"], site) + "\n")
        pages.append({"key": key, "slug": "home" if key == "index" else key,
                      "title": doc_title_to_page_title(p["title"], key), "doc_title": html.unescape(p["title"]),
                      "nav": rw_links(f'href="{cur[1]}"')[6:-1] if cur else ""})
    import build
    site_info = {"email": build.C["email"], "placeholder_emails": [build.PLACEHOLDERS["email"]], "public": not build.C["prelaunch"],
                 "noindex": [p[:-5] for p in sorted(build.NOINDEX) if p != "404.html"]}
    open(os.path.join(OUT, "content", "pages.json"), "w").write(
        json.dumps({"site": site_info, "pages": pages, "retired": build.RETIRED}, indent=1, ensure_ascii=False) + "\n")

    def digest(paths):
        h = hashlib.sha1()
        for f in sorted(paths):
            h.update(f.encode()); h.update(open(f, "rb").read())
        return h.hexdigest()[:12]
    setup_v = digest(glob.glob(os.path.join(OUT, "content", "*")))
    asset_v = digest(glob.glob(os.path.join(OUT, "assets", "css", "*")) + glob.glob(os.path.join(OUT, "assets", "js", "*")))
    open(os.path.join(OUT, "version.php"), "w").write(
        "<?php\n// Written by site/wp_theme.py. LM_SETUP_VERSION changes when page content changes, which updates the pages.\n"
        f"define( 'LM_VERSION', '{asset_v}' );\ndefine( 'LM_SETUP_VERSION', '{setup_v}' );\n"
        "// Every lead form on the site emails this address (CONFIG email in build.py), whatever is set in WordPress.\n"
        f"define( 'LM_LEAD_EMAIL', '{build.C['email']}' );\n"
        "// Google Ads tag on every page (CONFIG gads_id), and the phone-tap conversion's send_to (gads_call), if any.\n"
        f"define( 'LM_GADS_ID', '{build.C['gads_id']}' );\ndefine( 'LM_GADS_CALL', '{build.C['gads_call']}' );\n")
    open(os.path.join(OUT, "style.css"), "w").write(f"""/*
Theme Name: Lomonaco Masonry
Description: The Lomonaco Masonry website design. Made to be leaned on. Built from site/build.py and site/wp_theme.py; styles live in assets/css/site.css.
Author: Lomonaco Masonry
Version: 1.0.{setup_v}
Requires at least: 6.3
Requires PHP: 7.4
Text Domain: {SLUG}
*/
""")
    llms = open(os.path.join(HERE, "llms.txt"), encoding="utf-8").read()
    shutil.copy2(os.path.join(HERE, "favicon.ico"), os.path.join(OUT_ROOT, "favicon.ico"))   # for public_html/favicon.ico
    open(os.path.join(OUT_ROOT, "llms.txt"), "w").write(re.sub(re.escape(site) + r"/([a-z0-9-]+)\.html", site + r"/\1/", llms))
    n = sum(len(fs) for _, _, fs in os.walk(OUT))
    return n, len(pages)


if __name__ == "__main__":
    n, p = build()
    print(f"WordPress theme: {p} pages, {n} files in wp-theme/{SLUG}/")
