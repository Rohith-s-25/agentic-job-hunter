# Tracker

## Main tracker: local, in career-ops
`<CAREER_OPS_DIR>/data/applications.md`. career-ops's scripts read and write it, so it powers liveness checks, follow-ups, pattern analysis and calibration. It is personal data: never commit it.

- **Add rows:** write one headed TSV per role into `batch/tracker-additions/` with a header row `num	date	company	via	role	score	status	pdf	report	notes` (tab-separated; `via` = agency name or `—` for direct; leave `num` empty for a new row), then run `node merge-tracker.mjs`. It dedupes by company, fuzzy role and report number.
- **Change status:** `node set-status.mjs <row|company> <Status> --note "..."` (never hand-edit the table).
- **Outcomes:** `node outcome.mjs <row> <outcome>` (rejected, interview_progress, offer_received, no_response, …). These feed `calibrate.mjs`.
- **Health check:** `node verify-pipeline.mjs` after bulk changes.
- **Statuses:** Evaluated (screened, not applied), Applied, Responded, Interview, Offer, Rejected, Discarded (closed, withdrawn or dropped), SKIP (screened out). Skipped rows keep their reason in notes, so they're never screened again.
- **Notes format:** `fit 7/10 · evidence Medium · posting Caution · <flags> · closes YYYY-MM-DD · CV <folder>`. Writing "closes YYYY-MM-DD" lets `node closing-soon.mjs` find deadlines.
- **Agency rows:** company "?" with the agency in the Via column; note "employer hidden – sponsorship unlikely".

## Optional Notion copy (for a phone view)
- Write only rows at Applied or later, and status changes to them. Don't copy Evaluated or SKIP rows.
- Use page create/update calls. Don't run database queries to check for duplicates (shared query allowances run out). Keep each copied row's Notion page URL in the local tracker notes (`notion:<url>`) and update that page directly.
- If Notion is unavailable or limited, carry on and sync next run. Never block the search on Notion.
