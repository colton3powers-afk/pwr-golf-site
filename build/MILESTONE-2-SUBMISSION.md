# Milestone 2 — Submission

**ZIP:** `pwr-golf-milestone2.zip` (all eight `.html` pages, `css/styles.css`, `images/`, `README.md`, and `build/` with validation output)
**Repo:** _paste your GitHub URL here after pushing — commands below_
**Live URL:** none yet (Milestone 3)

## Write-up (≈280 words — paste into the submission comments)

My capstone site is for PWR Golf Co., the family-owned golf shop in St. Augustine. It has eight pages: Home, Shop, Used Clubs, PWR Finds, Services (fittings and repair), Trade-In, About, and Contact & Hours. The header, nav, and footer are identical on every page, each nav item is a working link, and the current page is marked with `aria-current="page"` plus a darker, underlined pill.

Everything is styled by one file, `css/styles.css`, with no inline styles. The palette is seven custom properties: jaguar green (#1f4d33) for the header, buttons, and headings, a darker green for hover, near-black ink (#1a1a1a) for text and the footer, a warm off-white paper (#f7f5f0) for the page, white for cards, a light line color, and a gold accent used only for PWR Finds. Fonts are a Helvetica/Arial system stack so nothing has to download. The type scale is three tokens — 17px body with a 1.55 line-height, 24px h2, 32px h1 — that step up to 18/28/44px on desktop.

The layout is mobile-first. The base styles stack the header (brand, vertical nav list, phone number) and put every grid in one column. At `min-width: 40rem` the nav becomes a Flexbox row, card grids and the footer go to two columns, and the hours/map and fitting/icon sections sit side by side. At `min-width: 64rem` the hero becomes a two-column Grid, cards go to three or four columns, and the type tokens step up. Every page has the viewport meta tag and was checked for horizontal overflow at 390, 768, and 1280px.

All 17 images are original SVGs (76 KB total) with width, height, and alt text; shop photos will replace the bench illustration and team monograms before Milestone 3. All eight pages and the stylesheet pass the Nu Html Checker with zero errors (screenshot in `build/validation/m2-validator-index.png`).

## Push to GitHub (do this before submitting)

```bash
# 1. On github.com, create an empty repo named pwr-golf-site (no README).
# 2. In the unzipped project folder:
git remote add origin https://github.com/YOUR-USERNAME/pwr-golf-site.git
git push -u origin main
# 3. Paste https://github.com/YOUR-USERNAME/pwr-golf-site into the submission.
```

The repo already has 13 commits in a sensible order (planning docs → skeleton → stylesheet → contact page → reorganize → images → pages → mobile-first CSS → fixes), so the history tells the story of the build.

## Rubric map

| Criterion | Evidence |
|---|---|
| All pages built, semantic, one h1 | 8 pages; `<header>/<nav>/<main>/<section>/<article>/<footer>` throughout; `grep -c "<h1"` = 1 on every page |
| Consistent header/nav/footer, current page marked | generated from one template (`build/make_pages.py`); `aria-current="page"` + `.nav-list a[aria-current]` style |
| Single external stylesheet, tokens, type scale | `css/styles.css` linked 8×; `:root` tokens; no `style=`/`<style>` anywhere |
| Responsive Flexbox/Grid + breakpoint + viewport | base = phone; `@media (min-width: 40rem)` and `64rem`; viewport tag on all 8 |
| Images with alt, sized | 17 SVGs, 76 KB; 39 `<img>` tags, 39 with alt, 39 with width+height |
| W3C validation | `build/validation/m2-nu-result.txt` — 0 errors on 8 pages + CSS |
| Write-up & Git | above; `git log` |
