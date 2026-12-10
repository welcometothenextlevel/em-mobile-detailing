# EM Mobile Detailing: website

A bilingual (English / Spanish) one-page site for EM Mobile Detailing, a mobile car detailer in Moorefield, WV.
It is plain HTML, CSS and vanilla JS with no frameworks and no build needed to host it. It is ready for GitHub Pages in a repo named `em-mobile-detailing`.

- English: `index.html` → https://welcometothenextlevel.github.io/em-mobile-detailing/
- Spanish: `es/index.html` → https://welcometothenextlevel.github.io/em-mobile-detailing/es/

## Files

```
index.html            English page (generated, do not edit by hand)
es/index.html         Spanish page (generated, do not edit by hand)
css/style.css         all styles, mobile first (breakpoints 600 / 900 / 1200 px)
js/main.js            menu, EN|ES switch that keeps the section, before/after slider,
                      gallery lightbox, quote form → prefilled SMS + copy fallback
fonts/                Saira Semi Condensed 600/700 + Figtree (Google Fonts, self-hosted woff2)
img/                  his 25 work photos as WebP (-sm 480px, -md 960px, -lg up to 1600px), og-image.jpg
favicon.svg, favicon-48.png, apple-touch-icon.png
sitemap.xml, robots.txt, .nojekyll
_build/en.html        SOURCE of the English page
_build/es.html        SOURCE of the Spanish page
_build/build.py       turns the two sources into index.html and es/index.html
_build/images.py      rebuilds img/ from the original photos in _src/ (needs Pillow)
_src/                 original photos and screenshots from the client (git-ignored, not published)
```

All paths are relative (`./css/style.css` at the root, `../css/style.css` from `/es/`), so the site works both at
`welcometothenextlevel.github.io/em-mobile-detailing/` and on a custom domain.

## Editing

1. Edit `_build/en.html` and/or `_build/es.html` (keep both in step: same sections, same ids).
2. Run `python3 _build/build.py` (plain Python, no packages).
3. CSS and JS are edited directly in `css/` and `js/`.

Photos: `python3 _build/images.py` (needs `pip install pillow`). Gallery order and the EN/ES alt texts live in `GALLERY` in `_build/build.py`.

## Placeholders still to fill

| What | Where | Notes |
|---|---|---|
| **Prices, 7 services** | `[PRICE]` in `_build/en.html` and `_build/es.html` (7 in each, 14 total) | Exterior Wash, Interior Detailing, Full Detail, Deep Interior Cleaning, Paint Correction, Ceramic Coating, Paint Protection. Each shows "From [PRICE]" / "Desde [PRICE]". Write the number with the dollar sign, e.g. `$80`. Then also add `"price"` and `"priceCurrency": "USD"` to each Offer in the JSON-LD (top of both files). |
| What each service includes | the `<ul class="checks">` lists and the one-line descriptions | Written from his Facebook page wording and standard detailing practice. Confirm with him, especially the exterior wash items. |

Facts taken from his Facebook page (screenshots in `_src/zip`): phone **304-685-0332** (call, text and WhatsApp), Facebook page
`facebook.com/profile.php?id=61587469145762`, the 7 services (from his flyer), Moorefield WV 26836.

Known, but deliberately **not** on the site (the brief said not to add anything else):
- Email `elizardomo44@gmail.com`, the owner's first name (Elizardo) and opening hours ("Closed now" on FB, hours not visible).
- The street address on FB (947 Lost River State Park Rd). It is a mobile business and it may be his home. The JSON-LD uses city + ZIP only.
- 13 real Facebook recommendations (100% recommend). The reviews section was left out as asked. They are good and could be added word for word with his OK.
- Instagram and TikTok: his flyer says "EM Mobile Detailing" on both, but no handle or URL was provided, so they are not linked.
- The 5 Facebook reels in the zip (photos only were requested).

Photos left out: the two Facebook flyer graphics (generated Camaro artwork, not his work) and `unnamed.jpg` (a restaurant storefront, not a vehicle).

## Deploying on GitHub Pages

1. Create the repo `welcometothenextlevel/em-mobile-detailing` and push this folder (`_src/` stays out via `.gitignore`).
2. Settings → Pages → Deploy from branch → `main` / root.
3. Wait 1-3 minutes, then open the URL above.

## Moving to a custom domain later

Replace `https://welcometothenextlevel.github.io/em-mobile-detailing/` with the new domain in:
- `_build/en.html` and `_build/es.html`: canonical, hreflang (3 each), og:url, og:image, JSON-LD `@id`, `url`, `image`, `logo`. Then run `build.py`.
- `sitemap.xml` (all `loc` and `xhtml:link` URLs) and the `Sitemap:` line in `robots.txt`.
- Add a `CNAME` file with the domain and set it in Settings → Pages.

Note: search engines only read `robots.txt` at the root of a domain. Under the github.io subfolder the file is ignored.
It starts to count once the site is on its own domain. Submit `sitemap.xml` in Google Search Console either way.

## SEO checklist (done)

- Unique title and description per language ("Mobile Detailing in Moorefield, WV" / "Detallado de Autos en Moorefield, WV").
- One H1 per page, H2 per section, alt text on every image in both languages.
- `lang="en"` / `lang="es"`, hreflang en / es / x-default on both pages and in the sitemap.
- AutomotiveBusiness JSON-LD: name, phone, Moorefield WV 26836, area served (Moorefield, Hardy County), the 7 services, Facebook link.
- Open Graph + Twitter card with `img/og-image.jpg` (1200×630).

Next step for Google: create or claim his **Google Business Profile** (service-area business, Moorefield + nearby towns) and link it to this site.
For a local detailer that matters more than anything on the page.

## Tested

- WebKit (iPhone emulation) at 360, 390, 768 px and Chromium at 1024, 1440 px, for both languages: no horizontal scroll, no overflowing text, every tap target ≥ 44 px, no console errors.
- Quote form: required fields, SMS body in EN and ES, copy button, "open text app again". Lightbox (buttons, arrows, Escape, swipe), before/after (touch, drag, keyboard), mobile menu, and the EN|ES switch keeping the current section.
- Lighthouse mobile (local server): Performance 97, Accessibility 100, Best Practices 100, SEO 100. CLS 0.

Website by [Next Digital Level](https://nextdigitalevel.com).
