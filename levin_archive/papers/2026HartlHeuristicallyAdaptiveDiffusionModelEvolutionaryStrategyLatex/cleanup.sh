#!/bin/bash
echo "Cleanup latex compilation files"
rm -f *.aux *.log *.out *.toc *.bbl *.blg *.synctex.gz *.fdb_latexmk *.fls *.dvi *.ps *.spl
rm -f *Notes.bib
if [ "$1" == "all" ]; then
  echo "Try cleanup pdfs"
  rm manuscript.pdf
  rm supporting.pdf
fi
