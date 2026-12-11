# Architecture

## Pieces
- **Skills (this repo):** Markdown instructions that Claude Code loads on demand. `SKILL.md` holds the modes and global rules; each mode names the reference files it needs, so a run only loads what it uses.
- **MCP connectors:** Gmail (replies, job-alert emails), Indeed (job search), Apify (an employer career-site feed), Firecrawl (scraping employer pages and PDFs), and optionally Notion (watchlist pages and a read-only tracker copy).
- **career-ops (separate open-source project):** the local Markdown tracker plus Node scripts the agent calls: `check-liveness.mjs`, `merge-tracker.mjs`, `set-status.mjs`, `outcome.mjs`, `calibrate.mjs`, `analyze-patterns.mjs`, `followup-cadence.mjs`, `detect-reposts.mjs`, `closing-soon.mjs`.
- **Local scripts (this repo):** a deterministic CV builder and checks, so formatting and scoring don't depend on the model.

## Search run
```mermaid
sequenceDiagram
    participant U as User
    participant A as Agent
    participant M as MCP connectors
    participant C as career-ops scripts
    U->>A: run the search
    A->>M: Gmail: replies since last check
    A->>C: set-status (Responded / Rejected / Interview)
    A->>M: Apify feed, Indeed, job-alert emails, Firecrawl
    A->>A: dedupe against tracker
    A->>C: check-liveness on new URLs
    A->>M: fetch full job descriptions
    A->>A: score (hard stops, fit 0-10, evidence, posting flag)
    A->>C: merge-tracker (every screened role, incl. skips)
    A->>U: funnel line + shortlist (max 3)
```

## Tailor and apply
```mermaid
flowchart TD
    JD[Job description] --> K[Keyword list:<br/>claimable / not claimable]
    F[facts.md] --> W[Write CV spec JSON]
    K --> W
    W --> B[build_cv.js → .docx]
    B --> P{check_page.py<br/>one full page?}
    P -- SHORT / OVERFLOW --> W
    P -- FULL --> S[keyword_sweep.py<br/>missing ad phrases]
    S -->|supported by facts| W
    S --> KS[keyword_score.py<br/>raw + honest ceiling]
    KS --> TR[Traceability check<br/>every bullet vs facts.md]
    TR --> CC[cv_checks.py + check_clean.py]
    CC --> R[Report to user]
    R -->|apply 1| FORM[Fill form in browser]
    FORM --> GATE{User says<br/>submit?}
    GATE -- no --> STOP[Wait]
    GATE -- yes --> SUB[Submit + set-status Applied]
```

## Why these choices
- **Deterministic checks outside the model.** Page fill, keyword matching and PDF readability are checked by scripts, so a model run can't simply report them as passed.
- **Honest ceiling instead of a raw ATS target.** A raw target pushes towards keyword stuffing. The ceiling makes "every claimable keyword is present" the real goal.
- **Local tracker first.** Notion's shared query allowance ran out under heavy use, so the local Markdown tracker is the source of truth and Notion gets only a light copy.
- **Calibration.** Scores are only useful if they predict interviews, so the monthly calibrate mode checks this and proposes changes for the user to approve.
