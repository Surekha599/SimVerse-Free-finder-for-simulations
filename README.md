# SIMVERSE — Learn by playing

A cozy little library of science & maths simulations, virtual labs and interactives for **Classes 9 to 12**, sorted class by class, chapter by chapter, topic by topic.

SIMVERSE does not host simulations. It curates them: each topic in the syllabus is mapped to the best free interactive on the web where one exists (PhET, OLabs, DIKSHA, CK-12, GeoGebra, JavaLab, LabXchange and more). A student picks a class, a subject, a chapter and a topic — and the simulations for that topic are one click away.

| | |
|---|---|
| Classes | 9, 10, 11, 12 |
| Subjects | Physics, Chemistry, Mathematics |
| Chapters mapped | 130 |
| Topics | 1,099 (461 with a simulation ready) |
| Simulation links | 694, from 14 sources |

## Run it

There is no build step and nothing to install.

- Double-click `index.html`, **or**
- serve the folder and open <http://localhost:8000>:

  ```bash
  python3 -m http.server 8000
  ```

## Publish it on GitHub Pages

A workflow is included, so the site redeploys on every push to `main`.

1. Push this repository to GitHub (see below).
2. Go to **Settings → Pages → Build and deployment** and set **Source** to **GitHub Actions**.
3. The *Deploy to GitHub Pages* workflow runs automatically. When it is green, the site is live at
   `https://<your-username>.github.io/<repo-name>/`.

Prefer the simpler route? Delete `.github/workflows/pages.yml`, then set **Source** to **Deploy from a branch** → `main` → `/ (root)`.

## Publish it on Streamlit

The site is static, so Streamlit needs a Python entry point. `streamlit_app.py` is a thin wrapper that embeds `index.html` full-window and unchanged — it does not alter the site.

1. Keep `index.html`, `streamlit_app.py` and `requirements.txt` together in the repository root.
2. On [share.streamlit.io](https://share.streamlit.io), create the app with:
   - **Repository**: your repo
   - **Branch**: `main`
   - **Main file path**: `streamlit_app.py`
3. Click **Deploy**. `requirements.txt` installs Streamlit; nothing else is needed.

To try it locally: `pip install -r requirements.txt`, then `streamlit run streamlit_app.py`.

### Push this folder to a new GitHub repository

```bash
cd simverse
git remote add origin https://github.com/<your-username>/simverse.git
git push -u origin main
```

Or, with the GitHub CLI:

```bash
cd simverse
gh repo create simverse --public --source=. --push
```

## Project layout

```
.
├── index.html                  # the whole app: styles, UI, router and dataset
├── streamlit_app.py            # entry point for Streamlit; embeds index.html
├── requirements.txt            # Streamlit dependency
├── .github/workflows/pages.yml # deploys the site to GitHub Pages on every push
├── .nojekyll                   # tells GitHub Pages to serve files as-is
├── LICENSE
└── README.md
```

`index.html` is self-contained. It loads no external scripts, styles, fonts or images, and stores nothing in the browser.

Deep links work on any static host because navigation uses hash routes:

```
#/c/<class>/<subject>/<chapter-index>/<topic-index>
#/c/10/Physics/0/3
```

## Updating the content

All content lives in one place: the `<script id="sim-data" type="application/json">` block near the bottom of `index.html`. It is a snapshot of three content-audit Google Sheets (linked in the site footer), last synced **12 November 2026**.

```jsonc
{
  "meta": {
    "title": "SIMVERSE",
    "synced": "12 November 2026",          // not displayed; see the note below
    "sourcesheets": [ { "name": "…", "url": "…" } ]
  },
  "classes": {
    "9": {
      "Physics": [
        {
          "name": "Chapter 8: Motion",
          "topics": [
            {
              "name": "Speed",
              "code": "",                    // optional topic code
              "links": [                    // empty array → shown as "coming soon"
                { "source": "PhET", "url": "https://…", "domain": "phet.colorado.edu" }
              ],
              "notes": []                   // free-text remarks from the audit sheet
            }
          ]
        }
      ]
    }
  },
  "totals": { "chapters": 130, "topics": 1099, "links": 694, "withLinks": 461 }  // shown on the home page
}
```

When you edit it, keep these things in mind:

- It must stay **valid JSON** — the app reads it with `JSON.parse`. A stray comma or trailing comma breaks the page.
- Do not put the literal text `</script>` inside the block.
- Update `totals`; the home page shows those numbers as they are.
- The "Sheets synced · 12 Nov 2026" text in the top bar and the "Data synced 12 Nov 2026" line in the footer are **hard-coded** in `index.html` (search for `12 Nov 2026`). `meta.synced` is not displayed anywhere, so change all three by hand when you re-sync.

## Good to know

- The footer links to the three source Google Sheets. Check their sharing settings before making this repository public.
- Every simulation is hosted and maintained by a third party. SIMVERSE only links to them, so a link can go stale; each card shows its source and domain so it is easy to report or replace.
- The mascot and all artwork are embedded in `index.html`, so the site makes no network requests of its own. (The simulations it links to are another matter — those need the internet.)

## License

Released under the [MIT License](LICENSE).
