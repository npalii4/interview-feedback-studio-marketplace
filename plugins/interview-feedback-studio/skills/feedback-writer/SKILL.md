---
name: feedback-writer
description: Writes custom interview feedback from an interview analysis, transcript, recording or interviewer notes, tailored to the audience (candidate, hiring manager / hiring committee, recruiter/ATS note, or mentee coaching), the outcome (advance, reject, offer, hold), tone, length, channel (email, Slack, ATS, doc) and language. Use whenever the user asks to write, draft or customise interview feedback, a rejection or next-round email with feedback, a debrief or scorecard summary for the hiring manager, an ATS note, or coaching feedback after a mock interview.
---

# Feedback Writer

Turns evidence about an interview into feedback someone can act on. One analysis can produce several pieces of feedback for different readers; each must be written for **its** reader.

## 1. Make sure there's evidence

- If there's an Interview Analysis in the conversation, use it.
- If there's only a recording or transcript, run the `interview-analysis` skill first (briefly, internally if the user just wants the feedback), then write.
- If there are only interviewer notes, write from the notes and don't invent quotes or scores the notes don't support.

## 2. Customise: settle the brief

Ask in one short message only about what's unknown and matters; otherwise use defaults and state them in one line at the top of the draft.

| Setting | Options | Default |
|---|---|---|
| **Audience** | Candidate · Hiring manager / panel · Recruiter / ATS note · Mentee (coaching) | Infer from request |
| **Outcome** | Advance · Reject · Offer · On hold · N/A (coaching) | Required for candidate feedback; ask if unknown |
| **Tone** | Warm · Neutral-professional · Direct | Warm for candidate/mentee, direct for HM |
| **Length** | Short (≤120 words) · Standard · Detailed | Standard |
| **Channel / format** | Email · Slack/Teams message · ATS field (plain text) · Doc (Markdown/.docx) | Email for candidate, doc for HM |
| **Language** | Any | Language of the request |
| **Voice** | Sender name, company, signature, house style, words to avoid | Ask once if writing as the user |
| **Detail level for rejections** | Headline only · 1–2 specific points · Full | 1–2 specific points |

If the user has a house template or past examples, mirror their structure and voice exactly.

## 3. Write for the audience

Load the matching template from `references/templates.md`, then apply these principles.

### Universal rules
- **Specific over generic.** Every point names an observable behaviour from the interview ("When you described the migration, you explained the rollback plan in detail"), not a trait ("you're detail-oriented").
- **Evidence-backed.** Each point traces to the analysis. Never fabricate examples, quotes, scores or timelines.
- **Balanced and honest.** Lead with genuine strengths; give development areas as behaviours + impact + what better looks like (SBI: Situation, Behaviour, Impact → suggestion).
- **Proportionate.** 2–3 strengths, 1–3 development points. More dilutes.
- **Clear outcome and next step.**

### Candidate feedback (external)
- Legal/fairness safety: feedback must be job-related and consistent with the scorecard. Never mention or allude to age, gender, family, health, disability, nationality, religion, accent, appearance or any protected characteristic. Avoid "culture fit": say which job-relevant behaviour was missing.
- Don't share internal scores, other candidates, panel disagreements, salary-band reasoning or comparative ranking.
- Rejection: thank sincerely → clear decision in the first 2–3 sentences → 1–2 specific, constructive points → genuine encouragement (only if true) → door open if appropriate. No false hope ("we'll keep you in mind" only if a talent pool really exists).
- Advance: clear next step, what the next round assesses, how to prepare, logistics placeholders `[date]`, `[interviewer]`.
- Offer: warm, specific reasons they stood out; don't restate terms you haven't been given.

### Hiring manager / panel (internal)
- Lead with the **recommendation** (Strong yes / Yes / Lean no / No) and one-sentence rationale.
- Then competency table with scores + one evidence line each, risks/open questions, and suggested focus for the next round or references.
- Direct, scannable, no padding. Evidence-based language; flag where confidence is low.

### Recruiter / ATS note
- Plain text, no Markdown, ≤ 600 characters unless asked. Recommendation · 2 strengths · 1–2 concerns · next step. Factual, defensible: assume the candidate could request it (GDPR subject access).

### Mentee / coaching feedback
- Encouraging, candid, practical. For each weak answer: what happened → why it hurt → a **rewritten stronger answer using only the mentee's real facts** (mark any gaps as `[add metric]`) → one drill to practise.
- Close with a top-3 priority list before the next interview.

## 4. Quality check before presenting

Run through `references/quality-checklist.md`. Fix issues silently; mention only assumptions the user must confirm (e.g., outcome, sender name).

## 5. Deliver

- Present the draft ready to paste, with placeholders in `[brackets]`.
- Offer 1–2 targeted variants only if useful (e.g., "shorter version" or "more direct tone").
- If the user wants it sent, saved to Gmail drafts, Notion or Google Docs and the connector is available, create a **draft** only and confirm before anything is sent.
