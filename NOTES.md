# The Crafty Cookie — design concept notes (TSK-G2K125FK)

I accept section 9 of the task record.

## Demo link
- Public demo (online, no login, noindex, no data collected): https://kpoteiko.github.io/crafty-cookie-2026/ — hosted on GitHub Pages, stays online indefinitely (well past 14 days after the 2027-01-02 deadline).
- Source ZIP: `crafty-cookie-source.zip` (also at https://kpoteiko.github.io/crafty-cookie-2026/crafty-cookie-source.zip) — complete static site: index.html, styles.css, app.js, sources.json, build.py, NOTES.md, assets/ with original Bakesy URLs in manifest.json.

## Sources used (all read on 2026-12-31 UTC through normal browser access)

- Storefront: https://bakesy.shop/b/the-crafty-cookie (JavaScript-rendered; opened in Chromium without bypassing any check). Product names, exact prices, announcement banner, About text, policies, category links, social links and direct order/availability links came from this page.
- Gallery: https://bakesy.shop/b/the-crafty-cookie/gallery — four additional real product photographs.
- Reviews: https://bakesy.shop/b/the-crafty-cookie/reviews — 245 ratings; four verbatim quotes with reviewer name, order title and relative date.
- Categories (all 9 linked from the storefront): Party Items, Offerings, Cupcakes, Cake's, Gluten Free, Cookies, Cake Pops, Fall Collection, Holliday Rolls. Each Bakesy link and both social profiles returned HTTP 200 in the link check.

Every photograph in `assets/` is a real image displayed by the Bakesy storefront or gallery, captured from that page in the live browser. `assets/manifest.json` maps every file to its exact original `static-production.bakesy.app` URL. No AI-generated, stock or drawn food appears in the design.

## The one original idea

A "Friday pickup counter" view: the real cakes fill the screen as if you were standing at the pickup counter, and the bakery's unusual rules ($40 minimum, 50% non-refundable deposit within 48 hours, balance a week before pickup, no delivery ever, typically Friday pickup, layaway) are printed as a tear-off order ticket beside the photos. This fits a small home bakery whose ordering rules are as specific as its decorated cakes; a generic restaurant template would bury those rules in a FAQ. In one sentence: the ordering rules become a printed pickup ticket hanging next to the real cakes.

## Design decisions and fit

- Dark espresso background with coral and gold accents taken from the bakery's own coral banner and pink/gold/black cake decoration; no cream background, no classic serif headline.
- Real teapot cake pops and vintage heart / book cakes lead the hero; no illustrated cookie, no text-left/drawing-right hero.
- Asymmetric, sharp-edged photographic collage with varied spans and numbered ticket captions; no rows of uniform rounded cards.
- Everything is local static HTML/CSS/JS with no external fonts, trackers, cookies or forms; `noindex, nofollow` meta tag and a visible "Unofficial design concept. Not affiliated with The Crafty Cookie." note in the sticky header and footer.
- All order and availability buttons point to the real Bakesy order request and storefront; no checkout, payments, database or admin panel.
- Interactive category chips, lightbox view and local price-board search work offline in the browser; checked in Chromium on desktop and 390 px mobile, 0 console errors, no horizontal overflow.

## Assets needing permission before commercial publication

All 28 files in `assets/` belong to The Crafty Cookie / its photographer and to Bakesy's hosting: the round logo (`logo.jpg`), the hero cake-pop photograph (`hero_teapots.jpg`), 22 product photographs, and 4 gallery photographs. The names, exact prices, About text, policies, review quotes, rating count (245), Instagram/Facebook/TikTok links and SMS contact number also belong to the bakery and are used here only for this non-commercial design demonstration. None may be published commercially without the owner's written permission.

## What could not be verified

- Individual product descriptions behind "click for description" were not opened; only the publicly visible names and prices on the storefront are used. Exact prices marked "Starting at" are reproduced verbatim.
- No individual direct product URLs were found on the main listing, so all order buttons link to the bakery's single existing Bakesy "Order request" page, and category links to the real category pages.
- The FAQ page visible text only shows the heading "The crafty cookie Rules" without readable rule content in this browser view; the rules printed on the ticket therefore come from the storefront's About / Capabilities & Pricing / Policies sections only.
- The Bakesy storefront uses the same photograph for the 6 In Barrel Cake and the 8 In Barrel Cake; the collage shows that photograph once, and both items remain listed separately on the price board.
- No contact with the business was made, as required by the task.

## Files

- `index.html`, `styles.css`, `app.js` — static site
- `sources.json` — all sourced copy, prices, links and photo mapping
- `build.py` — deterministic rebuild from `sources.json`
- `assets/` — 28 real photographs + `manifest.json` with original Bakesy URLs
- `crafty-cookie-source.zip` — complete source archive for submission
