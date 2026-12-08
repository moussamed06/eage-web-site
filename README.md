# EAGE Student Chapter · University of Nouakchott — website

Static site in plain HTML, CSS and JS. English at `/`, French at `/fr/`, Arabic (right to left) at `/ar/`.

## Edit
- Five sections: Home (`index`), About & Board (`about`), Activities (`activities`), Resources (`resources`), Partners & Contact (`partners`).
- Facts: `data/site.json` (chapter code, member count, email, LinkedIn page, Google Form link `join_form`, FST logo path `fst_logo`, outreach list, EAGE benefits, research), `data/team.json` (advisor and board, LinkedIn links), `data/activities.json` (roadmap).
  Anything left `null` or `"verified": false` shows a yellow **to confirm** tag on the site.
- Home animation: the Sahara-to-Adrar journey is drawn in `tools/scenes.py` and moved on scroll by `assets/js/site.js`.
- Logos: the site uses the official chapter logo unchanged (`assets/img/logo-official-*.png`). Never recolour or reshape it. Put the FST logo in `assets/img/` and set `fst_logo` in `data/site.json`.
- Footer disclaimer text: `DISCLAIMER` in `tools/build.py`.
- Brochure PDF: `python3 tools/brochure.py` (needs Playwright) rebuilds `assets/docs/unsc-chapter-brochure.pdf` from the same data.
- Page text in all three languages: the `T` dictionary in `tools/build.py`.
- Styles: `assets/css/site.css` (tokens from the chapter's visual identity guide).

Then rebuild the pages and commit the generated HTML:

```
python3 tools/build.py
```

Every page has a twin in each language; add a new page to `PAGES` and to each language in `T`.

## Preview locally
```
python3 -m http.server 8000
```

## Deploy
Vercel, connected to this repo: every push to `main` deploys.
