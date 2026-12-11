#!/usr/bin/env python3
"""Read-only file-hygiene check for a CV or cover letter (.docx). Changes nothing.
Usage: python check_clean.py FILE.docx
Reports: hidden/invisible characters in the text, the author fields, and any AI or
provenance hints in the file details. Expected result for build_cv.js output: all clean.
"""
import re, sys, unicodedata, zipfile

TEXT = re.compile(r"^word/(document|header\d*|footer\d*|footnotes|endnotes|comments)\.xml$")
HINT = re.compile(r"claude|anthropic|openai|chatgpt|gemini|copilot|c2pa|synthid", re.I)

def hidden(c):
    o = ord(c)
    return unicodedata.category(c) == "Cf" or 0xFE00 <= o <= 0xFE0F or 0xE0000 <= o <= 0xE007F

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    z = zipfile.ZipFile(sys.argv[1])
    count, ok = 0, True
    for name in z.namelist():
        if TEXT.match(name):
            count += sum(1 for c in z.read(name).decode("utf-8", "ignore") if hidden(c))
    print(f"hidden characters in text: {count}")
    ok &= count == 0
    for name in [n for n in z.namelist() if n.startswith(("docProps/", "customXml/"))]:
        data = z.read(name).decode("utf-8", "ignore")
        for tag in ("dc:creator", "cp:lastModifiedBy"):
            m = re.search(rf"<{tag}>(.*?)</{tag}>", data)
            if m:
                print(f"{tag}: {m.group(1) or '(empty)'}")
        hints = sorted(set(h.lower() for h in HINT.findall(data)))
        if hints:
            print(f"AI/provenance hint in {name}: {', '.join(hints)}")
            ok = False
    print("CLEAN" if ok else "NOT CLEAN: tell the user before sending the file")

if __name__ == "__main__":
    main()
