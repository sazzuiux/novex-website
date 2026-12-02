# Novex Engineering LTD — website

Static site (HTML, CSS, JS) hosted on Cloudflare Pages at https://novexengg.com.
Every push to `main` goes live automatically.

## Edit content
Pages are generated from `tools/build.py` so the navbar, footer and sections stay consistent.
Change text there, then run:

    python3 tools/build.py

Styles: `assets/css/style.css` (tokens match the Figma variables). Scripts: `assets/js/main.js`.

## Contact form
Without a form service the form opens the visitor's email app addressed to info@novexengg.com.
To receive submissions directly, create a free form at formspree.io and put its URL in the
form's `action` attribute in `tools/build.py`.
