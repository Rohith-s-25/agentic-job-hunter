#!/usr/bin/env python3
"""Checks for one tailored role. Report only; Claude reads the output and fixes.
Usage: python cv_checks.py --cv CV.docx --jd jd.txt [--letter L.docx] [--prev old1.docx ...]
                            [--forbid "Term A" "Term B"] [--allow "sentence repeated on purpose"]
  ats         : reads the CV as a PDF parser would (pdftotext + pypdf); flags damaged words and junk
  jd-echo     : runs of 6+ words copied from the job ad into the CV or letter
  consistency : numbers in the letter that the CV doesn't contain
  sibling     : sentences / 6-word runs the letter shares with earlier letters
  order       : Education must come before Projects and Skills (recruiter reading order)
  dates       : valid MM/YYYY dates, start before end, Work Experience newest first
  forbid      : terms that must not appear (e.g. the "never both" role left out of this CV)
"""
import argparse, re, subprocess, sys, os, tempfile
import docx, shutil

def soffice():
    """LibreOffice on PATH, or its default Windows install location."""
    for c in ("soffice", "soffice.exe", r"C:\Program Files\LibreOffice\program\soffice.exe",
              r"C:\Program Files (x86)\LibreOffice\program\soffice.exe"):
        if shutil.which(c) or os.path.exists(c):
            return shutil.which(c) or c
    sys.exit("LibreOffice not found: install it (winget install TheDocumentFoundation.LibreOffice)")

def doc_text(p):
    if p.endswith(".docx"):
        d = docx.Document(p)
        return "\n".join(x.text for x in d.paragraphs)
    return open(p, encoding="utf-8", errors="ignore").read()

def words(t):
    return re.findall(r"[a-z0-9£€%.+#/-]+", t.lower().replace("’", "'"))

def grams(t, n=6):
    w = words(t)
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}

def sentences(t):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", " ".join(t.split())) if len(s.split()) >= 5]

def ats(cv, forbid=()):
    out, src = [], doc_text(cv)
    d = docx.Document(cv)
    if d.tables: out.append(f"FAIL tables in CV: {len(d.tables)}")
    hf = [p.text for s in d.sections for p in s.header.paragraphs + s.footer.paragraphs if p.text.strip()]
    if hf: out.append(f"FAIL text in header/footer (parsers often drop it): {hf}")
    tmp = tempfile.mkdtemp()
    subprocess.run([soffice(), "--headless", "--convert-to", "pdf", "--outdir", tmp, cv], capture_output=True)
    pdf = os.path.join(tmp, os.path.basename(cv)[:-5] + ".pdf")
    texts = {}
    if shutil.which("pdftotext"):  # optional on Windows
        texts["pdftotext"] = subprocess.run(["pdftotext", "-nopgbrk", pdf, "-"], capture_output=True, text=True).stdout
    try:
        from pypdf import PdfReader
        texts["pypdf"] = "\n".join(p.extract_text() or "" for p in PdfReader(pdf).pages)
    except ImportError:
        pass
    hyph = set(re.findall(r"\b[A-Za-z]+(?:-[A-Za-z]+)+\b", src))
    for tool, t in texts.items():
        flat = " ".join(t.split())
        bad = [h for h in hyph if h not in flat]
        if bad: out.append(f"FAIL [{tool}] hyphenated words damaged at a line wrap: {sorted(bad)} -> reflow or reword in the PDF")
        pua = sorted({hex(ord(c)) for c in t if 0xE000 <= ord(c) <= 0xF8FF or ord(c) == 0xFFFD})
        if pua: out.append(f"FAIL [{tool}] junk characters: {pua}")
        if not re.search(r"[\w.+-]+@[\w-]+\.\w+", flat): out.append(f"FAIL [{tool}] email not readable")
        if not re.search(r"\+?\d[\d\s()-]{8,}", flat): out.append(f"FAIL [{tool}] phone not readable")
        for term in forbid:
            if re.search(r"\s*".join(map(re.escape, term.split())), flat, re.I): out.append(f"FAIL [{tool}] forbidden term found: {term}")
    return out or ["PASS ats: text reads cleanly in both extractors"]

def order(cv):
    heads = [p.text.strip().upper() for p in docx.Document(cv).paragraphs if p.text.strip() and p.text.strip() == p.text.strip().upper() and len(p.text.split()) <= 4]
    pos = lambda key: next((i for i, h in enumerate(heads) if key in h), None)
    e, later = pos("EDUCATION"), [x for x in (pos("PROJECTS"), pos("SKILLS")) if x is not None]
    if e is None: return ["CHECK order: no EDUCATION heading found"]
    if any(e > x for x in later): return [f"FAIL order: EDUCATION comes after PROJECTS/SKILLS; move it straight after WORK EXPERIENCE (headings seen: {heads})"]
    return ["PASS order: EDUCATION comes before PROJECTS and SKILLS"]

