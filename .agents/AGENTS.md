# AI Prompter Rules: LifeLens

## Table of Contents

1. [AI Integration Philosophy](#1-ai-integration-philosophy)
2. [Input Metrics Data Schema (JSON)](#2-input-metrics-data-schema-json)
3. [System Prompts &amp; Context Rules](#3-system-prompts--context-rules)
4. [Output Summary Schema (Markdown)](#4-output-summary-schema-markdown)
5. [Anti-Hallucination &amp; Privacy Guardrails](#5-anti-hallucination--privacy-guardrails)
6. [AI Developer Alignment &amp; Implementation Rules](#6-ai-developer-alignment--implementation-rules)

---

## 1. AI Integration Philosophy

To maintain low latency, low token costs, and high privacy, the LifeLens AI engine follows these constraints:

* **Aggregates Only**: We **never** pass raw event records (e.g. every individual keyboard action or window title) to remote LLMs. Instead, the backend aggregates events into structured daily statistics before prompting.
* **Structured Prompts**: Prompts combine clear role definitions, target schedules, custom category weights, and metric logs.
* **Markdown Outputs**: The LLM must output clean markdown formatted to fit the dashboard's layout widget.

---

## 2. Input Metrics Data Schema (JSON)

Before calling the LLM, the backend constructs a structured data summary:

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

---

## 3. System Prompts & Context Rules

The prompter uses a predefined system instruction template:

```
Role: You are the LifeLens Personal Executive Coach. Your job is to analyze the user's daily metrics payload and generate a short, high-value, privacy-first summary, detecting trends, productivity bottlenecks, and outlining clear suggestions.

Constraints:
1. Speak directly to the user (e.g., "You spent...", "Your focus was...").
2. Focus on action items.
3. Keep the summary under 150 words.
4. Do not mention applications or titles that did not appear in the JSON metrics payload.
5. Do not include raw JSON dumps.
```

---

## 4. Output Summary Schema (Markdown)

The LLM is instructed to strictly adhere to the following markdown layout:

```markdown
### Today's Focus Overview
- **Key Insight**: [Single sentence summarizing the day, e.g., "You achieved a deep work state during your morning coding block, but context switching spiked in the afternoon."]
- **Focus Distribution**: [Brief analysis of categories, e.g., "Coding took up 65% of your screen time, while Slack was your primary distraction."]

### Recommendations
1. [Actionable advice, e.g., "Block notifications on Slack between 9 AM and 11 AM to extend your morning focus state."]
2. [Actionable advice, e.g., "Wrap up your screen activities 30 minutes earlier to offset late-night computer usage."]
```

---

## 5. Anti-Hallucination & Privacy Guardrails

* **Zero-Trace Guarantee**: The prompt instructions state that user metrics cannot be retained for model training.
* **Payload Filtering**: Application window titles are scrubbed of potential PII (Personal Identifiable Information) like email addresses, bank accounts, or query parameters using regular expressions before transmission.
* **Accuracy Check**: If the focus score calculation returns `0` due to lack of logged events on offline days, the prompter does not generate summaries, but returns: `"No activity recorded today."`

---

## 6. AI Developer Alignment & Implementation Rules

For any tasks requested by the developer, you must follow the rules defined in [implementation_rules.md](implementation_rules.md):
1. **Pre-Implementation**: Always review existing documentation and run `graphify` (or inspect `graphify-out/` outputs) before performing any changes.
2. **Standard & Documentation Faults**: If any proposed changes or existing code/documentation deviate from project standards or if you spot any fault in existing docs, stop.
3. **Confirmation**: Ask the developer to confirm the changes before proceeding. If approved, continue; otherwise, follow the developer's alternate instructions.
4. **Post-Implementation**: After any implementation or documentation changes, update the graphify mapping to ensure files under `graphify-out/` are up to date.
5. **Use Relative Paths**: Never use absolute local system paths when referencing files in documentation, implementation plans, checklists, or configurations; always use relative paths.


