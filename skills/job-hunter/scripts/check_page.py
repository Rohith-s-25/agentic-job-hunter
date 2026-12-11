#!/usr/bin/env python3
"""One-page check for a CV (Windows, macOS or Linux).
Usage: python check_page.py CV.docx [MARGIN_DXA=680]
Converts the .docx to a PDF next to it with LibreOffice, then prints:
  pages=<n>  gap_to_bottom=<pt>  FULL | SHORT | OVERFLOW
FULL = one page and the last line within 10pt of the bottom margin.
Needs: LibreOffice, and `pip install pdfplumber`.
"""
import os, shutil, subprocess, sys

def soffice():
    for c in ("soffice", "soffice.exe", r"C:\Program Files\LibreOffice\program\soffice.exe",
              r"C:\Program Files (x86)\LibreOffice\program\soffice.exe"):
        if shutil.which(c) or os.path.exists(c):
            return shutil.which(c) or c
    sys.exit("LibreOffice not found: install it (winget install TheDocumentFoundation.LibreOffice)")

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    docx = os.path.abspath(sys.argv[1])
    margin_pt = (int(sys.argv[2]) if len(sys.argv) > 2 else 680) / 20
    outdir = os.path.dirname(docx)
    subprocess.run([soffice(), "--headless", "--convert-to", "pdf", "--outdir", outdir, docx],
                   capture_output=True, check=False)
    pdf = os.path.splitext(docx)[0] + ".pdf"
    if not os.path.exists(pdf):
        sys.exit(f"PDF not created: {pdf} (is a LibreOffice window open? close it and retry)")
    import pdfplumber
    with pdfplumber.open(pdf) as doc:
        pages = len(doc.pages)
        last = doc.pages[-1]
        words = last.extract_words()
        bottom = max((w["bottom"] for w in words), default=0)
        gap = (last.height - margin_pt) - bottom
    if pages > 1:
        verdict = "OVERFLOW"
    elif gap <= 10:
        verdict = "FULL"
    else:
        verdict = "SHORT"
    print(f"pages={pages}  gap_to_bottom={gap:.1f}pt  {verdict}")
    print(f"pdf={pdf}")

if __name__ == "__main__":
    main()
