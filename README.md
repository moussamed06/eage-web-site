# EAGE Student Chapter · University of Nouakchott — website

Static site in plain HTML, CSS and JS. English at `/`, French at `/fr/`, Arabic (right to left) at `/ar/`.

## Edit
- Facts (events, board, stats, email, social links, partners): `data/*.json`.
  Anything left `null` or `"verified": false` shows a yellow **to confirm** tag on the site.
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
