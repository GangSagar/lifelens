---
name: lifelens-ai-prompter
description: Guidelines for constructing daily metrics aggregate JSON payloads, prompting AI models, anti-hallucination guardrails, PII filtering, and validating executive coach summary markdown layouts.
---

# LifeLens AI Prompter Skill

This skill defines the operational standards and technical contracts for the LifeLens AI Engine (`backend/apps/ai_engine/`).

## Core Principles

1. **Aggregates Only**: Never pass raw event records or individual window titles directly to remote LLMs. Summarize data into daily/weekly metric JSON payloads first.
2. **Structured Inputs**: Standardize payload format before calling providers (`backend/apps/ai_engine/providers/`).
3. **Privacy First & PII Scrubbing**: Strip email addresses, local paths, query params, and sensitive credentials from application titles prior to API transmission.

## Input Metrics Data Schema (JSON)

Before calling an LLM adapter, construct a structured JSON object:

```json
{
  "date": "2026-07-05",
  "timezone": "UTC+5:30",
  "metrics": {
    "total_screen_time_seconds": 27000,
    "idle_time_seconds": 3600,
    "focus_score": 82
  },
  "top_categories": [
    {"category": "Coding", "seconds": 15300},
    {"category": "Communication", "seconds": 5400},
    {"category": "Entertainment", "seconds": 2700}
  ],
  "top_apps": [
    {"app": "Code", "seconds": 15300, "titles_sampled": ["LLD.md", "services.py"]},
    {"app": "chrome", "seconds": 7200, "titles_sampled": ["Google Search", "docs.nextjs.org"]},
    {"app": "Slack", "seconds": 3600, "titles_sampled": ["General Channel"]}
  ],
  "context_switches_count": 42
}
```

## System Constraints & Output Markdown Schema

### System Prompt Constraints
* Speak directly to the user (e.g., "You spent...", "Your focus was...").
* Focus on actionable recommendations.
* Keep the summary under 150 words.
* Never cite apps or titles not present in the input JSON payload.

### Required Output Format
```markdown
### Today's Focus Overview
- **Key Insight**: [Single sentence summarizing the day]
- **Focus Distribution**: [Brief breakdown of categories]

### Recommendations
1. [Actionable suggestion 1]
2. [Actionable suggestion 2]
```

## Offline / Zero-Activity Fallback
If focus score calculation yields `0` or no events are logged, return strictly:
`"No activity recorded today."`
Do not call remote LLMs for zero-activity periods.
