# PWR Golf Co.

By Colton Powers | Course Web Project, Fall 2026

PWR Golf Co. is my course website project for a golf shop in St. Augustine, Florida. It is intended for local golfers looking for new or used clubs, fittings, repairs, and trade-in information.

[Live website](https://colton3powers-afk.github.io/pwr-golf-site/)

## Pages

| Page | File |
| --- | --- |
| Home | `index.html` |
| Shop | `shop.html` |
| Used Clubs | `used-clubs.html` |
| PWR Finds | `pwr-finds.html` |
| Fittings & Repair | `services.html` |
| Trade-In | `trade-in.html` |
| About | `about.html` |
| Contact & Hours | `contact.html` |

## Running locally

Download the repository and open `index.html` in a browser, or use a local server. With Git and Python installed:

```sh
git clone https://github.com/colton3powers-afk/pwr-golf-site.git
cd pwr-golf-site
python -m http.server 8000
```

Open http://localhost:8000. On Windows, `py -m http.server 8000` also works if Python is installed through the Python launcher.

## Project files

The site uses HTML pages, a shared stylesheet at `css/styles.css`, and illustrations in `images/`. It is published through GitHub Pages. Earlier planning documents and screenshots are in `build/`.

## Launch checks still to finish

The current contact form has a placeholder Formspree endpoint. It needs a real endpoint and a successful delivery test. The HTML also references `js/nav.js` and `js/contact-form.js`, which are missing from the current repository.

Lighthouse before-and-after results and the final reflection still need to be added for Milestone 3.
