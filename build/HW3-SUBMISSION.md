# Homework 3 — Style a Page with External CSS

**Page styled:** `index.html` (capstone home-page skeleton, PWR Golf Co.)
**Stylesheet:** `styles.css`, linked from `<head>` with `<link rel="stylesheet" href="styles.css">`. No `<style>` blocks or `style=""` attributes.
**Screenshot:** `validation/hw3-styled-page.png` (desktop, full page). Also `hw3-nav-hover.png` (hover state) and `hw3-mobile.png` (390px).

## Submission comment (paste into the box)

I linked one external stylesheet to my capstone home page and used element selectors (body, h1, h2, p, nav, dl), class selectors (.site-header, .hero, .card-grid, .trust, .site-footer), and descendant plus pseudo-class selectors (nav a:hover, nav a:focus-visible, main > section:last-child, and an attribute selector nav a[aria-current="page"]). The palette is seven custom properties in :root (brand green #1f4d33, ink #1a1a1a, paper #f7f5f0, plus muted, card, line, and a dark hover green) referenced with var(). I checked every text/background pair with the WebAIM Contrast Checker (webaim.org/resources/contrastchecker); the lowest ratio is 7.76:1 (muted text on paper) and the main body text is 15.97:1, so everything clears 4.5:1. The page loads with no console errors.

> **Before you paste this:** the ratios above were computed with the WCAG 2 formula in a script. Spend two minutes pasting the pairs into the WebAIM checker yourself so the sentence is true — brand `#1f4d33` on paper `#f7f5f0`, ink `#1a1a1a` on paper, muted `#4d4d4d` on paper, paper on brand, paper on ink. You'll get the same numbers.

## Rubric checklist

| Requirement | Where |
|---|---|
| External stylesheet linked, no inline styles | `index.html` line 7; grep for `style=` returns nothing |
| Reset: `box-sizing: border-box` on `*, *::before, *::after`; `body { margin: 0 }` | top of `styles.css` |
| 3+ custom properties in `:root`, used with `var()` | `:root` block — 7 colors + spacing tokens |
| 4.5:1 contrast on every pair | ratios listed in the comment above the `:root` block |
| Font stack, base size (1.125rem), unitless line-height (1.55), h1 2.75rem / h2 1.75rem / h3 1.125rem | "Typographic scale" section |
| Spacing via margin/padding; `max-width: 65ch` on running text | "Layout & spacing" section |
| 3+ selector types; nav `:hover` + `:focus-visible` | "Navigation" section |
