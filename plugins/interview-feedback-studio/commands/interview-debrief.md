---
description: One-shot pipeline from recording or transcript to analysis plus every feedback version you need
argument-hint: <recording-or-transcript-path> [role] [outcome]
---

Run the full pipeline on: $ARGUMENTS

1. `interview-analysis` → produce the Interview Analysis.
2. `feedback-writer` → produce, in separate sections:
   - Hiring-manager debrief (template C)
   - ATS note (template D)
   - Candidate email matching the outcome (template A or B). If the outcome isn't given, ask before writing this one.
   For a mock interview, produce only the mentee coaching feedback (template E).
3. Save everything to `<candidate>-interview-debrief.md` in the current folder and show the path.
