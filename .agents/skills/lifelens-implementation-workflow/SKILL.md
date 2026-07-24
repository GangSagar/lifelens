---
name: lifelens-implementation-workflow
description: Mandatory pre-implementation documentation review, graphify architecture inspection, fault detection, developer confirmation, and post-implementation graphify update workflow for LifeLens.
---

# LifeLens Implementation & Alignment Workflow

This skill encapsulates the mandatory verification, review, and confirmation workflow that AI assistants must follow when modifying code or updating documentation in the LifeLens repository.

## Workflow Rules

### 1. Pre-Implementation Review
Before making any code modifications, creating files, or executing build commands:
* **Examine Documentation**: Locate and read relevant specs in `docs/` and `.agents/`.
* **Inspect Architecture via Graphify**: Review `graphify-out/GRAPH_REPORT.md` and related graph outputs to understand system architecture, community hubs, and dependencies.

### 2. Standards Verification & Fault Detection
Evaluate whether proposed changes align with project standards:
* **Check Standards**: Ensure proposed changes match patterns in `docs/Architecture.md`, `docs/LLD.md`, and `docs/Schema.md`.
* **Identify Faults**: Actively identify errors, inconsistencies, or outdated information in existing documentation or code.
* **Relative Paths Requirement**: NEVER use absolute local paths (e.g. `/home/user/...`). ALWAYS use relative paths (e.g., `docs/PRD.md`, `.agents/AGENTS.md`) in documentation, configs, and checklists.

### 3. Developer Confirmation & Alignment
If any deviation from project standards is identified, or if there is any fault/inconsistency in existing documentation:
* **Halt Execution**: Stop immediately before modifying source code.
* **Ask the Developer**: Present a clear summary of the conflict or fault, and ask for confirmation/approval to proceed.
* **Proceed based on Feedback**: Execute exactly what the developer approves or instructs.

### 4. Post-Implementation Graphify Update
After completing any code or documentation modifications:
* **Update Graphify**: Run the `graphify` command or update graph outputs to ensure files under `graphify-out/` stay synchronized with the codebase.
