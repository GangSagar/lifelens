# High-Level Design (HLD): LifeLens

## Table of Contents
1. [System Architecture Overview](#1-system-architecture-overview)
2. [Component Diagram](#2-component-diagram)
3. [Data Flow Sequence Diagram](#3-data-flow-sequence-diagram)
4. [Sync Engine High-Level Design](#4-sync-engine-high-level-design)
5. [AI Analytics Processing Flow](#5-ai-analytics-processing-flow)
6. [Architectural Trade-offs](#6-architectural-trade-offs)

---

## 1. System Architecture Overview

LifeLens leverages a client-server architecture partitioned into three distinct segments:
*   **Edge Collectors / Watchers**: Local devices and application hooks running active monitors:
    *   **Browser Extension**: Tracks active browser tabs, page titles, and URLs.
    *   **Windows Watcher**: Captures active window titles and application names.
    *   **AFK Watcher**: Monitors mouse and keyboard interactions to determine user idle/away states.
    *   **VSCode Watcher**: Tracks editing and navigation events inside VS Code workspaces.
    *   **Input Watcher**: Tracks keypress and click counts/frequencies for focus metrics.
    *   **Steam Watcher**: Logs active games and play durations.
    *   **Media Player Watcher**: Records local media playback states and titles.
    *   **Spotify Watcher**: Connects to the Spotify API or local db to log track changes.
    *   **tmux Watcher**: Records active terminal pane commands and sessions.
    *   **Obsidian Watcher**: Tracks note-taking and knowledge base activity in Obsidian vaults.
    *   **Utilization Watcher**: Records system hardware usage metrics (CPU/RAM/GPU).
*   **Application Services Engine**: A pythonic backend based on Django & Django REST Framework, hosting core business logic, synchronization validation, database persistence, and aggregate metrics computations.
*   **Analytical Portal**: A React/Next.js client interface rendering visualizations, managing configurations, displaying AI summaries, and interfacing with Neon Auth.

---

## 2. Component Diagram

The boundaries between modules and deployment units are structured to maintain loose coupling:

```mermaid
graph TB
    subgraph Web App Client (Next.js)
        Dashboard[Dashboard Controller]
        auth_c[Neon Auth Client]
        Recharts[Analytics Widgets]
    end

    subgraph Edge Watchers
        subgraph ActivityWatch Watchers
            BrowserExt[aw-watcher-web Browser Extension]
            WinWatch[aw-watcher-window Windows Watcher]
            AFKWatch[aw-watcher-afk AFK Watcher]
        end
        subgraph Custom Watchers (Built In-House)
            VSCodeWatch[VSCode Watcher]
            InputWatch[Input Watcher]
            SteamWatch[Steam Watcher]
            MediaWatch[Media Player Watcher]
            SpotifyWatch[Spotify Watcher]
            TmuxWatch[tmux Watcher]
            ObsidianWatch[Obsidian Watcher]
            UtilWatch[Utilization Watcher]
        end
    end

    subgraph Sync Client (Edge Agent)
        LocalStore[(Local Event Buffer)]
        Poster[HTTPS Sync Agent]
    end

    subgraph Gateway Layer
        Nginx[Nginx / Gateway]
        RateLimiter[Rate Limiter]
    end

    subgraph Backend Core (Django)
        AuthEngine[Auth Backend / JWKS Validator]
        SyncEngine[Sync Engine Controller]
        Deduplicator[Event Deduplicator]
        Aggregates[Metrics Builder]
        AIEngine[AI Prompter Adapter]
    end

    subgraph Data Stores
        PostgreSQL[(Neon PostgreSQL DB)]
        Cache[(In-Memory Redis Cache)]
    end

    WinWatch -->|Append| LocalStore
    AFKWatch -->|Append| LocalStore
    InputWatch -->|Append| LocalStore
    BrowserExt -->|Append| LocalStore
    VSCodeWatch -->|Append| LocalStore
    ObsidianWatch -->|Append| LocalStore
    TmuxWatch -->|Append| LocalStore
    SteamWatch -->|Append| LocalStore
    SpotifyWatch -->|Append| LocalStore
    MediaWatch -->|Append| LocalStore
    UtilWatch -->|Append| LocalStore

    LocalStore -->|Read| Poster
    Poster -->|Sync Request| GatewayLayer
    Dashboard -->|API Request| GatewayLayer
    auth_c -->|Token Request| Clerk[Clerk Auth System]

    Nginx --> RateLimiter
    RateLimiter --> AuthEngine
    AuthEngine --> SyncEngine
    SyncEngine --> Deduplicator
    Deduplicator --> PostgreSQL
    Aggregates --> PostgreSQL
    AIEngine --> Aggregates
    Dashboard --> AuthEngine
    Dashboard --> Aggregates
    PostgreSQL <--> Cache
```

---

## 3. Data Flow Sequence Diagram

The sequence below illustrates the life of an activity log: from collection on a client workstation to normalization, storage, and visualization on the dashboard.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Agent as ActivityWatch Client Agent
    participant Backend as Django API Backend
    participant DB as PostgreSQL Database
    participant AI as Gemini/Ollama Provider
    participant Front as Next.js Dashboard Client

    Agent->>Agent: Capture active window event (e.g., Code.exe, 30s duration)
    Agent->>Agent: Write to local DB buffer
    Note over Agent: Sync timer fires (every 5 min)
    Agent->>Backend: POST /api/v1/sync/events/ (Batch Payload + API Key)
    Backend->>Backend: Verify API Key and owner scopes
    Backend->>Backend: Run schemas validation & deduplicate events
    Backend->>DB: INSERT events ON CONFLICT DO NOTHING (Batch Commit)
    DB-->>Backend: Acknowledge insert (e.g. 98 new events stored)
    Backend-->>Agent: HTTP 201 Created (Sync Success metadata)

    Note over User: User visits Dashboard
    Front->>Backend: GET /api/v1/analytics/timeline/?range=daily (Bearer JWT)
    Backend->>DB: Query aggregated timeslices & active spans
    DB-->>Backend: Return raw counts & categories
    Backend->>Backend: Compile data models
    Backend-->>Front: HTTP 200 OK (Timeline JSON)
    Front->>Front: Render charts via Recharts

    Note over User: Daily Summary AI triggers
    Backend->>DB: Fetch aggregated focus metrics for past 24 hours
    DB-->>Backend: Return metric aggregates
    Backend->>AI: Send prompt (System Context + Focus Metrics JSON)
    AI-->>Backend: Return AI Summary (Markdown format)
    Backend->>DB: Save daily summary text
    Front->>Backend: GET /api/v1/ai/summaries/today/
    Backend-->>Front: Return daily summary markdown text
    Front->>User: Display summary widget on dashboard
```

---

## 4. Sync Engine High-Level Design

The ingestion layer must absorb irregular packets of events.
*   **Time Normalization**: All timestamps are validated as ISO-8601 strings and converted to UTC timezone before persistence. The user's device offset is stored separately in the database to accurately reconstruct their local "active hour" (e.g. tracking late-night coding sessions relative to their local clock).
*   **Overlap Merging**: If events from different devices overlap, the Sync Engine applies rules:
    *   **Focus Overlap Priority**: Active user interaction (e.g. keypresses captured on the Laptop) overrides background states (e.g. Youtube playback idle on Desktop).
    *   **Timeline Segregation**: Keep separate tracks per device, but provide a synthesized "primary activity timeline" on demand using priority logic.

---

## 5. AI Analytics Processing Flow

To optimize cost, performance, and API limits, raw event tables are **never** passed directly to LLM prompts.
1.  **Stage 1: Pre-aggregation**: Background cron jobs run SQL summaries, producing condensed records (e.g., total active seconds per application, count of context switches, target task focus duration).
2.  **Stage 2: Formatting**: The backend translates metrics into a brief semantic schema (JSON format).
3.  **Stage 3: Promotion**: The structured metrics, combined with system instruction prompts, are dispatched to the AI provider.
4.  **Stage 4: Extraction & Cache**: The response is parsed, validated, and cached in the database.

---

## 6. Architectural Trade-offs

### Standard SQL vs. NoSQL
*   **Decision**: Use Neon PostgreSQL instead of MongoDB.
*   **Reasoning**: Activity event logs are highly structured and queryable. Relational queries, timezone logic, and strict constraints ensure data integrity. PostgreSQL features like range types, CTEs, and table partitioning support time-series data while avoiding vendor lock-in.

### Client-Side vs. Server-Side Merging
*   **Decision**: Merge and deduplicate on the server.
*   **Reasoning**: Relies less on device computation power and allows thin local agents. This also keeps the client code simple, reducing bugs in conflict resolution logic.
