# tools — render helpers

- `build.py content.json` (env `RUN=<run>/05_render`): writes page1/page2 `.dc.html` from the template and a
  `preview.html` for measuring. Content JSON shape: see any run's history or `applications/*/03_draft.md`.
- `measure.js preview.html out.pdf`: renders with Playwright, prints page fill and short last lines, writes PDF + PNG.
- `cover.py cover.json out.dc.html preview.html`: one-page cover letter with the resume header.
- `draftmd.py content.json 03_draft.md "<heading>"`: writes the plain-text draft from the content JSON.
- Fonts: `npm pack @fontsource-variable/archivo @fontsource/ibm-plex-mono` into a scratch `fonts/` folder;
  update the FONTS path at the top of build.py / cover.py.
