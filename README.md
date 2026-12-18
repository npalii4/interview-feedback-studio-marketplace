# Interview Feedback Studio: plugin marketplace

A Claude Code plugin marketplace with **Interview Feedback Studio**. The plugin turns interview recordings or transcripts into a scored, evidence-based analysis, then writes custom feedback for candidates, hiring managers, ATS notes or mentees.

## Install (Claude Code)

```
/plugin marketplace add <your-github-user>/interview-feedback-studio-marketplace
/plugin install interview-feedback-studio@interview-feedback-studio-marketplace
```

## Update

Bump `version` in `plugins/interview-feedback-studio/.claude-plugin/plugin.json` (and in `.claude-plugin/marketplace.json`), push, then in Claude Code:

```
/plugin marketplace update interview-feedback-studio-marketplace
```

## Contents

See [plugins/interview-feedback-studio/README.md](plugins/interview-feedback-studio/README.md).
