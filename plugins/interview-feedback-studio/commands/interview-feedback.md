---
description: Write custom interview feedback (candidate, hiring manager, ATS note or mentee coaching) from an analysis, transcript, recording or notes
argument-hint: "[audience] [outcome] [tone/length/channel] [source file]"
---

Use the `feedback-writer` skill. Brief from the user: $ARGUMENTS

If there's no Interview Analysis in this conversation yet, run the `interview-analysis` skill on the provided source first. Settle any missing setting that matters (audience, outcome) in one short question; default the rest and state the defaults at the top of the draft.
