# Scoring

Four outputs per role: hard-stop check, fit score (0–10), evidence rating, posting flag. Scores are judged against the full job description, never the title alone. Thresholds such as pay floors come from `profile.md`.

## 1. Hard stops (any one → Skip, with the reason)
- Asks for more than 2 years of professional analyst experience as a requirement (support roles: more than 3 years of IT support/service desk).
- Requires current student enrolment.
- Requires a language the candidate doesn't speak (see `profile.md`).
- Requires a certification, licence or clearance the candidate doesn't have.
- The core of the role is a skill on the "Cannot claim" list in `facts.md`.
- Closing date has passed, or `check-liveness.mjs` says expired.
- Title or core is outside the target families (e.g. Data Engineer, Data Scientist outside a graduate programme, Architect, ML Engineer, Actuarial, QA/test, software developer, sales, research assistant/PhD).
- Off-target family: anything outside Track A or Track B below.

## 2. Role families
- **Track A, data (priority):** Data Analyst, BI / Reporting / MI Analyst, Insights / Customer Insights / CX Analyst, Data Quality or Data Operations Analyst, workforce management / planning / real-time analyst, analytics graduate programmes (data, analytics or technology stream only).
- **Track B, support/ops analyst (backup, at most 1 per shortlist):** Technical Support Analyst, Application Support Analyst, Service Desk Analyst, IT Support Analyst, Operations Analyst in support/service operations, junior Business Systems / Technical / Implementation Analyst.

## 3. Fit score (0–10)
Add:
- +3 core tools the candidate can defend (from `facts.md`) named in the JD; +2 if the JD only says "data analysis tools" or "advanced Excel" or names no tools.
- +2 domain where the candidate has real evidence (domains listed in `profile.md`).
- +2 explicitly entry-level/graduate, or no years stated, or ≤2 years asked.
- +1 known work-permit sponsor (if the candidate needs one): large multinational, bank, Big 4, consultancy, big graduate programme, or on the employer watchlist / official permit statistics.
- +1 data analyst job in title or substance.
- +1 reachable without relocation (home area in `profile.md`). Relocation is fine; this is a tiebreak.

Subtract:
- −2 for each must-have the candidate can't evidence from `facts.md` (cap −6). "Preferred/desirable" items are not must-haves.
- −2 Track B role with no data, reporting or SQL element (pure helpdesk), unless its core matches the candidate's support facts.
- −1 stated pay below the work-permit minimum in `profile.md` (if the candidate will need a permit). Keep the role, flag "below permit threshold".
- −1 a graduate programme that runs past the candidate's current right-to-work end date, unless the employer counts as a sponsor (below).
- **Sponsor test:** an employer counts as a sponsor if the listing says it sponsors work permits, **or** the official published permit statistics show a meaningful number of permits issued to it in the latest year available. Note the figure and year in the tracker. A listing that says it won't sponsor overrides the statistics.
- −1 a skill from the "Cannot claim" list is a main (not core) requirement.
- −0.5 agency listing with the employer hidden (flag "employer hidden – sponsorship unlikely").
- −0.5 requires domain experience the candidate lacks, when stated as required.

Note but don't score: pay at or above any higher permit tier in `profile.md` → flag it. Closing date within 10 days → priority, not fit.

Write one honest line explaining the score. A role that is mostly pipeline engineering is a weak fit even when titled "analyst".

## 4. Flags that can make the verdict "Likely screened out by the form"
- Listing says candidates "must have the right to work for the full duration" or "no sponsorship now or in the future".
- Hard minimum years the candidate doesn't meet.
- A required licence or language the candidate doesn't have.
Copy the exact wording into the tracker notes. Suggest the honest route that still has a chance: a named recruiter, a referral, or the employer's own site where a person reads a comment box.

## 5. Evidence rating (idea from career-ops)
For each of: CV match, role family fit, pay, permit/sponsor status, red flags, mark the evidence **supported** (traced to the JD text or `facts.md`), **partial** (some of it inferred) or **unknown**.
- **High:** all supported.
- **Medium:** any partial or unknown, nothing decisive missing.
- **Low:** JD incomplete or unreadable, an unresolved work-permit contradiction, or two or more unknown.
Name up to 3 checks that could change the decision (e.g. "ask the recruiter: permanent or fixed-term?").

## 6. Posting flag (idea from career-ops; doesn't change the score)
- **High confidence:** posted under 30 days ago, apply button live, specific JD.
- **Caution:** 30–60 days old, re-advertised, vague JD, or 100+ applicants shown.
- **Suspicious:** 60+ days old, reposted 2+ times in 90 days (`node detect-reposts.mjs`), contradictory requirements, or the employer's own site doesn't list it.
Always give the legitimate explanation too; never accuse.

## 7. Priority order for the shortlist
1. Track A before Track B at any score.
2. Higher fit score.
3. Fresher posting (72-hour rule: only roles posted within 72 hours are tailored; exceptions: graduate programmes with a future closing date, and roles the user names).
4. Sooner closing date.

## 8. Tracker score column
career-ops scripts read a 1–5 score. Write `fit/2` rounded to one decimal (fit 7 → 3.5) in the score column, and "fit 7/10 · evidence Medium · posting Caution" in the notes.
