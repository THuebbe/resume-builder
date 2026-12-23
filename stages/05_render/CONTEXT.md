# Stage 05 — Render and export

## Inputs
- This run: `03_draft.md` (post-review)
- Standing: `_shared/template/`, `_shared/layout.md`, `_shared/ats.md`
- Do not load: fact bank, voice, other applications

## Process
1. Run `skills/render-pages.md`.
2. Tobi exports the PDF (desktop app preferred).
3. Run `skills/export-check.md` on the PDF.
4. Fix and re-export until clean.

## Output
`applications/<run>/05_render/` with page1/page2 sources, the final PDF, and `notes.md`

File names (Tobi, 12-22-2026; applies from the GAF/Loenbro era on, older runs keep their names):
- Resume: `{Company} - Tobi Huebbe Resume.pdf` (e.g. `Loenbro - Tobi Huebbe Resume.pdf`)
- Cover letter: `{Company} - Tobi Huebbe Cover Letter.pdf`
- {Company} is the hiring company's plain name; for a second role at the same company add the role
  in parentheses, e.g. `Nordex (WTG Sales) - Tobi Huebbe Resume.pdf`.
(export check results, ATS checker result, date sent, where sent).

## Check
Tobi approves the final PDF.
