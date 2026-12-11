#!/usr/bin/env python3
"""Keyword score with an honest ceiling.
Usage: python keyword_score.py CV.pdf|CV.docx keywords.json

keywords.json: a list of objects, one per JD keyword:
  [{"keyword": "Python", "match": ["python"], "claimable": true},
   {"keyword": "Finance processes", "match": ["finance process"], "claimable": false}]
"match" = lowercase strings; the keyword counts as present if any of them appears in the CV text.
"claimable" = true only if facts.md supports it.

Prints the raw score (matched / all) and the honest ceiling (matched / claimable),
then lists missing claimable keywords (add these, truthfully) and non-claimable ones (gaps).
"""
import json, re, sys

def cv_text(path):
    if path.lower().endswith(".docx"):
        import docx
        return "\n".join(p.text for p in docx.Document(path).paragraphs)
    import pdfplumber
    with pdfplumber.open(path) as d:
        return "\n".join(p.extract_text() or "" for p in d.pages)

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    text = " ".join(cv_text(sys.argv[1]).lower().split())
    text = text.replace("–", "-").replace("’", "'")
    kws = json.load(open(sys.argv[2], encoding="utf-8"))
    hit, miss_claim, miss_gap, stuffed = [], [], [], []
    for k in kws:
        present = any(m.lower() in text for m in k.get("match", [k["keyword"].lower()]))
        if present:
            hit.append(k["keyword"])
            if not k.get("claimable", True):
                stuffed.append(k["keyword"])
        elif k.get("claimable", True):
            miss_claim.append(k["keyword"])
        else:
            miss_gap.append(k["keyword"])
    total = len(kws)
    claimable = sum(1 for k in kws if k.get("claimable", True))
    raw = 100 * len(hit) / total if total else 0
    honest = 100 * (len(hit) - len(stuffed)) / claimable if claimable else 0
    print(f"raw score: {len(hit)}/{total} = {raw:.0f}")
    print(f"honest ceiling: {len(hit) - len(stuffed)}/{claimable} claimable = {honest:.0f}")
    target = raw > 80 or honest >= 100
    print("target met" if target else "target not met: add the missing claimable keywords below, truthfully")
    if miss_claim:
        print("missing (claimable, add naturally):", ", ".join(miss_claim))
    if miss_gap:
        print("missing (not claimable, list as gaps):", ", ".join(miss_gap))
    if stuffed:
        print("WARNING: non-claimable keywords found in the CV, remove them:", ", ".join(stuffed))

if __name__ == "__main__":
    main()
