---
name: multi-market-addon
description: Small backup job search in other countries (e.g. UAE, Qatar, Germany, Netherlands, India, UK) for entry-level data analyst roles, as an add-on to the job-hunter skill. Reuses its facts, CV rules, scripts and tracker, and adds only country rules - visa sponsorship checks, pay floors, CV style and header lines. Use when the user asks to search or apply abroad, or names one of the configured countries.
---

# Multi-market add-on

A thin add-on to **job-hunter**. The home market stays the main search; abroad is a backup, never a replacement.

**Shared with job-hunter. Read those files from the job-hunter skill folder, never copy them:**
- `references/facts.md`: the only source of facts
- `references/cv-rules.md`: CV steps, keyword sweep, honest keyword target, traceability, checks
- `references/scoring.md`: hard stops and fit score (country changes below)
- `references/apply.md`, `references/outreach.md`, `references/profile.md`: the submit gate, standard answers, inbox and networking
- `references/tracker.md` and the `scripts/` folder

If job-hunter isn't installed, stop and say so.

**This add-on's own files:** `references/markets.md` (country rules, sources, sponsor checks) and `references/cv-markets.md` (country CV styles, header lines, form answers). Personal settings (market order, pay floors, nationality line) live in `references/markets-profile.md`, copied from `markets-profile.example.md` and never committed.

## Rules on top of job-hunter's
1. **Volume:** at most **2 abroad CVs a week**, only for roles scoring **7+** that pass the 72-hour rule. Abroad never takes a home-market slot, and an abroad run never replaces the day's home run.
2. **Track A only** (data analyst family). No support roles abroad.
3. **Market order:** as set in `markets-profile.md`. A first-priority market's 7+ role keeps its slot even against a higher-scoring role elsewhere.
4. **Never pay anything, and skip any ad asking the candidate to pay** for a visa, placement, training or "processing".
5. **Right-to-work and sponsorship answers on forms: always ask the user first.**
6. **Pay and visa figures are dated.** On the first run each January, or if a figure looks wrong, re-check it on the official page listed in `markets.md` before using it, and say what changed.

## Modes

| User says | Mode |
|---|---|
| "search abroad", "abroad run" | Search |
| "tailor abroad 1" | Tailor |
| "apply abroad 1" | Apply (job-hunter's apply gate, unchanged) |
| "abroad review" | Review |

### Search
1. Read the weekly count: abroad CVs built this week (tracker notes contain `market:` and `CV ready`). If 2 already, search only to record roles; don't shortlist.
2. Search the sources in `markets.md` in the configured market order. Keep the whole abroad search small: about a third of a normal home run.
3. Dedupe against the local tracker; check live with `node check-liveness.mjs`; fetch the full JD from the employer page.
4. Score with job-hunter's `scoring.md`, then apply the country changes and filters in `markets.md` (sponsor register, pay floor, language, scam, "local candidates only").
5. Record every screened role in the tracker with `market:<country>` at the start of the notes (skipped ones with the reason).
6. Output:
```
Abroad: <n> searched · <s> skipped · CVs this week <k>/2
1. <Role> – <Company> (<city>, <country>) · fit <x>/10 · sponsor <register yes / stated / not stated> · pay <stated vs floor>
   Why / Gaps / Risks (visa, pay, language) · posted <date> · <URL>
Reply "tailor abroad 1" to build a CV.
```

### Tailor
Follow job-hunter's Tailor mode and `cv-rules.md` exactly, with the country style, header line and cover-letter sentence from `cv-markets.md`. Note `market:<country>` and `CV ready <date>` on the tracker row.

### Apply
job-hunter's `apply.md`, unchanged, plus the country form answers in `cv-markets.md`. Show the full form, wait for "submit".

### Review (every 4 weeks, or on request)
Count abroad rows from the last 28 days by country: screened, scored 7+, applied, replies, interviews. For any country with **no 7+ roles or no replies after 4 weeks**, recommend pausing it; never pause one without the user's OK. If abroad as a whole has produced nothing after 8 weeks, say so plainly and recommend stopping it.
