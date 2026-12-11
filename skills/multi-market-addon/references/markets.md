# Markets: rules, sources and filters

Official visa and pay rules change every year. The figures and schemes below are a starting point only: **re-check each one on the official page named under each country before relying on it.** Personal pay floors and market order live in `markets-profile.md`.

## Filters for every market where the candidate needs sponsorship
- **Skip** if the ad says applicants must already have the right to work there, be a citizen or resident, "no sponsorship", or "local candidates only".
- **Ad states visa sponsorship or relocation support** → +1 fit, "Sponsorship stated" in the reason.
- **Says nothing, and the employer isn't a known sponsor in that country** → flag "Sponsorship not stated"; only shortlist at 7+.
- The home market's "+1 location" point never applies abroad. "+1 known permit sponsor" means a known sponsor **in that country**.

## Germany
- **Visa:** EU Blue Card (a lower salary threshold applies to recent graduates). Ad states less than the current threshold → Skip "Below Blue Card minimum". Check yearly: make-it-in-germany.com, EU Blue Card page.
- **Language:** skip any ad written in German or listing German at any level as a requirement.
- **Sources:** Indeed Germany (`country_code` DE); LinkedIn via job-alert emails and web search (Berlin, Munich, Hamburg); careers pages of large English-speaking employers.

## Netherlands
- **Visa:** highly skilled migrant. The employer must be on the **IND public register of recognised sponsors** (ind.nl). Not on it → Skip "Not an IND recognised sponsor".
- **Pay:** must meet the current highly-skilled-migrant salary criterion for the candidate's age band (ind.nl). Not stated → flag "Pay not stated – must reach the HSM minimum".
- **Language:** English-language roles only.
- **Sources:** Indeed Netherlands (`country_code` NL); LinkedIn via alerts and web search (Amsterdam, Rotterdam, Utrecht, Eindhoven); careers pages of large recognised sponsors.

## UK
- **Visa:** Skilled Worker. The employer must be on gov.uk's **Register of worker and temporary worker licensed sponsors**. Not on it → Skip "Not a UK licensed sponsor".
- **Pay:** must meet the Skilled Worker salary rules (general threshold or new-entrant rate, whichever applies; check gov.uk yearly).
- **Sources:** Indeed UK (`country_code` GB), LinkedIn via alerts and web search, graduate schemes at licensed sponsors.

## UAE
- **Visa:** employers sponsor the work visa as standard.
- **Pay floor:** from `markets-profile.md`. Ad states less → Skip "Below pay floor".
- **Skip:** any ad asking the candidate to pay for a visa, placement, training or "processing" ("Fee requested – likely scam"); ads for nationals or residents only, or "must be in UAE".
- **Sources:** Indeed UAE (`country_code` AE), Bayt, GulfTalent, Naukrigulf, LinkedIn via alerts and web search.

## Qatar
- **Visa:** employers sponsor the work (residence) visa as standard.
- **Pay floor:** from `markets-profile.md`.
- **Skip:** fee requests (likely scam); roles reserved for nationals; "must be in Qatar" / "local hire only".
- **Sources:** Indeed Qatar (`country_code` QA), Bayt, GulfTalent, Naukrigulf, LinkedIn via alerts and web search; careers pages of large employers with data teams.

## India
- **Visa:** none needed for citizens; everyone else needs an employment visa (check the official rules).
- **Pay floor and preferred cities:** from `markets-profile.md`. After fit, rank by pay.
- **Interviews:** an ad requiring an in-person final round → flag it and let the user decide.
- **Sources:** Indeed India (`country_code` IN); company careers pages; LinkedIn via alerts and web search.
- **Naukri:** never fetch naukri.com pages (it refuses automated fetches). Use Naukri job-alert emails and web-search snippets, then read the full JD on the employer's site. A role found only on Naukri: flag "JD not read – Naukri only", don't score.
- **Watch for:** small staffing firms with template text, fee requests or conflicting experience claims. Never share ID documents before a real interview.

## Tracker
Write `market:<country>` at the start of the notes for every abroad row. Rows without it count as the home market.
