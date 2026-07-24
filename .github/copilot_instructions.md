# GitHub Copilot & AI Agent Instructions: LifeLens

These instructions apply to GitHub Copilot, Cursor, Antigravity, and any AI coding assistant working within the LifeLens repository.

---

## 1. Core Mandate & Mandatory Reading

Before performing any code generation, refactoring, or documentation updates, you **MUST**:
1. Read and adhere to [.agents/AGENTS.md](file://.agents/AGENTS.md).
2. Read and adhere to [.agents/implementation_rules.md](file://.agents/implementation_rules.md).
3. Always use **relative paths** (e.g., `docs/PRD.md`, `.agents/AGENTS.md`) in documentation, code comments, implementation plans, and configurations. Absolute local paths (e.g., `/home/...`) are **strictly prohibited**.

---

## 2. Mandatory 4-Step Implementation Workflow

Whenever you are asked to plan, implement, or modify code or documentation, follow this strict 4-step workflow:

```mermaid
graph TD
    S1[1. Pre-Implementation Review] --> S2[2. Standards & Fault Check]
    S2 --> S3{Fault or Conflict Found?}
    S3 -- Yes --> S4[3. Halt & Ask Developer for Confirmation]
    S3 -- No --> S5[Execute Changes]
    S4 -- Approved --> S5
    S5 --> S6[4. Post-Implementation Graphify Update]
```

1. **Pre-Implementation Review**:
   - Inspect existing specs in `docs/` and `.agents/`.
   - Inspect system architecture via `graphify-out/GRAPH_REPORT.md`.
2. **Standards Verification & Fault Detection**:
   - Check if proposed changes align with `docs/Architecture.md`, `docs/LLD.md`, and `docs/Schema.md`.
   - Actively identify any errors, inconsistencies, or outdated information in existing docs or code.
3. **Developer Confirmation & Alignment**:
   - If any conflict, fault, or deviation from standards is identified, **HALT** implementation immediately.
   - Summarize the issue to the developer and ask for explicit confirmation before proceeding.
4. **Post-Implementation Graphify Update**:
   - After completing code or documentation modifications, update the `graphify-out/` mappings to keep the codebase knowledge graph synchronized.

---

## 3. Occasion-Based Documentation Matrix

Always consult specific documentation files depending on the nature of the task:

| Document | When / On What Occasion to Call |
| :--- | :--- |
| **[.agents/AGENTS.md](file://.agents/AGENTS.md)** | **Mandatory baseline.** Call when constructing daily metric JSON payloads, setting up AI executive coach system prompts, enforcing anti-hallucination guardrails, or scrubbing PII from window titles. |
| **[.agents/implementation_rules.md](file://.agents/implementation_rules.md)** | **Mandatory baseline.** Call before starting any implementation task to follow the 4-step verification, fault detection, developer confirmation, and relative path enforcement rules. |
| **[docs/PRD.md](file://docs/PRD.md)** | Call when working on feature scope, understanding system vision, checking phase milestones (Phases 1–4), target user personas, or non-functional requirements. |
| **[docs/Architecture.md](file://docs/Architecture.md)** | Call when introducing new modules, implementing Clean Architecture boundaries, creating plugins subclassing `BasePlugin`, applying dependency inversion, or enforcing SOLID principles. |
| **[docs/HLD.md](file://docs/HLD.md)** | Call when analyzing end-to-end system flows, designing edge watcher collectors (browser extension, VSCode, tmux, Obsidian), or reviewing sequence diagrams and gateway rate-limiting. |
| **[docs/LLD.md](file://docs/LLD.md)** | Call when writing Python backend Django models (`Event`, `Bucket`), implementing service classes (`SyncEventService`, `AnalyticsBuilder`), or configuring DRF serializers and views. |
| **[docs/Schema.md](file://docs/Schema.md)** | Call when creating Django database migrations, writing raw SQL queries, adding indexes, or modifying PostgreSQL JSONB event fields. |
| **[docs/API_Contract.md](file://docs/API_Contract.md)** | Call when creating or modifying REST API endpoints, setting HTTP request/response payloads, status codes, query parameters, or endpoint documentation. |
| **[docs/Authentication.md](file://docs/Authentication.md)** | Call when working with Neon Auth (Clerk integration), custom JWT authentication backends, Personal API Keys (`X-API-Key`), scope permissions, or CORS settings. |
| **[docs/Dashboard.md](file://docs/Dashboard.md)** | Call when building or modifying Next.js frontend pages, layout components, Gantt chart timelines, focus card widgets, heatmaps, or state management. |
| **[docs/Design.md](file://docs/Design.md)** | Call when styling frontend components, applying color tokens, glassmorphism UI effects, micro-animations, typography guidelines (Inter/Geist), or WCAG AA contrast rules. |
| **[docs/Testing_Plan.md](file://docs/Testing_Plan.md)** | Call when writing unit tests, integration tests, mocking ActivityWatch edge collectors, setting up performance benchmarks, or configuring CI pipelines. |
| **[docs/Deployment_Guide.md](file://docs/Deployment_Guide.md)** | Call when configuring Docker containerization, `docker-compose.yml`, environment variables, Nginx reverse proxy, database migrations in production, or self-hosting setups. |
| **[docs/TODO_Tracker.md](file://docs/TODO_Tracker.md)** | Call when picking up backlog tasks, updating task completion status, or registering new technical debt items. |
| **[docs/Changelog.md](file://docs/Changelog.md)** | Call when releasing new version milestones or logging substantial feature releases. |
| **[docs/README.md](file://docs/README.md)** | Call when setting up the initial local development environment, verifying dependencies, or executing project bootstrap scripts. |

---

## 4. Custom Agent Skills Matrix

Dedicated skill modules reside in `.agents/skills/` and should be invoked for targeted workflows:

* **[lifelens-implementation-workflow](file://.agents/skills/lifelens-implementation-workflow/SKILL.md)**: Governs pre-implementation review, fault detection, developer confirmation, relative path enforcement, and post-implementation graphify updates.
* **[lifelens-ai-prompter](file://.agents/skills/lifelens-ai-prompter/SKILL.md)**: Governs daily metric JSON aggregation, executive coach system instructions, PII scrubbing, and markdown summary validation.
* **[lifelens-sync-engine](file://.agents/skills/lifelens-sync-engine/SKILL.md)**: Governs event deduplication logic, UTC timezone normalization, local offset preservation, and multi-device overlap priority algorithms.
