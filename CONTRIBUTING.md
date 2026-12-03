# Contributing

[简体中文](CONTRIBUTING.zh-CN.md)

When reporting an error, give the file path and section or question number, show the current text or result, and include the proposed correction with its source or calculation.

- For lecture notes, record the slide page and explain the correction. Use the existing pending-review notes where the available sources do not resolve a discrepancy.
- For homework, specify the source, units, year range, and estimation assumptions when changing a data series or result. Update the related tables, figures, and calculation files as needed.
- Keep the English and Chinese repository guides in sync. After editing a document, run `latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex` in its directory. Check the affected pages and update the reading PDF alongside its source.

Use English Conventional Commits for commit messages, such as `docs: clarify chapter coverage` or `fix: correct an investment-rate calculation`. [License terms](LICENSE)