def dates(cv):
    out, sec, ends = [], "", []
    rng = re.compile(r"((?:\d{1,2}/)?\d{4})\s*[–—-]\s*((?:\d{1,2}/)?\d{4}|Present|Current|Now)", re.I)
    val = lambda d: 10**6 if not d[0].isdigit() else (int(d.split("/")[1]) * 12 + int(d.split("/")[0]) if "/" in d else int(d) * 12 + 12)
    for p in docx.Document(cv).paragraphs:
        t = p.text.strip()
        if t and t == t.upper() and len(t.split()) <= 4: sec = t; continue
        for a, b in rng.findall(t):
            bad = [d for d in (a, b) if "/" in d and not 1 <= int(d.split("/")[0]) <= 12]
            if bad: out.append(f"FAIL dates: impossible month in {a} – {b} ({t[:60]})"); continue
            if val(a) > val(b): out.append(f"FAIL dates: start {a} is after end {b} ({t[:60]})")
            if "EXPERIENCE" in sec:
                if "/" not in a or (b[0].isdigit() and "/" not in b): out.append(f"CHECK dates: use MM/YYYY in Work Experience ({a} – {b})")
                ends.append((val(b), t[:40]))
    if any(ends[i][0] < ends[i + 1][0] for i in range(len(ends) - 1)):
        out.append(f"FAIL dates: Work Experience is not newest first: {[e[1] for e in ends]}")
    return out or ["PASS dates: valid, start before end, Work Experience newest first"]

def echo(name, path, jd):
    shared = sorted(grams(doc_text(path)) & grams(jd))
    if not shared: return [f"PASS jd-echo {name}: no 6-word runs copied from the ad"]
    return [f"CHECK jd-echo {name}: {len(shared)} 6-word runs match the ad (fine if it's a tool list or a job title; reword if it's the ad's sentence): {shared[:8]}"]

def consistency(cv, letter):
    nums = lambda t: set(re.findall(r"\d+(?:[.,]\d+)?%?", t))
    c, l = doc_text(cv), doc_text(letter)
    l = re.sub(r"(\+?\d[\d\s]{8,}|\b(19|20)\d\d\b|\b\d{1,2} (January|February|March|April|May|June|July|August|September|October|November|December)\b)", " ", l)
    extra = sorted(n for n in nums(l) - nums(c) if n != "1")
    return [f"CHECK consistency: numbers in letter not in CV: {extra} (each must be a verified fact)"] if extra else ["PASS consistency: every number in the letter is also in the CV"]

def sibling(letter, prev, allow=()):
    new, out = doc_text(letter), []
    ns = sentences(new)
    for p in prev:
        old = doc_text(p); os_ = sentences(old)
        same = [s for s in ns if s in os_ and not any(a in s for a in allow)]
        if ns and os_ and ns[0] == os_[0]: out.append(f"FAIL sibling {os.path.basename(p)}: same opening sentence")
        if same: out.append(f"FAIL sibling {os.path.basename(p)}: identical sentences {same[:3]}")
        g = (grams(new) & grams(old)) - set().union(*[grams(a) for a in allow]) if allow else (grams(new) & grams(old))
        if len(g) > 6: out.append(f"CHECK sibling {os.path.basename(p)}: {len(g)} shared 6-word runs, e.g. {sorted(g)[:4]}")
    return out or ["PASS sibling: no shared sentences with earlier letters"]

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--cv", required=True); a.add_argument("--jd", required=True)
    a.add_argument("--letter"); a.add_argument("--prev", nargs="*", default=[])
    a.add_argument("--forbid", nargs="*", default=[], help="terms that must not appear in the CV")
    a.add_argument("--allow", nargs="*", default=[], help="sentences allowed to repeat across letters (e.g. your right-to-work line)")
    x = a.parse_args(); jd = doc_text(x.jd)
    res = ats(x.cv, x.forbid) + order(x.cv) + dates(x.cv) + echo("CV", x.cv, jd)
    if x.letter:
        res += echo("letter", x.letter, jd) + consistency(x.cv, x.letter) + sibling(x.letter, x.prev, x.allow)
    print("\n".join(res))
    sys.exit(1 if any(r.startswith("FAIL") for r in res) else 0)
