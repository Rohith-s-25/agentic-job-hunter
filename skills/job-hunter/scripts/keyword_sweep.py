#!/usr/bin/env python3
"""Keyword sweep: list every job-ad phrase that is missing from the CV.
Tip: add your own country and city names to STOP so locations aren't reported.
Usage: python keyword_sweep.py jd.txt CV.pdf|CV.docx [--top 60]

Pulls 1-3 word phrases from the job ad (skipping filler words), keeps the ones
that look like skills, tasks or domain terms, and prints those NOT found in the CV,
most repeated first. It doesn't decide anything: for each missing phrase, check
facts.md. If the facts support it, add the ad's exact phrase to a real bullet,
the summary or Skills. If not, list it as a gap. Never add an unsupported phrase.
"""
import re, sys
from collections import Counter

STOP = set("""a an the and or of to in on for with by at from as is are be been being this that these those
it its you your we our us they their them he she his her will would can could should may might must shall
into within across over under about than then so such not no nor also more most other some any all each
every both either neither own same very just only including include includes etc e.g ie i.e role roles
team teams work working job position candidate candidates apply application applications ability able
strong good great excellent proven experience experienced years year plus desired essential required
requirement requirements responsibilities responsibility key new well using use used make makes making
help helps ensure ensuring provide providing support supporting deliver delivering across various
opportunity opportunities company organisation organization business businesses within role's who what
where when which while how why have has had do does did get gets permanent
onsite hybrid remote office options available only please online website link apply via talent acquisition
touch regarding reserve right draw shortlist interview bank's bank our customers colleagues communities
successful focus centred ensuring need needs leading range products services powered evolving digital
landscape understand closely play crucial critical initiatives similar related field industry skills goals
objectives contribute partner take ownership enable grasp quickly informed compelling informative intuitive
tell story meet those various departments e.g activities areas level levels day days""".split())

def text_of(path):
    if path.lower().endswith(".docx"):
        import docx
        return "\n".join(p.text for p in docx.Document(path).paragraphs)
    if path.lower().endswith(".pdf"):
        import pdfplumber
        with pdfplumber.open(path) as d:
            return "\n".join(p.extract_text() or "" for p in d.pages)
    return open(path, encoding="utf-8", errors="ignore").read()

def norm(s):
    s = s.lower().replace("–", "-").replace("’", "'").replace("visualization", "visualisation")
    s = s.replace("behavior", "behaviour").replace("organization", "organisation")
    s = re.sub(r"[.,;:!?()\[\]\"]", " ", s)
    return " ".join(re.findall(r"[a-z0-9+#/\-']+", s))

def phrases(text):
    words = norm(text).split()
    out = Counter()
    for n in (1, 2, 3):
        for i in range(len(words) - n + 1):
            g = words[i:i + n]
            if any(w in STOP for w in g) or any(len(w) < 2 for w in g):
                continue
            if n == 1 and (len(g[0]) < 4 or g[0] in STOP):
                continue
            out[" ".join(g)] += 1
    return out

def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    top = int(sys.argv[sys.argv.index("--top") + 1]) if "--top" in sys.argv else 80
    jd, cv = text_of(sys.argv[1]), norm(text_of(sys.argv[2]))
    cv_stems = " " + " ".join(w.rstrip("s") for w in cv.split()) + " "
    missing = []
    ranked = sorted(phrases(jd).items(), key=lambda pc: (-pc[1], {2: 0, 1: 1, 3: 2}[len(pc[0].split())], pc[0]))
    for p, c in ranked:
        stem = " " + " ".join(w.rstrip("s") for w in p.split()) + " "
        if p not in cv and stem not in cv_stems:
            missing.append((p, c))
    # prefer two-word phrases: drop a single word or a three-word phrase
    # when a missing two-word phrase overlaps it and appears at least as often
    two = [(q, d) for q, d in missing if len(q.split()) == 2]
    keep = []
    for p, c in missing:
        n = len(p.split())
        if n == 1 and any(p in q.split() and d >= c for q, d in two):
            continue
        if n == 3 and any(q in p and d >= c for q, d in two):
            continue
        keep.append((p, c))
    print(f"Job-ad phrases not found in the CV (most repeated first, top {top}):")
    for p, c in keep[:top]:
        print(f"  {c}x  {p}")
    print("\nFor each: supported by facts.md? -> add the exact phrase. Not supported? -> list as a gap.")

if __name__ == "__main__":
    main()
