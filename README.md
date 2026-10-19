# PWR Golf Co. — Capstone Website

**Student:** Colton Powers · **Milestone 2:** Responsive Multi-Page Build
**Live prototype (separate build):** https://pwrgolf.us · **This site:** not yet published (Milestone 3)

## Pages (8)

| File | Page | In main nav |
|------|------|-------------|
| `index.html` | Home | yes |
| `shop.html` | Shop | yes |
| `used-clubs.html` | Used Clubs (nested under Shop in the site map) | yes |
| `pwr-finds.html` | PWR Finds (nested under Shop in the site map) | yes |
| `services.html` | Fittings & Repair (`#fittings`, `#repair` anchors) | yes |
| `trade-in.html` | Trade-In | yes |
| `about.html` | About | yes |
| `contact.html` | Contact & Hours (accessible form from Project A) | yes |

Every page shares an identical header, nav, and footer and links to the single stylesheet `css/styles.css`. The current page is marked with `aria-current="page"` and a darker, underlined nav pill.

## Design note (write-up)

**Palette** — defined as custom properties at the top of `css/styles.css`: jaguar green `--brand #1f4d33` for the header, buttons, and headings; `--brand-dark #14331f` for hover states; `--ink #1a1a1a` for text and the footer; `--paper #f7f5f0` for the page background; `--card #ffffff` for raised cards; `--line #d9d4c7` for rules; and a gold accent `--gold #b88a1e` reserved for PWR Finds. Every text/background pair is at or above 7.5:1 contrast (ratios are listed in the stylesheet comment).

**Type** — a system Helvetica/Arial stack (`--font`), chosen so the site loads no web fonts and renders the same on the shop's old counter PC as on a phone. The scale is three tokens: body `--fs-base` 17px with a 1.55 line-height, `--fs-h2` 24px, `--fs-h1` 32px. At the desktop breakpoint the tokens step up to 18 / 28 / 44px. Running text is capped at `65ch`.

**Breakpoints and where the layout changes** — the stylesheet is mobile-first: the base rules give a stacked header (brand, then a vertical nav list, then the phone number) and every grid is one column. At `@media (min-width: 40rem)` (640px) the nav becomes a Flexbox row, the phone number floats right, card grids and the footer go to two columns, and "split" sections (hours + map, fitting text + icon) go side by side. At `@media (min-width: 64rem)` (1024px) the hero becomes a two-column Grid with the illustration beside the heading, card grids go to three columns (four on Shop and Used Clubs), the trust strip and trade-in steps go to three across, and the type tokens step up. Layout is CSS Grid for content areas and Flexbox for the nav, buttons, and footer links.

**Images** — all 17 images are original SVG graphics (logo mark, bench illustration, category icons, team monograms, map card, grading scale), 76 KB in total, each with `width`/`height` to prevent layout shift and descriptive `alt` (or `alt=""` where decorative). Photographs of the shop and team will replace the illustration and monograms before Milestone 3; because the files keep their names, that swap touches no HTML.

**Validation** — all eight pages and the stylesheet pass the Nu Html Checker with zero errors (`build/validation/m2-nu-result.txt`; screenshot `build/validation/m2-validator-index.png`). Pages were checked for horizontal overflow at 390, 768, and 1280px.

## Project layout

```
/               the eight .html pages
/css/styles.css the only stylesheet
/images/        17 optimized SVGs
/build/         planning docs (Milestone 1), the page generator
                (make_pages.py + pages.py) that stamps the shared
                header/nav/footer into every page, and validation output
```

## Still to do for Milestone 3

Publish to GitHub Pages; replace the illustration and team monograms with photos; put the real Formspree form ID into `contact.html`; confirm the phone number (the current one is a placeholder) and whether the email stays `@pwrgolf.co`; add Open Graph tags and a `sitemap.xml`.
