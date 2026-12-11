# Search (target market only)

Prefer roles posted in the last 72 hours (14 days on the first run or after a gap of 3+ days). In Claude Code, MCP connectors (Apify, Firecrawl, Indeed, Gmail, Notion) must be signed in once with `/mcp`. If one isn't available, skip it and say "<source> unavailable" in the output.

The target country, locations and title list come from `profile.md`.

## Sources, in this order

1. **Employer career-site feed (Apify), run first.** Actor `fantastic-jobs/career-site-job-listing-api`, then `get-dataset-items` with fields title, organization, cities_derived, date_posted, url, description_text, ai_experience_level, salary.
   - Call A: `timeRange` "24h" ("7d" on the first run or after a gap), `locationSearch` [<target country>], `titleSearch` [the title list from `profile.md`], `limit` 30, `maxTotalChargeUsd` 0.4.
   - Call B (graduate programmes): same location settings, `titleSearch` ["Graduate:*"], `aiTaxonomiesFilter` ["Data & Analytics", "Technology", "Software"], `limit` 10, `maxTotalChargeUsd` 0.1. Never search bare "Graduate" without the taxonomy filter.
   - Budget: keep a running total of spend in `data/run-log.md` and stop at the monthly cap in `profile.md`, then use the other sources.
   - Use `date_posted` for freshness, never `date_created` (re-indexed old ads appear).
2. **Employer watchlist** (an optional Notion page, read with a page fetch, not a database query): 30–40 employers known to sponsor work permits. Check the ones not covered by the feed with Firecrawl `firecrawl_scrape` (markdown, onlyMainContent, waitFor 3000). Keep to a daily Firecrawl credit budget.
3. **Graduate programme calendar** (an optional Notion page): list any data/analytics/technology programme open and closing within 14 days under "Closing soon".

If a watchlist or calendar page is configured, read it on every run. If it can't be read, say "<page> unavailable" at the top of the output; never drop it silently.

4. **LinkedIn job-alert emails** (Gmail): `from:jobalerts-noreply@linkedin.com newer_than:2d` (`newer_than:4d` on Mondays). Read titles and companies from the previews; open a thread only for plausible fits. Find the same role on the employer's site or Indeed for the full JD and the better apply link. Never fetch linkedin.com pages with WebFetch, curl or Firecrawl (blocked by robots.txt).
5. **Indeed connector** (`search_jobs`, location = target country): `graduate data analyst`, `junior data analyst`, `entry level data analyst`, `junior BI analyst`, `reporting analyst`, `MI analyst`, `workforce management analyst`, `data quality analyst`; backup track: `technical support analyst`, `application support analyst SQL`, `service desk analyst`. Indeed results are noisy and often old: read titles yourself and drop anything posted 45+ days ago without a future closing date.
6. **Web search** for national job boards and company graduate pages the others miss (e.g. `site:<national job board> data analyst`).

## Rules
- **Collect per listing:** title, company (or "Agency: <name>, client hidden"), location, work pattern, posting date, closing date, URL (employer's own page when possible), source, track.
- **Freshness:** use the employer page's date first. Older than 14 days → note "Older listing – lower odds". Same ad elsewhere with an earlier date → note "re-advertised".
- **Blocked sites:** a 429, CAPTCHA, bot check or 3 refused fetches in a row → stop using that site for the day. Write "Blocked: <site> <time>" in `data/run-log.md`. No workarounds.
- **Agency duplicates:** the same role from several agencies is one role; keep the employer's own listing if found, otherwise the first agency. Never apply to the same role through two agencies.
- **Internal moves:** if `profile.md` names a current employer, check its careers page weekly for data or reporting roles (an internal move is a strong route).

## Run log
Append one block per run to `data/run-log.md`: date, sources used, counts, Apify and Firecrawl spend, blocked sites. Keep the newest 30 days; summarise older months in one line each.
