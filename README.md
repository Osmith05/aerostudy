# AE Study Archive

Personal review notes for aerospace engineering courses at Georgia Tech: topic notes, formula sheets, problem sets with hidden solutions, flashcards and key-concept lists. Plain HTML + Markdown, rendered in the browser, hosted on GitHub Pages. No build step.

Current courses:

| ID | Course | Term |
|---|---|---|
| `fte` | AE 4803 Intro to Flight Test Engineering | Spring 2026 |
| `afd` | AE 4531 Aircraft Flight Dynamics | Spring 2026 |
| `aero` | Aerodynamics (Anderson, *Fundamentals of Aerodynamics*, 6th ed.) | self-study |
| `prop` | Propulsion (Hill & Peterson, *Mechanics and Thermodynamics of Propulsion*, 2nd ed.) | self-study |

## How it works

`index.html` loads `assets/js/app.js`, which reads `content/courses.json`, then each course's `course.json`, and fetches Markdown files on demand. Rendering libraries are vendored in `assets/vendor/` so the site works without a CDN:

| Library | Version | Used for |
|---|---|---|
| marked | 12.0.2 | Markdown |
| KaTeX | 0.16.x | `$inline$` and `$$display$$` math |
| Mermaid | 10.x | ` ```mermaid ` diagrams |

Routes are hash-based (`#/c/afd/lateral-modes`), so GitHub Pages never needs server-side rewrites.

```
index.html
assets/
  css/site.css            colors, layout, typography (one file)
  js/app.js               router, Markdown/KaTeX/Mermaid rendering, flashcards, TODO tracker
  vendor/                 marked, katex (+fonts), mermaid
content/
  courses.json            course registry
  home.md                 front page text
  <course-id>/
    course.json           sidebar structure: sections → items (slug, title, file, type)
    index.md              course landing page
    notes/NN-topic.md     one page per topic
    formulas.md, concepts.md, flashcards.md, sources.md
    problems/*.md
    img/                  local images and plots
scripts/build_glossary.py builds each course's glossary.md from the Key terms and Where lists
scripts/make_plots.py     regenerates the FTE and AFD plots
scripts/make_aero_plots.py  regenerates the Aerodynamics plots
scripts/gasdyn.py         compressible-flow relations used for aero plots and worked numbers
scripts/make_prop_plots.py  regenerates the Propulsion plots
scripts/propulsion.py     cycle, rocket and nozzle relations used for propulsion plots and worked numbers
templates/course/         copy this to start a new course
```

## Run locally

`fetch()` does not work from `file://`, so serve the folder:

```bash
python -m http.server 8000
# open http://localhost:8000
```

## Deploy to GitHub Pages

1. Push this repository to GitHub.
2. Settings → Pages → Source: **Deploy from a branch**, branch `main`, folder `/ (root)`.
3. The site appears at `https://<user>.github.io/<repo>/`.

`.nojekyll` is included so Pages serves every file as-is.

## Add a course

1. Copy `templates/course/` to `content/<new-id>/`.
2. Edit `content/<new-id>/course.json` (code, title, term, accent, items).
3. Add one entry to `content/courses.json`:

```json
{ "id": "<new-id>", "path": "content/<new-id>", "code": "AE XXXX", "short": "Short name",
  "title": "Course Title", "term": "Fall 2026", "accent": "coral", "description": "One line." }
```

Accent options: `amber`, `teal`, `coral`, `sky`, `lime`, `rose` (defined in `site.css`).

4. After writing notes, run `python3 scripts/build_glossary.py <new-id>` to build the course glossary page.

Nothing in `assets/` needs to change.

## Writing conventions

| Need | Syntax |
|---|---|
| Inline / display math | `$...$`, `$$ ... $$` (display on its own lines) |
| Literal dollar sign | `\$` |
| Absolute value inside a table cell | `\vert{}x\vert{}` (a bare pipe character ends the cell) |
| Diagram | fenced code block with language `mermaid` |
| Image with caption | `![alt](../img/file.png "Caption text")` |
| Link to another page in the same course | relative `.md` path, e.g. `[modes](07-longitudinal-modes.md)` |
| Link to another course | hash route, e.g. `[drag curve](#/c/afd/aero-performance-review)` |
| Callout | `> [!NOTE]`, `> [!DEF]`, `> [!KEY]`, `> [!WARN]`, `> [!TODO]` on the first line of a blockquote |
| Unverified item | `[TODO: what to check]` (listed on each course's **Open TODOs** page) |
| Term list | lines of `Term :: definition` in one paragraph |
| Key terms on a topic page | `## Key terms` heading right after the intro, followed by a term list. Define every technical word the page uses, assuming no prior knowledge |
| Symbols under an equation | a line `Where:` directly after the `$$` block, then a list of `+ $symbol$: meaning (units)` items (the `+` bullet keeps the list separate from any `-` list that follows). Name every symbol the first time it appears on the page |
| Hidden solution | `<details><summary>Solution</summary>` … `</details>` with blank lines inside |
| Page metadata | front matter: `status:`, `sources:`, `updated:` |
| Flashcards | `# Deck`, then `## Question` and answer text below |

Page `status` values: `draft` (written, partly unverified), `stub` (outline only), `reviewed` (checked against sources).

Glossary pages are generated; edit the topic page and rerun `python3 scripts/build_glossary.py`, do not edit `glossary.md` by hand.

## Regenerate plots

```bash
pip install numpy scipy matplotlib
python scripts/make_plots.py
python scripts/make_aero_plots.py
python scripts/make_prop_plots.py
```

## Source material

Notes are written from my lecture notes, course handouts and the assigned textbooks. The textbooks, lecture PDFs and reference-library documents themselves are **not** in this repository and should not be added: they are copyrighted or distribution-limited. `.gitignore` blocks PDFs and Office files by default.
