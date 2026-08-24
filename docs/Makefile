# Variables
MAIN = project
BIB  = project

.PHONY: all clean pristine

# Default target: builds the PDF
all: $(MAIN).pdf

# Compilation sequence for LaTeX + BibTeX
$(MAIN).pdf: $(MAIN).tex $(BIB).bib
	pdflatex $(MAIN).tex
	bibtex $(MAIN)
	pdflatex $(MAIN).tex
	pdflatex $(MAIN).tex

# Clean up intermediate build files, keeping the PDF
clean:
	rm -f *.aux *.bbl *.blg *.log *.out *.toc *~

# Clean up all generated files, including the PDF
pristine: clean
	rm -f $(MAIN).pdf
