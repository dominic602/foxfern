# Lomonaco Masonry website

A static site: plain HTML, CSS and JS. It needs no framework and runs on any host (Netlify, Cloudflare Pages, GitHub Pages, WordPress static import).

## Edit and rebuild
Most of the copy, pricing, towns and FAQs live in `build.py`. The long homeowner's guides on the six service pages (at a glance, guide topics, options, hiring questions, care tips, extra FAQs) live in `content_services.py`. The local content on the 17 town and county pages (local history, the kinds of homes there, local notes and town FAQs) lives in `content_locations.py`; keep its facts to what local sources confirm. The financing offer and its fine print are in `CONFIG` (`fin_rate`, `fin_term`, `fin_fine`) and appear everywhere from there. Change them, then run:

    python3 build.py

The build lists every placeholder that still needs a real value: phone, email, domain, ZIP code, booking link and form endpoint.

## Photos
Every photo is a real photograph from Wikimedia Commons under a free license (CC0, public domain, CC BY or CC BY-SA). The `PHOTOS` table in `build.py` lists each file with its photographer, license and source, and the build turns that table into `photo-credits.html`, which the footer links to. CC BY and CC BY-SA photos must keep that credit for as long as they're on the site.

Local photos come first: Montgomery County (`mont-*`), then Bucks (`bucks-*`), Lehigh (`lehigh-*`) and Berks (`berks-*`). Each caption names the real place, so nothing claims to be our own work. Only photos actually placed on a page are listed on the credits page.

**Our own project photos** (since 2026-12-17) are in the `WORK` table in `build.py`: key, alt text, caption and group. They fill the home hero and "Our work" collage, the Our Work page (`our-work.html`, which lists every `WORK` photo by group), the "Recent jobs" bands on service pages (`SVC_WORK`) and Montgomery County town pages, and some landing-page photos. They are not on the credits page. To add one, save `name.jpg` and `name-800.jpg` in `assets/img/` (with metadata written in), add a line to `WORK`, and rebuild.

Each photo comes in two sizes in `assets/img/`: `name.jpg` (large) and `name-800.jpg` (800px wide). To use your own project photo, save both sizes under the same name, then update its line in `PHOTOS` with a new description and your own credit. The home hero is `mont-pottsgrove.jpg`. Remake `og.jpg` (1200x630) from your new hero for link previews.

## Drawings
`art.py` holds the hand-drawn line art: the tools (trowel, level, plumb bob, jointer, hammer, brick, bucket, clipboard, lime sack, fieldstone, flashing), the folding rule under the hero, the round maker's stamp, and the stone-wall county map with Linfield pinned. They are plain SVG and take the brand colors from `site.css`.

## Publishing: WordPress on Hostinger
lomonacomasonry.com runs WordPress on the Hostinger Premium plan, with a custom theme that carries this design. `python3 build.py` builds the static pages and then runs `wp_theme.py`, which turns them into the theme in `wp-theme/lomonaco-masonry/` (not kept in git; rebuild it any time).

- `wp/` holds the theme's own code: `functions.php` (head tags, page setup, inspection form), `header.php`, `footer.php`, `index.php`, `404.php`.
- `wp_theme.py` adds the header, footer and 404 page (`parts/`), every page's content as one Custom HTML block per section (`content/`), the page list (`content/pages.json`), and `assets/`.
- On the first visit after the theme is uploaded or updated, the theme creates or updates the WordPress pages from `content/`. A page that was edited in WordPress is never overwritten; the theme records its key in the `lm_setup_kept` option instead.
- Upload: copy `wp-theme/lomonaco-masonry/` to `public_html/wp-content/themes/lomonaco-masonry/` (the Hostinger file manager, or the Hostinger connector's upload URL), and `wp-theme/llms.txt` to `public_html/llms.txt`.
- Inspection form: requests are saved under Requests in the WordPress dashboard and emailed to the address in Settings, General, "Inspection requests go to" (blank means the administration email).
- Pre-launch: WordPress's Settings, Reading, "Discourage search engines" is on, so every page carries a noindex tag. That WordPress setting replaces the `prelaunch` flag for the live site.

On launch day:
1. Set the real phone, email, ZIP, booking link in `CONFIG`, rebuild and upload the theme.
2. In WordPress, set the administration email and the inspection requests email to a real inbox.
3. Turn off "Discourage search engines" (Settings, Reading). WordPress then serves `/wp-sitemap.xml`; submit it in Google Search Console.

The static copy in `dist/` (from the same build) can still be uploaded to any plain host instead of WordPress.

## SEO built in
- Service pages target the keywords in the competition plan (repointing, chimney rebuild, stone veneer repair). Town pages cover the Tier A towns plus Berks and Lehigh hubs.
- JSON-LD on the pages: HomeAndConstructionBusiness, Service, FAQPage and BreadcrumbList.
- `sitemap.xml`, `robots.txt`, and `llms.txt` for AI search.
