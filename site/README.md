# Lomonaco Masonry website

A static site: plain HTML, CSS and JS. It needs no framework and runs on any host (Netlify, Cloudflare Pages, GitHub Pages, WordPress static import).

## Edit and rebuild
All the copy, pricing, towns and FAQs live in `build.py`. Change them there, then run:

    python3 build.py

The build lists every placeholder that still needs a real value: phone, email, domain, HICPA number, booking link and form endpoint.

## Adding photos
The service cards, gallery and page headers use rendered placeholder stills in `assets/img/`. To swap in a real photo, replace a file and keep its name (`brick-close.jpg`, `brick-wide.jpg`, `relay.jpg`, `stone-wide.jpg`, `stone-close.jpg`, `brick-raking.jpg`). To give a service its own photo, edit the `IMG` map in `build.py`. When real photos are in, remove the "Renderings shown…" notes on the home page.

## Hero image
`assets/img/hero-arch.jpg` (desktop) and `hero-arch-m.jpg` (phones) are original renders of a brick arch with a limestone keystone, made with `tools/hero-image/` (`node render.js out.jpg width height cx cy viewHeight`). To use a real photo instead, replace both files and keep the same names. A wide photo works best with its subject on the right, and a tall phone crop with its subject at the top.

## SEO built in
- Service pages target the keywords in the competition plan (repointing, chimney rebuild, stone veneer repair). Town pages cover the Tier A towns plus Berks and Lehigh hubs.
- JSON-LD on the pages: HomeAndConstructionBusiness, Service, FAQPage and BreadcrumbList.
- `sitemap.xml`, `robots.txt`, and `llms.txt` for AI search.
