# CV rules

## The rule above every other rule
Every line must trace to `facts.md`. If a JD keyword or a target (keyword score, word count, page fill) would need a fact that isn't there, leave it out and ask the user. Never add an unconfirmed line silently; if the user approves new wording, add the fact to `facts.md` with the date. (This rule exists because an early test CV claimed a duty, "documented data definitions", only to match a job ad. It wasn't true.)

## Steps (in order)
1. **Decode the JD:** required skills, preferred skills, the form's likely screening questions, and a keyword list of 15–25 items. Mark each keyword *claimable* (supported by `facts.md`) or *not claimable*, and save the list as `keywords.json` (format in `scripts/keyword_score.py` and `examples/keywords.example.json`). Use the ad's exact phrases, never paraphrases, because ATS matching is literal. Save the ad as `jd.txt`.
2. **Six-second scan:** what does the top third of the page say? For Track A roles it must read "data analyst graduate with real projects". Town and right-to-work line (from `profile.md`) go in the contact line.
3. **Screening check:** list the form questions likely to auto-reject (sponsorship, years, licence). If an honest answer will likely be rejected, the verdict is "Likely screened out by the form", whatever the CV looks like.
4. **Write the content** (rules below) into a JSON spec (example: `examples/cv-spec.example.json`).
5. **Build:** `node <skill>/scripts/build_cv.js spec.json <file>.docx`
6. **Page check:** `python <skill>/scripts/check_page.py <file>.docx` must print `FULL` (one page, last line within 10pt of the bottom margin). It also writes the PDF.
7. **Keyword sweep (never skip):** `python <skill>/scripts/keyword_sweep.py jd.txt <file>.pdf`. For every listed phrase that `facts.md` supports, even in different words, add the ad's exact phrase once inside a real bullet, the summary or Skills. Phrases the facts don't support go under Gaps. Ignore filler words. Never add a keyword strip. Rebuild and re-check after adding.
8. **Keyword score:** `python <skill>/scripts/keyword_score.py <file>.pdf keywords.json` → raw score and honest ceiling.
9. **Traceability check:** read every bullet back against `facts.md`. Any bullet that adds a duty, tool, number or outcome not in the facts gets removed or rewritten. Report "Traceability: passed" or list what was removed.
10. **CV checks:** `python <skill>/scripts/cv_checks.py --cv <file>.docx --jd jd.txt`. Fix every FAIL; deal with every CHECK.
11. **Clean check:** `python <skill>/scripts/check_clean.py <file>.docx` (read-only: hidden characters, author fields, AI/provenance metadata). The builder doesn't add marks, so this should pass; if it doesn't, tell the user.
12. **Rebuild and re-run 6–11 after any change.**

## Keyword score: honest target
- Raw score = matched keywords / all keywords.
- Honest ceiling = matched / claimable keywords.
- Target: raw score above 80, **or** an honest ceiling of 100% when the JD has keywords the candidate can't claim. Never add a non-claimable keyword to reach 80. Report both numbers and list the non-claimable keywords under Gaps.

## Format (EU / UK style by default)
- "CV", British spelling, A4, single column, Arial, no tables, no photo, no date of birth. Contact info in the body, not a header.
- Sections in order: Professional Summary → Work Experience → Education → Projects (data roles) → Skills → Certifications & Training → Additional (optional). For a graduate programme, Education may come straight after the Summary.
- **One full page, no empty space at the bottom.** Body text 10pt minimum (9.5pt only as a last resort), dates and locations 9pt minimum.
- **Words:** aim for 500–600. Section caps: Summary 50, Work Experience 250, Education 50, Projects 120, Skills 50, Certifications 50, Additional 50.
- **Dates:** MM/YYYY everywhere.
- **Every bullet = action → skill → result.** About 40–50% of bullets carry a real number. Derived numbers (e.g. 40 calls a day → over 800 a month) must show their working in the report.
- **Line fit:** no line ends with 1–3 orphan words; reword shorter or fuller.

## Content rules
- **Header:** contact line ends with the right-to-work line from `profile.md`, written in full (status and end date).
- **Summary (≤50 words):** years of experience counted honestly from roles on the CV (round down), 2–3 JD skills the candidate has, one real result, the target role named exactly as in the JD.
- **Current role:** 4–5 bullets built only from the facts; present tense.
- **Projects (data roles):** strongest data project first.
- **Mutually exclusive roles:** `facts.md` can mark two roles as "never both" (e.g. a data internship vs a part-time IT support job). Choose by the JD's core duties; state the choice and a one-line reason in the report. Pass the role you left out to `cv_checks.py --forbid` so the check catches it.
- **Skills:** specific, backed elsewhere on the page (no "MS Office", no lone "communication").
- **Never:** numbers on the "Never use" list in `facts.md`, "Cannot claim" items, changed job titles, AI-sounding words (spearheaded, leveraged, seamlessly, robust, dynamic, results-driven, passionate about, proven track record, delve, synergy).

## If the page is short or long
- **Short:** fix orphan lines → bring back true, relevant detail from `facts.md` → spacing up to 1.3× the builder defaults → body up to 10.5pt. Still short → ask for real content; never pad.
- **Long:** fix orphan lines → tighten spacing → cut the least JD-relevant bullet without a keyword or number → 9.5pt body as a last resort.

## Builder spec (build_cv.js)
JSON: `name`, `headline` (target role), `contact` (array of lines), `sections` [{`title`, `text` | `lines` | `bullets` | `items`: [{title, org, loc, date, bullets}]}], optional `layout` {bodyPt, line, margin, sectionBefore, sectionAfter, roleBefore, bulletAfter}. `**bold**` works in strings; linkedin.com/github.com text becomes a link. Defaults: Arial, 10pt, margin 680 DXA. A good starting layout: `{"bodyPt":10,"sectionBefore":160,"roleBefore":90,"bulletAfter":20}`.

File name: `<First>_<Last>_CV_<Company>_<Role>.docx`, plus the PDF from the page check.

## Report (short)
Verdict · words by section and total · bullets with numbers (n/m, %) · keyword score raw and honest ceiling, with the missing claimable and non-claimable keywords · traceability result · cv_checks result · questions for the user · saved folder.
