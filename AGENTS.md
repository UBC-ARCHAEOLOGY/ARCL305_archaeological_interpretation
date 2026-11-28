# ARCL305 course website maintenance

## Source and rendering

- Edit the `.qmd` source files for course pages. Use `references.bib` for bibliographic references and `_quarto.yml` for site configuration and navigation.
- Render after editing the source. Quarto writes the generated site to `docs/`. Make page corrections in the source files so they persist across renders.

## Course content

- When maintaining the Syllabus, Lecture Notes, Study Guides, Assignments, or Readings, follow the site's existing English style, terminology, citation format, and navigation structure.
- Write Study Guides for undergraduate students. Explain specialist terms in clear English when they are introduced.
- Verify teaching weeks, dates, grading weights, course policies, and required readings against the course materials designated by the instructor. List any conflicts between versions in the delivery notes.

## Public and restricted materials

- Keep student submissions, grades, individual feedback, TA-only answers, and restricted handouts in Canvas or another access-controlled space.
- Use confirmed Canvas links on the public site when appropriate. Report Canvas URL verification separately from access verification with an authorized account, including any check that could not be completed.

## Verification and publishing

- For any task that changes site content, run `quarto render` from the repository root and check the affected rendered pages for navigation, citations, and links.
- When publishing is authorized, verify the GitHub Pages deployment status and open the affected live pages to confirm the published result. GitHub Pages serves the rendered site from `/docs` on `main`.
