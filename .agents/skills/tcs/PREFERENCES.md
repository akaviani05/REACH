# Global TCS preferences

## General preferences

- For a research question, spend roughly 90% of the time finding and rigorously checking the solution, 9% writing and refining the report, and 1% on routine production checks. Correctness and excellent writing are equally important; the percentages guide time, not quality. Adjust them to the task: exposition of a known result calls for more writing time.
- Lead with the outcome, why the problem matters, and what motivates the key idea. Introduce the result to the supervisor before diving into technical details. Revise for clarity in additional passes when needed.
- Keep routine production checks brief: use the LaTeX build log and extracted PDF text, and inspect git diffs only as needed and at finalization. Skip page-image rendering for ordinary text checks. Inspect figures carefully when creating or revising them, and render pages when requested or when diagnosing a concrete visual or layout issue.

## LaTeX template

- Use the supervisor's LaTeX template exactly. Preserve its fonts, package options, layout, colors, theorem styles and numbering, and bibliography style.
- Keep the template preamble in one shared `header.tex` per project and load it with `\input{header.tex}`. Keep report sources to the document metadata, any report-specific macros, and the text. Copy the skill's `assets/header.tex` once into the report directory and start new reports from `assets/template.tex`.
- Put the abstract and table of contents on the same page. Call `\reportcontents` just after the abstract to print the contents and start the main text on a new page.
- Use one shared `references.bib` per project. Put it beside the shared header, cite its entries with citation commands, and print each report's bibliography with `\printbibliography`. Build from the directory containing these files.
