# Lomonaco Masonry website

A static site: plain HTML, CSS and JS. It needs no framework and runs on any host (Netlify, Cloudflare Pages, GitHub Pages, WordPress static import).

## Edit and rebuild
All the copy, pricing, towns and FAQs live in `build.py`. Change them there, then run:

    python3 build.py

The build lists every placeholder that still needs a real value: phone, email, domain, HICPA number, booking link and form endpoint.

## Photos
Every photo is a real photograph from Wikimedia Commons under a free license (CC0, public domain, CC BY or CC BY-SA). The `PHOTOS` table in `build.py` lists each file with its photographer, license and source, and the build turns that table into `photo-credits.html`, which the footer links to. CC BY and CC BY-SA photos must keep that credit for as long as they're on the site.

Each photo comes in two sizes in `assets/img/`: `name.jpg` (1600px wide) and `name-800.jpg` (800px wide). To use your own project photo, save both sizes under the same name, then update its line in `PHOTOS` with a new description and your own credit. The home hero is `hero.jpg`. Remake `og.jpg` (1200x630) from your new hero for link previews.

## SEO built in
- Service pages target the keywords in the competition plan (repointing, chimney rebuild, stone veneer repair). Town pages cover the Tier A towns plus Berks and Lehigh hubs.
- JSON-LD on the pages: HomeAndConstructionBusiness, Service, FAQPage and BreadcrumbList.
- `sitemap.xml`, `robots.txt`, and `llms.txt` for AI search.
