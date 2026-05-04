---
name: ppt-automation
description: Use when creating, editing, or validating PowerPoint decks from a structured brief, source notes, or a requested presentation workflow, especially when the goal is to turn a repeatable PPT process into an automation pilot or Codex skill.
---

# PPT Automation

Use this skill when the task involves generating or improving a PowerPoint deck from a structured brief, source notes, or repeatable presentation workflow.

## Workflow

1. Identify the deck goal, audience, tone, slide count, and required messages.
2. Convert the request into a concise slide outline before creating the deck.
3. Generate the `.pptx` using the local project workflow when available.
4. Validate the output before reporting completion:
   - expected slide count
   - non-empty slide titles
   - required messages represented
   - no obvious placeholder text left unintentionally
5. Record any assumptions, missing inputs, and follow-up improvements.

## Local Pilot

When this skill is used inside this repository, prefer:

```powershell
uv run automation-lab pilots ppt run --input examples/ppt_brief.yaml
```

Validate the skill folder with:

```powershell
uv run automation-lab skills validate skills/ppt-automation
```

## Quality Reference

Read `references/ppt_quality.md` when judging deck quality, expanding validation rules, or turning a successful pilot into a stronger reusable skill.

