# PLAN 2026-09-03 — QuantumOpt.tex paper skeleton + bibliography

## Context

The QuantumOpt26 project studies extending `QHDOPT` with exact-penalty constraint
handling (Direction A) and native binary variables (Direction B), as described in
`docs/project.tex`. We created a dedicated LaTeX article, `paper/QuantumOpt.tex`,
to collect the *results* of this study. This session only creates the scaffolding
so future sessions can add content without setup friction.

## Deliverables (both in `paper/`)

1. **`QuantumOpt.bib`** — full copy of `docs/project.bib` (all 16 entries: the 6
   papers with PDFs in `docs/` plus supporting theory references). Verified
   PDF→key mapping:
   - `2409.03121v1.pdf` → `kushnir2025qhdopt`
   - `2503.15878v1.pdf` → `leng2025quantumhamiltoniandescentnonsmooth`
   - `2504.14841v1.pdf` → `leng2025subexponentialquantumspeedupoptimization`
   - `2605.12066v1.pdf` → `wu2026benchmarkingresourceanalysisaugmentedlagrangian`
   - `2607.16996v1.pdf` → `liu2026encodingchoicesfaulttolerantresource`
   - `QHD_augLagNLP.pdf` → `11250109`

2. **`QuantumOpt.tex`** — `article`, `11pt`, `letterpaper`, `margin=1in`.
   Title/authors/date match `docs/project.tex`. Empty `abstract` and empty
   standard research-paper sections (Introduction, Background, Methods, Results,
   Discussion, Conclusion), each with a `% TODO` placeholder. Bibliography via
   `\nocite{*}` + `\bibliographystyle{siam}` + `\bibliography{QuantumOpt}`.

## Decisions

- Section skeleton: standard research paper (user choice).
- Bib scope: all of `project.bib` (user choice).
- `\nocite{*}` is the single command that activates all references.
- Bib style `siam`, matching `docs/project.tex`.

## Verification (done)

Built with `pdflatex → bibtex → pdflatex → pdflatex`: exit 0, 16 entries used,
0 BibTeX warnings, `QuantumOpt.pdf` produced. Intermediate build files removed.
