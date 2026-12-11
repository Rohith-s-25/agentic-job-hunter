# Agentic Job Hunter

Two [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) skills that run an entry-level data analyst job search from start to finish. The agent searches job boards through MCP connectors, checks each posting is still live, scores roles against an honest rubric, and tailors one-page CVs from a single facts file. It drafts all outreach and tracks everything in a local tracker. **It never submits an application or sends a message without the user's explicit approval.**

It's a personal project, built to automate my own job search, and it runs on top of the open-source [career-ops](https://github.com/career-ops-hq/career-ops) framework (MIT), which supplies the tracker and the liveness, follow-up and calibration scripts.

| Skill | What it does |
|---|---|
| [`skills/job-hunter`](skills/job-hunter/SKILL.md) | Main pipeline for one target country: search → liveness check → score → shortlist → tailor CV → apply (gated) → inbox → networking → monthly calibration |
| [`skills/multi-market-addon`](skills/multi-market-addon/SKILL.md) | Small backup search in other countries. It reuses everything above and adds only country rules: visa-sponsor registers, pay floors, CV style and header lines |

## How it works

```mermaid
flowchart LR
    U([User]) -->|"run the search"| A[Claude Code agent<br/>job-hunter skill]
    subgraph MCP connectors
      G[Gmail]:::c
      I[Indeed]:::c
      AP[Apify<br/>career-site feed]:::c
      F[Firecrawl]:::c
      N[Notion]:::c
    end
    A --> G & I & AP & F & N
    A --> L[career-ops scripts<br/>liveness · tracker · calibrate]
    A --> S[Python / Node scripts<br/>CV builder · page check · keyword sweep]
    A --> T[(Local tracker)]
    A -->|shortlist, CVs, drafts| U
    U -->|"submit" / "send"| A
    classDef c fill:#eef,stroke:#88a
```

More detail: [docs/architecture.md](docs/architecture.md).

### Modes
- **Search:** inbox check → job boards and career-site feeds → dedupe → liveness check → score (fit 0–10, evidence rating, posting-legitimacy flag) → shortlist of at most 3.
- **Tailor:** one-page CV built from `facts.md` → page-fill check → keyword sweep against the ad's exact phrases → keyword score with an honest ceiling → traceability check → ATS and hygiene checks → cover letter and contact draft.
- **Apply:** fills the form in the browser, then stops and shows every answer, file and gap. It submits only after the user says "submit" for that form.
- **Inbox / Network / Interview prep:** status updates from email replies, 5–10 drafted networking messages a week, interview stories from the facts file.
- **Calibrate:** monthly check of whether higher scores actually lead to interviews. It proposes rule changes but never applies them without approval.

## Design principles
1. **One source of truth.** Every CV line must trace to `facts.md`. Targets (ATS score, word count, page fill) never justify an invented line.
2. **Honest keyword target.** The score reports both the raw match and the "honest ceiling" (matched ÷ keywords the candidate can truthfully claim). Keywords the candidate can't claim are listed as gaps, never stuffed in.
3. **Human in the loop.** No submit, send, post, payment or password without the user's explicit go-ahead for that exact item.
4. **Quality over volume.** Caps of 3 tailored CVs a day and 10–15 applications a week. If 20 applications in a row produce no interview, the agent says so and recommends changing the CV, targeting or channel.
5. **Cheap and robust.** Reference files load per mode to keep runs small. Paid APIs have budgets. A site that blocks the agent is dropped for the day, never worked around.

## Repository layout
```
skills/
  job-hunter/
    SKILL.md                    # modes and global rules
    references/                 # search, scoring, CV rules, apply gate, outreach, tracker
      facts.example.md          # fictional example: copy to facts.md (git-ignored)
      profile.example.md        # settings + standard answers: copy to profile.md (git-ignored)
    scripts/
      build_cv.js               # JSON spec -> ATS-safe one-page A4 .docx (docx library)
      check_page.py             # .docx -> PDF via LibreOffice; FULL / SHORT / OVERFLOW
      keyword_sweep.py          # job-ad phrases missing from the CV, most repeated first
      keyword_score.py          # raw keyword score + honest ceiling
      cv_checks.py              # PDF-parser readability, section order, dates, copied phrases
      check_clean.py            # read-only: hidden characters and file metadata
      setup.ps1                 # one-time Windows setup
  multi-market-addon/
    SKILL.md
    references/                 # country rules, CV styles, markets-profile.example.md
examples/                       # fictional CV spec and keyword file
docs/architecture.md
```

## Setup
1. Install [Claude Code](https://docs.claude.com/en/docs/claude-code/overview), Node.js, Python 3 and LibreOffice.
2. Clone and set up [career-ops](https://github.com/career-ops-hq/career-ops).
3. Copy `skills/job-hunter` (and optionally `skills/multi-market-addon`) into your Claude Code skills folder (`~/.claude/skills/`).
4. Run the setup script once (Windows): `powershell -ExecutionPolicy Bypass -File <skills>\job-hunter\scripts\setup.ps1`. On macOS/Linux: `npm install` in `scripts/`, then `pip install python-docx pdfplumber pypdf`.
5. Copy `facts.example.md` → `facts.md` and `profile.example.md` → `profile.md`, and fill them in with your own true details.
6. Start Claude Code in your career-ops folder, sign in to the connectors with `/mcp`, then type `/job-hunter run the search`.

## Try the scripts without the agent
```bash
cd skills/job-hunter/scripts && npm install
node build_cv.js ../../../examples/cv-spec.example.json example.docx
python check_page.py example.docx            # writes example.pdf, prints FULL / SHORT / OVERFLOW
python keyword_score.py example.pdf ../../../examples/keywords.example.json
```
(The example CV is deliberately short, so the page check will say SHORT.)

## Privacy
Personal data never belongs in this repo. `facts.md`, `profile.md`, `markets-profile.md`, the tracker, contacts, job descriptions and generated CVs are all in `.gitignore`. The example files use a fictional person.

## Licence
MIT. career-ops is a separate project under its own MIT licence.
