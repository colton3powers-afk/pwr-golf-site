# PWR Golf Co. — Website

**Live site:** https://colton3powers-afk.github.io/pwr-golf-site/
**Repository:** https://github.com/colton3powers-afk/pwr-golf-site
**Built by:** Colton Powers · Course Web Project capstone, Fall 2026

## What it is

The website for **PWR Golf Co.**, a family-owned golf shop at 1140 Industry Loop, Unit C, St. Augustine, Florida. The shop buys, sells, builds, and fits golf clubs: new and pre-owned clubs (every used club graded 1–10), launch-monitor fittings, a repair bench, and trade-ins that pay 20% more in store credit.

## Who it's for

Recreational and league golfers in St. Johns County and the Jacksonville area who want to know three things fast: what's in stock, what a fitting or repair costs, and whether the shop is open right now. Second audience: golfers cleaning out a garage who want to know what their old clubs are worth.

## Pages

| Page | File |
|------|------|
| Home | `index.html` |
| Shop | `shop.html` |
| Used Clubs | `used-clubs.html` |
| PWR Finds | `pwr-finds.html` |
| Fittings & Repair | `services.html` |
| Trade-In | `trade-in.html` |
| About | `about.html` |
| Contact & Hours (form) | `contact.html` |

## Run it locally

No build step is needed to *view* the site — it's plain HTML, CSS, and one small JavaScript file.

```bash
git clone https://github.com/colton3powers-afk/pwr-golf-site.git
cd pwr-golf-site
python3 -m http.server 8000
```

Then open http://localhost:8000 in a browser. (Opening `index.html` by double-clicking also works, but a local server behaves more like the live host.)

### Editing pages

The shared header, nav, footer, and every page's `<head>` (title, description, Open Graph tags) are generated so they can never drift between pages:

- page content → `build/pages.py`
- titles, descriptions, site URL, Formspree form ID → `build/seo.py`
- then run `python3 build/make_pages.py` from the project root to regenerate all eight pages, `sitemap.xml`, and `robots.txt`.

The build refuses to write a page with more than one `<h1>`, any inline style, a title outside 50–60 characters, or a description outside 150–160.

## How it's built

- **HTML:** semantic landmarks (`header`, `nav`, `main`, `section`, `article`, `footer`), one `<h1>` per page, `lang="en"`.
- **CSS:** one stylesheet, `css/styles.css`. Design tokens in `:root` (jaguar green `#1f4d33`, ink `#1a1a1a`, paper `#f7f5f0`), the system UI font stack (SF Pro on Apple devices, Segoe UI on Windows), mobile-first with breakpoints at `40rem` and `64rem` using Flexbox and Grid.
- **Images:** 18 optimized files (17 SVG illustrations + a 1200×630 PNG share card), 92 KB total, all with `width`/`height` and alt text.
- **Navigation:** on phones the nav folds behind a Menu button (`js/nav.js`, `aria-expanded`, Escape to close). A one-line script marks the page before first paint so the menu never jumps; with JavaScript off, the full nav shows instead.
- **Form:** `contact.html` posts to Formspree. `js/contact-form.js` sends it in the background and shows the result on the page in a `role="status"` region; without JavaScript it still submits normally.
- **SEO:** unique titles and descriptions, canonical links, Open Graph + Twitter card tags on every page, `sitemap.xml`, `robots.txt`.
- **Hosting:** GitHub Pages from the `main` branch root, HTTPS by default, `.nojekyll` so files are served as-is.

## Quality checks

- Nu Html Checker: 0 errors on all 8 pages and the stylesheet (`build/validation/m3-nu-result.txt`)
- Lighthouse: 100 / 100 / 100 / 100 on all 8 pages after fixes (`build/validation/lighthouse/`)
- Every page, image, and nav link tested from a served copy (`build/validation/m3-visitor-test.txt`)
- Keyboard-only test of the form, including validation, success, and error states

## Project history

Planning documents from Milestone 1 (proposal, site map, wireframes, content inventory) are in `build/docs`, `build/diagrams`, and `build/wireframes`. The Git history runs from the first proposal draft to launch.
