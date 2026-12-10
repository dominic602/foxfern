# Lomonaco Masonry website

A static site: plain HTML, CSS and JS. It needs no framework and runs on any host (Netlify, Cloudflare Pages, GitHub Pages, WordPress static import).

## Edit and rebuild
All the copy, pricing, towns and FAQs live in `build.py`. Change them there, then run:

    python3 build.py

The build lists every placeholder that still needs a real value: phone, email, domain, ZIP code, booking link and form endpoint.

## Photos
Every photo is a real photograph from Wikimedia Commons under a free license (CC0, public domain, CC BY or CC BY-SA). The `PHOTOS` table in `build.py` lists each file with its photographer, license and source, and the build turns that table into `photo-credits.html`, which the footer links to. CC BY and CC BY-SA photos must keep that credit for as long as they're on the site.

Local photos come first: Montgomery County (`mont-*`), then Bucks (`bucks-*`), Lehigh (`lehigh-*`) and Berks (`berks-*`). Each caption names the real place, so nothing claims to be our own work. Only photos actually placed on a page are listed on the credits page.

Each photo comes in two sizes in `assets/img/`: `name.jpg` (large) and `name-800.jpg` (800px wide). To use your own project photo, save both sizes under the same name, then update its line in `PHOTOS` with a new description and your own credit. The home hero is `mont-pottsgrove.jpg`. Remake `og.jpg` (1200x630) from your new hero for link previews.

## Drawings
`art.py` holds the hand-drawn line art: the tools (trowel, level, plumb bob, jointer, hammer, brick, bucket, clipboard, lime sack, fieldstone, flashing), the folding rule under the hero, the round maker's stamp, and the stone-wall county map with Linfield pinned. They are plain SVG and take the brand colors from `site.css`.

## Publishing to Hostinger
`python3 build.py` writes the site and copies only the public files into `dist/` (pages, `assets/`, `robots.txt`, `sitemap.xml`, `llms.txt`, `.htaccess` and `404.html`). Upload the contents of `dist/` into the domain's `public_html` folder. The build scripts and notes are not uploaded.

Pre-launch: `prelaunch` in `CONFIG` is `True`, so every page tells search engines not to index it and `robots.txt` lists no sitemap. The site can sit on the live domain for review without Google picking up the placeholder phone number. On launch day:
1. Set the real phone, email, booking link and form endpoint in `CONFIG`.
2. Set `prelaunch` to `False`, run the build and upload `dist/` again.
3. In hPanel, turn on Force HTTPS for lomonacomasonry.com, then submit `https://www.lomonacomasonry.com/sitemap.xml` in Google Search Console.

## SEO built in
- Service pages target the keywords in the competition plan (repointing, chimney rebuild, stone veneer repair). Town pages cover the Tier A towns plus Berks and Lehigh hubs.
- JSON-LD on the pages: HomeAndConstructionBusiness, Service, FAQPage and BreadcrumbList.
- `sitemap.xml`, `robots.txt`, and `llms.txt` for AI search.
