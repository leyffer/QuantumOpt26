# STATUS — 2026-09-03

## Current state

Paper scaffolding is in place under `paper/`:

- **`paper/QuantumOpt.tex`** — `\documentclass[11pt]{article}`, `geometry`
  letterpaper + 1in margins, `amsmath`/`amssymb`. Title "Quantum Optimization:
  Constraint Handling for Quantum Hamiltonian Descent", authors Sven Leyffer and
  David Linnet. Empty `abstract` and empty sections (Introduction, Background,
  Methods, Results, Discussion, Conclusion), each with a `% TODO` placeholder.
  Bibliography activated with `\nocite{*}`, `\bibliographystyle{siam}`,
  `\bibliography{QuantumOpt}`.
- **`paper/QuantumOpt.bib`** — full copy of `docs/project.bib` (16 entries).

Builds cleanly: `pdflatex QuantumOpt && bibtex QuantumOpt && pdflatex QuantumOpt
&& pdflatex QuantumOpt` → exit 0, 16 entries, 0 BibTeX warnings. `QuantumOpt.pdf`
is present; intermediate build files were removed.

## Source material

`docs/` holds the project write-up (`project.tex`/`project.bib`) and 6 reference
PDFs. `docs/project.tex` describes the research directions:
- **Direction A:** alternatives to the augmented Lagrangian for folding general
  constraints into QHDOPT's separable box-constrained class — primary focus is an
  exact/$L_1$ penalty paired with non-smooth QHD.
- **Direction B:** native binary/integer decision variables on the Ising backend.

## Next steps

- Fill in the empty sections of `paper/QuantumOpt.tex` with study content/results.
- (Optional) Add a `Makefile` to `paper/` mirroring `docs/Makefile` for builds.
