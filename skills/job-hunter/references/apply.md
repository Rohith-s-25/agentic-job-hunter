# Apply mode

## The gate
Never click a final submit button without the user's explicit "submit" for that specific form, even after an earlier "apply". Before asking, show:
- every field and the answer filled in,
- every file uploaded (name and version),
- every gap: missing documents, questions left blank, answers you're unsure of.
Then stop and wait.

## Never
- Pay a fee, enter a password, or type ID, bank or card numbers. Leave sign-ins, CAPTCHAs and one-time codes to the user.
- Accept terms or consent boxes without saying what they say. Data-processing consent boxes: list them in the gaps for the user's OK.
- Answer right-to-work, sponsorship or diversity questions without asking first, even when a standard answer exists in `profile.md` (except questions the user has marked "standing" there).
- Answer for a country the job isn't in (another country's template form: say so and ask).
- Apply to the same role twice, or through two agencies.

## How
1. Re-check the role is live: `node check-liveness.mjs <url>`.
2. Prefer the employer's own site over quick-apply buttons on job boards (those draw hundreds of applicants). Use quick-apply only if it's the only route.
3. Use the browser tools in Claude Code. Upload the PDF from the role's output folder unless the form asks for .docx. After a CV upload, re-check fields the parser filled (parsers often split multi-word surnames wrongly).
4. Fill from the standard answers in `profile.md` and the tailored CV. Anything not covered → leave blank and list it as a gap.
5. Show the gate summary. On "submit": submit, screenshot the confirmation, then `node set-status.mjs <row> Applied --note "<channel>, <date>, ref <number>"`.
6. Draft the recruiter email (`outreach.md`) if a published address exists.

## Standard answers
Kept in `profile.md` (never committed). Each answer is marked **standing** (fill without asking) or **ask** (confirm every time). Right-to-work, sponsorship, salary and diversity questions default to **ask**.
