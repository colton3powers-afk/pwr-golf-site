# Project A — Accessible, Validated Contact Page

**Files:** `contact.html`, `styles.css` (section 7 is new for this project), linked from the primary nav and footer on `index.html`.
**Screenshots:** `validation/projectA-contact-page.png`, `projectA-focus-name.png`, `projectA-error-state.png`, `projectA-pattern-error.png`, `projectA-contact-mobile.png`.
**Validator:** `validation/projectA-nu-result.txt` — "Document checking completed. No errors found." (Nu Html Checker 26.9.16).
**Keyboard log:** `validation/projectA-keyboard-test.txt`.

## Accessibility statement (paste into the submission)

The PWR Golf Co. contact page is built so that anyone can reach us, whether they use a mouse, a keyboard, or a screen reader. Every one of the twelve form controls has an explicit `<label>` tied to it with `for`/`id`, and the related radio and checkbox options are grouped in nested `<fieldset>`s with `<legend>`s, so a screen reader announces "How should we reply? Email, radio button, 1 of 3" instead of a bare "Email" — this supports the **Perceivable** principle, because the relationship between a control and its purpose is exposed in the markup rather than only implied by layout. Hint text under six fields is connected with `aria-describedby`, and the browser's built-in validation (`required`, `type="email"`, `type="tel"`, and a 10-digit phone `pattern` with a plain-language `title`) blocks submission and explains what to fix; when a field is invalid the hint turns red and bold, so the error is shown by color *and* by weight. The page is fully **Operable** by keyboard: I replaced the default focus outline with a 3px dark ring and a 2px light halo that is visible on both the green header and the cream background, I never set `outline: none` without a replacement, and I confirmed by Tab-walking the page that every link, field, radio, checkbox, textarea, and button can be reached, activated, and the form submitted with Enter. All text meets at least 4.5:1 contrast (lowest pair is the red error text on white at 7.47:1; body text is 15.97:1), and the layout reflows to a single column at phone width without horizontal scrolling.

## Confirmation for the submission box

I confirm that `contact.html` passes the W3C Nu Html Checker with zero errors (see `validation/projectA-nu-result.txt`) and that I completed the keyboard-only test: with no mouse, I tabbed through all 25 focusable elements in a logical order, saw the focus ring on each, changed the select with arrow keys, chose a radio with arrows, toggled a checkbox with Space, triggered the required and pattern errors, corrected them, and submitted the form with Enter on the Send button. *(The phone pattern bug I found during that test — an unescaped hyphen that newer browsers reject — is exactly why the keyboard test is worth doing for real.)*

> **Before you submit:** do the keyboard walk yourself once in your own browser (Tab from the top, watch the ring, submit with Enter). It takes two minutes and the confirmation above should be yours, not a script's. Also note the form `action` is `https://formspree.io/f/YOUR-FORM-ID` — a placeholder. Formspree is free for a basic form: sign up, create a form, and paste the real ID before Milestone 3 so submissions actually reach shop@pwrgolf.co.

## Rubric map

| Criterion | Where |
|---|---|
| `<form method="post" action="…">`, 6+ controls of varied types | text, email, tel, text (ZIP), select, 3 radios, 3 checkboxes, textarea, submit + reset = 12 controls |
| Every control labeled | explicit `for`/`id` on all 12; `.visually-hidden` "required" text for the asterisk |
| `<fieldset>` + `<legend>` | "Your details", "What can we help with?", plus nested "How should we reply?" and "I'm interested in" |
| `required`, correct types, `pattern` | `required` on name/email/topic/reply/message; `type=email`/`tel`; phone and ZIP patterns with `title` |
| Hint text via `aria-describedby` | name, email, phone, zip, topic, message (6 fields) + form-level intro |
| Contrast + visible focus | all pairs ≥ 4.5:1 (ratios in `styles.css` comments); global `:focus-visible` ring, no `outline: none` |
| Keyboard operability | `validation/projectA-keyboard-test.txt` |
| W3C validation | `validation/projectA-nu-result.txt` |
| Accessibility statement | above |
