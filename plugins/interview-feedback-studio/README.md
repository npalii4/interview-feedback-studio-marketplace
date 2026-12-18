# Interview Feedback Studio

A Claude plugin that turns interview **recordings or transcripts** into a structured, evidence-based analysis, then into **custom feedback** for whoever needs it.

## What's inside

| Component | What it does |
|---|---|
| `interview-analysis` skill | Transcript → speaker labels, timeline, question log with STAR/CARE checks, 1–4 competency scores with quoted evidence, delivery metrics, strengths, gaps, red flags, open questions. Fairness guardrails built in. |
| `feedback-writer` skill | Analysis → feedback customised by audience (candidate / hiring manager / ATS / mentee), outcome, tone, length, channel and language. Templates + quality checklist. |
| `/analyze-interview` | Run the analysis on a file. |
| `/interview-feedback` | Write feedback with your settings, e.g. `/interview-feedback candidate reject warm short`. |
| `/interview-debrief` | Full pipeline: analysis + HM debrief + ATS note + candidate email in one file. |
| `scripts/transcribe.py` | Local, private transcription (Whisper) of audio/video into a timestamped transcript. |

## Recording support

Transcription runs on your machine. One-time setup:

```bash
brew install ffmpeg
pip install faster-whisper
```

No setup? Export the transcript from Zoom / Meet / Teams / Otter / Fireflies and pass that instead.

## Customise

- Edit `skills/interview-analysis/references/rubric.md` for your own competencies, weights and score anchors.
- Edit `skills/feedback-writer/references/templates.md` for your house style, signature and email wording.

## Install

- **claude.ai / desktop:** upload the folder as a plugin (or ask Claude to save it to your account).
- **Claude Code:** `claude --plugin-dir ./interview-feedback-studio` or add it to a marketplace.
