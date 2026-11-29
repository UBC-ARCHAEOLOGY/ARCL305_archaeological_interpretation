# ARCL305 Course Website

## Quarto sources and rendered output

- Work from the repository root. Edit `index.qmd`, `syllabus.qmd`, or the relevant source under `weeks/`, `lecture-notes/`, `assignments/`, `readings/`, or `resources/`. Update `references.bib` for bibliography entries and `styles.css` for site styling.
- Check `_quarto.yml` when adding or renaming a page. The project uses an explicit render list and separate navigation entries. Keep Study Guide labels aligned with the source page titles.
- Run `quarto render` from the repository root. Quarto writes the site to `docs/`, the GitHub Pages publication directory. Make changes in the source and regenerate the output. Preserve the `.nojekyll` resource.
- Inspect the rendered pages and links relevant to the change. Review the `docs/` diff for expected changes and incidental generator churn. Include corresponding output for changes intended for the published site. Leave render-only changes out of guidance-only commits.

## Course content checks

- Cross-check week numbers, topics, reading assignments, and assessment references across the syllabus, Study Guides, lecture notes, assignments, readings, and navigation as applicable. Study Guides cover Weeks 1–9 and 11–14. Week 10 is the midterm break.
- Verify bibliographic details against the assigned source and open changed links to confirm that they point to the intended item. For Canvas links, verify the target when authenticated access is available and report any access limits.
- Treat Canvas as the official source for announcements, deadlines, required reading files, submissions, grades, and individual communications. Flag discrepancies for the instructor before changing student-facing requirements.

## Public publication

- Treat the repository, its history, and the site served from `docs/` as public. Publish only student-facing materials cleared for public distribution. Keep required copyrighted reading files on Canvas and link to authorized access. Keep student work, grades, private communications, credentials, and instructor-only materials out of the repository and generated output.
- Before proposing a site update, review the source and rendered diffs, including assets and any newly published files. Summarize the changes and validation in the pull request. Keep merges and publication actions within the instructor's authorization.
