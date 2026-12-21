# SPEPP Laos and Bangladesh Evaluation: shared site

Static site for sharing material on the impact evaluation of KOICA's Saemaul Plus End Poverty Program (SPEPP, 혁신적 농촌공동체 개발 프로그램) in Lao PDR and Bangladesh. It follows the layout of the Papua MNCH evaluation site (`koica-papua/project_info`) and is meant to be served with GitHub Pages from the `main` branch root.

The site is public to anyone with the link once published. `robots.txt` and a `noindex` meta tag keep it out of search engines, but they do not restrict access.

## Layout

- `index.html`: landing page with one section per country
- `laos/pdm/index.html`: Laos Project Design Matrix (impact, outcomes, outputs, indicators, targets, means of verification, activities, assumptions)
- `bangladesh/pdm/index.html`: Bangladesh Project Design Matrix (same structure)
- `assets/lang.js`, `assets/lang.css`: English / Korean language switch shared by all pages
- `build/`: the generator. `pdm_data.py` holds all PDM content, `build.py` writes the three pages, `preview.py` writes a single-file preview, `pdm.css` and `home.css` are the page styles

Sources and build decisions are kept in `BUILD_NOTES.md`, not on the pages.

## Editing the PDM

The three HTML pages are generated. Do not edit them by hand.

1. Edit `build/pdm_data.py`. Every text is a pair `(English, Korean)`.
2. Run `python3 build/build.py` from the repository root.
3. Commit and push to `main`; the site updates within a minute or two.

`python3 build/preview.py out.html` writes the whole site into one HTML file for checking before a push.

## Languages

Every page is bilingual. Korean follows the source documents; English was translated for the site. The language switch works as on the Papua site: the choice is remembered per browser, and `?lang=ko` or `?lang=en` in a link sets it.

## Adding material

1. Put the page in the country folder (`laos/maps/`, `bangladesh/survey/`, ...) or at the top level if it covers both countries.
2. Add an entry to the matching country section of the landing page (in `build/build.py`, `home_inner`).
3. Provide both English and Korean text.
4. Record sources and decisions in `BUILD_NOTES.md`.
