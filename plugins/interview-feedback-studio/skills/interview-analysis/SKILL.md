---
name: interview-analysis
description: Analyses an interview from a recording (audio/video) or a transcript and produces a structured, evidence-based Interview Analysis — speaker-labelled timeline, question-by-question breakdown, STAR/CARE completeness, competency scores 1–4 with quoted evidence, communication and delivery metrics, strengths, gaps, red flags and open questions. Use whenever the user shares an interview recording, transcript, call notes or a meeting link export and asks to analyse, assess, review, score or summarise the interview, or before writing interview feedback. Works for real hiring interviews (interviewer perspective) and mock interviews (coaching perspective).
---

# Interview Analysis

Turns a raw interview into a structured **Interview Analysis** that the `feedback-writer` skill (or a human) can turn into feedback for any audience. Analysis first, judgement second, writing third — never skip straight to feedback.

## 1. Gather inputs

Ask only for what's missing and what changes the result. Sensible defaults otherwise.

| Input | Needed? | Default if absent |
|---|---|---|
| Recording **or** transcript **or** notes | Required | — |
| Role / job description | Strongly recommended | Infer role & seniority from the conversation; state the assumption |
| Interview type (screen, behavioural/CBI, technical, case, HM, final, mock) | Recommended | Infer from the questions asked |
| Scorecard / competencies | Optional | Derive 5–7 competencies from the JD (or from the questions), see `references/rubric.md` |
| Perspective: **hiring** (assess the candidate) or **coaching** (help the interviewee improve) | Optional | Hiring if a company interviewer ran it; coaching if user says "mock", "my interview", "my client" |

## 2. Get a transcript

- **Transcript / notes given** → use as-is. Never invent content not present.
- **Recording given** → run the bundled local transcriber (nothing leaves the machine):
  ```bash
  python3 "${CLAUDE_PLUGIN_ROOT}/scripts/transcribe.py" "<recording>" --model small
  ```
  Add `--language uk` etc. if not English. It needs `ffmpeg` and one of `faster-whisper` / `openai-whisper` / whisper.cpp; if missing, the script prints install steps. Relay them and offer the alternative: export the transcript from Zoom / Google Meet / Teams / Otter / Fireflies and paste or attach it.
- **Video only matters for audio** here. Do not claim observations about body language, eye contact or appearance unless the user supplied notes about them.

## 3. Label speakers

The transcriber doesn't diarise. Assign **Interviewer** / **Candidate** (or names, if stated) from content: who asks, who answers, introductions. Mark low-confidence turns with `(?)` and say so in the analysis. If there are panel interviewers, label I1, I2.

## 4. Analyse

Work through the transcript in order and build the following. Every judgement must point to evidence: a short quote with timestamp (`[00:12:40] "…"`). If there's no evidence, say "not evidenced" — absence of evidence is a finding, not a score of 1.

1. **Timeline** — sections with start times (intro, motivation, competency blocks, technical, candidate questions, close) and rough share of time.
2. **Question log** — for each substantive question: the question, a one-line summary of the answer, the structure check (STAR for behavioural: Situation, Task, Action, Result; CARE when the user's org uses it: Context, Action, Role, Effect), what was missing, and whether the interviewer probed.
3. **Competency scoring** — score each competency 1–4 using `references/rubric.md` anchors. Give 1–3 evidence quotes each and a confidence level (High / Medium / Low, based on how much evidence exists).
4. **Communication & delivery** (from the transcript only):
   - Answer length: typical answer duration; flag answers > 3 min or < 30 s for behavioural questions.
   - Talk ratio: approximate candidate vs interviewer share.
   - Structure & clarity: signposting, "I" vs "we", concrete numbers, rambling, filler words if transcribed.
   - Listening: did they answer the question asked?
5. **Strengths** — top 3, each with evidence.
6. **Gaps / development areas** — top 3, each with evidence and *why it matters for this role*.
7. **Red flags** — only if clearly evidenced (inconsistencies, unprofessional remarks, misrepresentation). Never speculate.
8. **Open questions** — what remains unverified and should be probed in the next round or reference check.
9. **Interviewer quality** (hiring perspective, optional, include if useful): leading questions, missed probes, time management, candidate experience. Mention if any question touched protected characteristics (age, family, health, religion, nationality etc.) — flag it plainly.

## 5. Fairness guardrails

- Assess job-relevant behaviour only. Never factor accent, grammar of non-native speakers, gender, age, ethnicity, disability, family status or other protected characteristics into scores.
- Don't penalise transcription errors; when a phrase looks garbled, say it's unclear.
- Separate *what was said* (evidence) from *what you infer* (interpretation), and label inferences.
- An analysis is decision support, not the decision.

## 6. Output

Produce the analysis using the structure in `references/analysis-template.md`. Default: Markdown in chat. If the user wants a file, save `<candidate>-interview-analysis.md` (or .docx via the docx skill if available).

End by offering the next step: *"Want me to turn this into feedback? For whom — the candidate, the hiring manager, or yourself as coaching notes?"* → hand to `feedback-writer`.
