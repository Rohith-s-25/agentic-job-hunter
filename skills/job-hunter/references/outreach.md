# Outreach: inbox, networking, cover letters, recruiter emails

Everything here is a draft. The user sends it unless they say "send" for that exact message.

## Inbox check
1. Mailbox search since the last check (stored in `data/run-log.md`; first run: 14 days): replies from employers, ATS systems (Workday, Greenhouse, iCIMS, SmartRecruiters, Workable, Ashby, Lever and similar) and agencies. Skip job alerts and newsletters.
2. Match each reply to a tracker row (company, role, reference number). Unmatched replies go under "Needs you".
3. Classify: Interview / phone screen / assessment → **Act now** with the deadline; Rejection; Responded (acknowledgement or "still in process"); Offer.
4. Show the proposed status changes, then apply them: `node set-status.mjs <row> <Status> --note "<what the email said, date>"`. Record outcomes with `node outcome.mjs <row> <rejected|interview_progress|offer_received|no_response>`.
5. **Feedback requests:** after a rejection that followed an assessment or interview, draft a two-sentence request for feedback. Skip no-reply addresses.
6. **No reply after 21 days:** add to "Follow-ups due" (`node followup-cadence.mjs --overdue-only`); draft one short follow-up only if a named person or published email exists.

## Networking (5–10 messages a week)
**Who, in order:**
1. People at employers on this week's shortlist: a data/BI/analytics team member or the hiring manager (from the job ad, the company page or the team page). Never guess an email address.
2. Recruiter contacts listed in `profile.md`: send roles you want them to represent you for, and ask for honest CV feedback.
3. University alumni working as data analysts near the home area.
4. Colleagues at the current employer in reporting, workforce management or data teams (internal move).

**Message rules:** under 300 characters for LinkedIn connection notes; under 120 words for messages. One specific, true reason for reaching out, one concrete fact about the candidate, one small ask (a 15-minute chat, or whether the team is hiring juniors). No flattery, no attachments in the first message.

**Log:** append each contact to `data/contacts.md`: date, name, role, company, channel, status (sent / replied / chat / follow-up due 7 days later). Never commit this file.

## Cover letter (per tailored role, unless the form has no field)
- 180–250 words, A4 .docx built with the same builder (a single section with `text` paragraphs) or plain text for a form field.
- Paragraph 1: the role, and one specific true reason for this employer/team.
- Paragraph 2: two pieces of evidence from `facts.md` matched to the JD's top needs.
- Paragraph 3: right to work (from `profile.md`), relocation if relevant, a plain close.
- Sound like a real person; don't restate the JD. Never claim anything not in `facts.md`.

## Recruiter email after applying
Only when the job ad or the employer's site publishes a named recruiter's email. Three to five sentences: applied for <role> today, one line of evidence, right-to-work line, thanks. Draft only.
