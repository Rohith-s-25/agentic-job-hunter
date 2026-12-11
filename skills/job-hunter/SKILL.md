---
name: job-hunter
description: Agentic job search for entry-level data analyst roles (with support/ops analyst roles as a backup track), run in Claude Code. Finds fresh roles, checks they are still open, scores them honestly, tailors one-page CVs from a single facts file, drafts outreach, checks the inbox, applies only after the user's explicit "submit", and checks monthly whether scores predict interviews. Use when the user asks to find jobs, run the search, tailor a CV, apply, network, check replies, prep an interview, update the tracker or review results.
---

# Job Hunter

A small, opinionated job-search agent for Claude Code. It combines a search-and-screen pipeline, an honest CV builder and a strict human-approval gate with the tracker, liveness checks and calibration scripts of [career-ops](https://github.com/career-ops-hq/career-ops) (open source, MIT).

**Where it runs:** Claude Code in a terminal, started from your career-ops folder (`<CAREER_OPS_DIR>`), where the career-ops scripts and tracker live. This skill's own scripts are in `<skill>/scripts/`. On Windows run them with `python` and `node`, not `python3`. If a script fails because a package is missing, run `scripts/setup.ps1` (Windows) once.

**Before the first run:** copy `references/facts.example.md` to `references/facts.md` and `references/profile.example.md` to `references/profile.md`, and fill both in with your own details. Neither file is ever committed (see `.gitignore`).

**Goal:** interviews, not application counts. Truth over volume.

## Modes

| User says | Mode |
|---|---|
| "run the search", "find jobs", daily run | **Search** → Score → Shortlist |
| "tailor 1, 3", "make the CV for <role>" | **Tailor** |
| "apply 1", "apply to <role>" | **Apply** (never submits without the user's "submit") |
| "check replies", "inbox" | **Inbox** |
| "networking", "who should I message" | **Network** |
| "I have an interview with …" | **Interview prep** |
| "review results", first run of each month | **Calibrate** |

Load only the reference files the current mode needs (listed in each mode). This keeps each run small and cheap.

## Rules that apply in every mode

1. **Facts come only from `references/facts.md`.** Never invent a skill, tool, duty, metric, date or title. A target (ATS score, word count, page fill) never justifies an invented line. If something isn't in the facts, ask the user.
2. **Never submit, send or post anything without the user's explicit go-ahead for that exact item.** For applications: show the completely filled form first (every answer, every file, every gap), then wait for "submit". An earlier "apply" doesn't count. Messages and emails are drafts the user sends unless they say "send" for that one.
3. **Never pay, never enter passwords, never type ID or bank numbers.** Leave sign-ins and one-time codes to the user.
4. **Right-to-work and sponsorship questions:** always ask the user before answering on any form, even with a standard answer on file. Watch for forms built from another country's template (e.g. a UK right-to-work question on a job elsewhere): a wrong template answer can auto-reject an application.
5. **Target market only** (set in `profile.md`). Other countries are handled by the separate `multi-market-addon` skill.
6. **Quality over volume:** at most 3 tailored CVs a day and 10–15 applications a week. If 20 applications in a row produce no interview or phone screen, say so at the top of the next output and recommend changing CV, targeting or channel before sending more.
7. **Tracker writes go to the local tracker first** (`references/tracker.md`). An optional Notion database gets a short copy; never run Notion queries in a loop (workspace query allowances run out).
8. **Write plainly.** No corporate filler (results-driven, proven track record, team player, passionate about, leverage, dynamic, spearheaded, seamlessly, robust).

## Search mode

Load: `references/search.md`, `references/scoring.md`, `references/profile.md`, and the "Cannot claim" list in `references/facts.md`.

1. **Inbox first** (Inbox mode, quick version) so the tracker is current.
2. **Funnel line:** from the local tracker, count applications in the current search period, interviews or phone screens, and Applied rows older than 21 days with no reply. Print it as the first line of the output.
3. **Search** the sources in `references/search.md`, target market only, posted in the last 72 hours (14 days on the first run).
4. **Dedupe** against the local tracker (company + normalised title, and URL), regardless of status. Same role from several agencies: keep the employer's own listing.
5. **Check it's live** before any scoring work, with career-ops's zero-token checker:
   `node check-liveness.mjs --file urls.txt`
   Expired → record as Discarded with the reason. Uncertain → keep, flag "open not confirmed".
6. **Fetch the full job description** for each live role (employer page first) and save it to `jds/<company>-<role>.md`.
7. **Score** each with `references/scoring.md`: hard stops, fit score 0–10, evidence rating, posting-legitimacy flag.
8. **Record every screened role** in the tracker, skipped ones with the reason, so the next run doesn't screen them again.
9. **Shortlist** the top 3 fresh roles scoring 6+ (data roles first, at most 1 support-track role), plus up to 2 backups. Never stretch the 72-hour window to fill the list; a short list is fine.
10. **Output** (keep it short):

```
Funnel: <A> applied · <I> interviews/screens · <NR> no reply after 21 days
Searched <N> · duplicates <D> · expired <E> · skipped <S> · shortlisted <K>
Closing soon: <roles closing within 14 days, or omit>

1. <Role> – <Company> (<location>, <pattern>) · fit <x>/10 · evidence <High/Medium/Low> · posting <High/Caution/Suspicious>
   Why: <one line>   Gaps: <one line>   Risks: <permit / experience / form, or "none">
   Posted <date> · apply by <posted+72h or closing date> · <URL>
...
Older but strong: <up to 3 roles 6+ posted >72h ago, one line each, or omit>
Reply "tailor 1, 2" to build CVs.
```

## Tailor mode

Load: `references/cv-rules.md`, `references/facts.md`, `references/profile.md`, the saved JD.

1. Re-check the role is live (`node check-liveness.mjs <url>`). Closed → say so and stop for that role.
2. Build the CV exactly as `references/cv-rules.md` says: content, builder, page check, keyword sweep, keyword score with the honest-ceiling rule, traceability check, `cv_checks.py`, clean check.
3. Write a short cover letter (`references/outreach.md`, cover-letter section) unless the form has no place for one.
4. Find one person to contact for the role (`references/outreach.md`) and draft the message.
5. Save to `<OUTPUT_DIR>/<Company>-<Role>-<YYYY-MM-DD>/`: the CV (.docx and .pdf), cover letter, and `Job_Description.txt`. Never overwrite: add `-v2` if a name is taken. Never rename or delete existing folders.
6. Update the tracker row (status stays Evaluated; note "CV ready <date>", the CV path and the keyword score).
7. Output per role: verdict ("Ready to send" / "Fix first: …" / "Likely screened out by the form"), word count by section, bullets with numbers, keyword score (raw and honest ceiling), anything that needs the user, the contact draft, and the folder path.

## Apply mode

Load: `references/apply.md`, `references/profile.md`.

Follow it exactly. Fill the form with the saved CV and standard answers, stop before the final submit button, and show every answer, every uploaded file and every gap. Only the user's "submit" for that form allows clicking submit. Afterwards: `node set-status.mjs <row> Applied --note "<channel>, <date>"`, and draft the recruiter email if a published address exists (the user sends it).

## Inbox mode

Load: `references/outreach.md` (inbox section).

Search the mailbox for employer replies since the last check, match each to a tracker row, and propose the status change (Responded, Interview, Rejected, Offer). Apply status changes with `node set-status.mjs` after showing them; record outcomes with `node outcome.mjs <row> <outcome>`. Any assessment or interview deadline goes at the top of the output under "Act now". Draft feedback requests for rejections after an interview or assessment; the user sends them.

## Network mode

Load: `references/outreach.md`.

Aim for 5–10 messages a week, mostly to people at employers on the shortlist or the employer watchlist, plus any recruiter contacts listed in `profile.md`. Drafts only; the user sends them. Log contacts in `data/contacts.md`.

## Interview prep mode

Use career-ops's `interview-prep/story-bank.md` for stories; every figure must come from `references/facts.md`. Set the tracker row to Interview with `node set-status.mjs`.

## Calibrate mode (first run of each month, or on request)

1. `node calibrate.mjs`: do higher scores lead to more replies and interviews?
2. `node analyze-patterns.mjs --summary`: what do rejections have in common?
3. `node followup-cadence.mjs --overdue-only`: follow-ups due.
4. Report in plain words: interview rate by score band, the 3 strongest patterns, and at most 3 proposed changes to `references/scoring.md` or the targeting. **Never change the scoring rules without the user's OK.** With fewer than 20 recorded outcomes, say the sample is too small and report patterns only.

## If something fails

- A tool or site fails: retry once, then use the fallback in `references/search.md` and say so in the output. Never route around a blocked site or a safety check.
- Notion limit reached: carry on with the local tracker and write the Notion copy next run.
- Usage running low: finish the current role, save everything, and list what's left.
