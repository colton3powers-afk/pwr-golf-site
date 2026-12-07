# SEO-CHANGES.md — PWR Golf Co.

Site root: `https://colton3powers-afk.github.io/pwr-golf-site/`  
All metadata is generated from `build/seo.py` by `build/make_pages.py`, which refuses to build a page whose title is outside 50–60 characters or whose description is outside 150–160, and fails if any two pages share either. Every page also gets a `<link rel="canonical">` and a full Open Graph block (the assignment asks for OG on the home page; it costs nothing to put it on all eight).

## Site-wide changes

- **Open Graph on every page**: `og:type`, `og:site_name`, `og:title`, `og:description`, `og:url` (absolute), `og:image` (absolute, `images/social-card.png`, 1200×630 PNG, 19 KB), `og:image:width/height/alt`, `og:locale`, plus `twitter:card`.
- **New image** `images/social-card.png` — the share card. SVG was not used because Facebook, iMessage, and Slack do not render SVG previews.
- **`sitemap.xml`** at the root listing all 8 pages with `lastmod` and priority (home 1.0, others 0.8). Well-formed XML, checked.
- **`robots.txt`** at the root: `User-agent: * / Allow: /` and a `Sitemap:` line pointing at the sitemap.
- **Title format** changed from `Page — PWR Golf Co.` to `Page topic + place | PWR Golf Co.` so the location keyword (St. Augustine) appears in titles where it fits.
- **Heading structure**: audited all 8 pages; every page already had exactly one `<h1>` and no skipped levels, so no heading changes were needed. Order is listed per page below.
- **Alt text**: audited all 39 `<img>` tags. Category icons that sit directly above their own `<h3>` are `alt=""` (decorative; the heading carries the meaning). The brand logo inside the header/footer link is `alt=""` because the link text “PWR Golf Co.” already names it. All illustrations, the map, the grading scale, and the team monograms have descriptive alt. No changes were needed.

## Per-page changes

### `index.html`

- **Title** (68 → 58 chars)  
  old: `Golf Clubs, Fittings & Repairs in St. Augustine, FL — PWR Golf Co.`  
  new: `PWR Golf Co. | Golf Shop, Fittings & Repair, St. Augustine`
- **Description** (175 → 157 chars)  
  new: `Family-owned golf shop in St. Augustine, FL. New and graded pre-owned clubs, launch-monitor fittings from $75, same-day regrips, and trade-ins that pay more.`
- **Headings**: h1 → h2 (What we do) → h3 ×3 → h2 → h2 — unchanged, already valid.
- **Canonical / og:url**: `https://colton3powers-afk.github.io/pwr-golf-site/`

### `shop.html`

- **Title** (43 → 56 chars)  
  old: `Shop Clubs, Shafts & Grips — PWR Golf Co.`  
  new: `Shop New & Used Golf Clubs, Shafts, Grips | PWR Golf Co.`
- **Description** (150 → 154 chars)  
  new: `Browse new clubs, honestly graded used clubs, shafts, grips, and the PWR Finds rack at PWR Golf Co. in St. Augustine. Free local pickup on special orders.`
- **Headings**: h1 → h2 → h3 ×4 → h2 → h2 — unchanged, already valid.
- **Canonical / og:url**: `https://colton3powers-afk.github.io/pwr-golf-site/shop.html`

### `used-clubs.html`

- **Title** (49 → 59 chars)  
  old: `Used Golf Clubs, Graded Honestly — PWR Golf Co.`  
  new: `Used Golf Clubs Graded 1–10 in St. Augustine | PWR Golf Co.`
- **Description** (153 → 153 chars)  
  new: `Pre-owned drivers, iron sets, wedges, and putters, each inspected and graded 1–10 by hand. See how the PWR grading scale works and ask us to hold a club.`
- **Headings**: h1 → h2 → h3 ×4 → h2 → h2 — unchanged, already valid.
- **Canonical / og:url**: `https://colton3powers-afk.github.io/pwr-golf-site/used-clubs.html`

### `pwr-finds.html`

- **Title** (54 → 57 chars)  
  old: `PWR Finds: Vintage & Discounted Clubs — PWR Golf Co.`  
  new: `PWR Finds: Vintage & Discounted Golf Clubs | PWR Golf Co.`
- **Description** (124 → 154 chars)  
  new: `The PWR Finds rack: vintage persimmon and forged blades, closeouts, project clubs, and bargains graded 1–4. Restocked every Thursday in St. Augustine, FL.`
- **Headings**: h1 → h2 → h3 ×4 → h2 — unchanged, already valid.
- **Canonical / og:url**: `https://colton3powers-afk.github.io/pwr-golf-site/pwr-finds.html`

### `services.html`

- **Title** (48 → 59 chars)  
  old: `Club Fittings & Repair Services — PWR Golf Co.`  
  new: `Club Fittings & Golf Repair in St. Augustine | PWR Golf Co.`
- **Description** (181 → 152 chars)  
  new: `Launch-monitor club fittings from $75, regrips while you wait, reshafts, loft and lie adjustments, and custom builds from $25 per club at the PWR bench.`
- **Headings**: h1 → h2 → h2 → h2 — unchanged, already valid.
- **Canonical / og:url**: `https://colton3powers-afk.github.io/pwr-golf-site/services.html`

### `trade-in.html`

- **Title** (49 → 57 chars)  
  old: `Trade In or Sell Your Golf Clubs — PWR Golf Co.`  
  new: `Sell or Trade In Golf Clubs for Cash or Credit | PWR Golf`
- **Description** (155 → 160 chars)  
  new: `Trade in your golf clubs at PWR Golf Co. in St. Augustine. Graded in front of you, cash on the spot, or take store credit and we add 20%. No appointment needed.`
- **Headings**: h1 → h2 → h3 ×3 → h2 → h3 ×2 → h2 — unchanged, already valid.
- **Canonical / og:url**: `https://colton3powers-afk.github.io/pwr-golf-site/trade-in.html`

### `about.html`

- **Title** (35 → 58 chars)  
  old: `About PWR Golf Co. — PWR Golf Co.`  
  new: `About PWR Golf Co. | Family-Owned Golf Shop, St. Augustine`
- **Description** (168 → 159 chars)  
  new: `PWR started in a garage with a loft-and-lie machine and too many used irons. Meet Colton, Pat, and Nate, and see why the bench sits in the middle of the floor.`
- **Headings**: h1 → h2 → h2 → h3 ×3 → h2 → h2 — unchanged, already valid.
- **Canonical / og:url**: `https://colton3powers-afk.github.io/pwr-golf-site/about.html`

### `contact.html`

- **Title** (32 → 55 chars)  
  old: `Contact & Hours — PWR Golf Co.`  
  new: `Contact & Store Hours | PWR Golf Co., St. Augustine, FL`
- **Description** (144 → 154 chars)  
  new: `Visit PWR Golf Co. at 1140 Industry Loop, Unit C, St. Augustine. Store hours, phone, directions, and a form to book a fitting or request a trade-in quote.`
- **Headings**: h1 → h2 → h2 → h2 — unchanged, already valid.
- **Canonical / og:url**: `https://colton3powers-afk.github.io/pwr-golf-site/contact.html`

## Verification

- All 8 pages pass the Nu Html Checker with 0 errors after the changes (`build/validation/hw5-nu-result.txt`).
- `grep` confirms 0 duplicate titles and 0 duplicate descriptions.
- `sitemap.xml` parses as well-formed XML with 8 `<url>` entries.
- Social preview can be checked after deploy at opengraph.xyz or the Facebook Sharing Debugger by pasting the live URL.
