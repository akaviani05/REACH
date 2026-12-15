# Report inventory

2026-12-15-01 · [Where directed reachability spends its space](2026-12-15-01-reachability.pdf) · [TeX](2026-12-15-01-reachability.tex). Literature review and deterministic reconstruction. Revised §§2 and 5 on uniform JAG simulation and catalytic sharing. Built and checked (8 pages). See [source notes](../LITERATURE.md) for access and verification limits.

Use `YYYY-MM-DD-NN-name` starting at `01` each day. Retain editable TeX and inspected PDF together and list both here with status.

Use shared `header.tex` and `references.bib`; start from the bundled `template.tex`. From `report/` use `latexmk -pdf -interaction=nonstopmode -halt-on-error STEM.tex` with Biber. Default `TEXMFVAR` is `/home/ubuntu/.texlive2021/texmf-var`. The shared header emits benign repeated hyperref option warnings.
