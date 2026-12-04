# Lomonaco Masonry website

A static site: plain HTML, CSS and JS. It needs no framework and runs on any host (Netlify, Cloudflare Pages, GitHub Pages, WordPress static import).

## Edit and rebuild
All the copy, pricing, towns and FAQs live in `build.py`. Change them there, then run:

    python3 build.py

The build lists every placeholder that still needs a real value: phone, email, domain, HICPA number, booking link and form endpoint.

## Adding photos
The service cards, gallery and page headers use rendered placeholder stills in `assets/img/`. To swap in a real photo, replace a file and keep its name (`brick-close.jpg`, `brick-wide.jpg`, `relay.jpg`, `stone-wide.jpg`, `stone-close.jpg`, `brick-raking.jpg`). To give a service its own photo, edit the `IMG` map in `build.py`. When real photos are in, remove the "Renderings shown…" notes on the home page.

## Hero video
`assets/video/hero.webm` / `hero.mp4` (desktop) and `hero-mobile.mp4` are an original 16-second seamless loop, rendered from `tools/hero-video/` (a WebGL scene plus `render.js`). To use real footage instead, export a 16:9 clip of 10–20 seconds with no audio, encode it to the same three files, and overwrite them. The video is skipped for visitors who have reduced motion or data saver turned on, and it pauses when scrolled out of view.

## SEO built in
- Service pages target the keywords in the competition plan (repointing, chimney rebuild, stone veneer repair). Town pages cover the Tier A towns plus Berks and Lehigh hubs.
- JSON-LD on the pages: HomeAndConstructionBusiness, Service, FAQPage and BreadcrumbList.
- `sitemap.xml`, `robots.txt`, and `llms.txt` for AI search.
