# LifeLens: Personal Life Analytics Platform

LifeLens is a privacy-first, local-first, self-hostable, and modular Personal Life Analytics Platform. It synchronizes activity across devices and applications using specialized watchers (Browser Extension, OS window watch, keystroke input frequency, IDEs, terminals, notes, media players, and system utilization), aggregates them into a unified timeline, parses metrics with AI, and visualizes analytics on an interactive dashboard.

## Table of Contents
*   [Features](#features)
*   [Architecture](#architecture)
*   [Tech Stack](#tech-stack)
*   [Directory Structure](#directory-structure)
*   [Quick Start](#quick-start)
*   [Documentation Index](#documentation-index)
*   [License](#license)

---

## Features

*   **Privacy-First & Self-Hostable**: The database and server run locally or under your private cloud. No data broker profile creation.
*   **Custom Sync Engine**: Centralized conflict resolution, batch event ingestion, deduplication, and timezone normalization.
*   **Cross-Device Timeline**: Merged display of application focus, website visits, writing/notes, terminal sessions, media, and device active states.
*   **AI Analytics Engine**: Daily, weekly, and monthly summaries, productivity tracking, focus forecasting, and personalized habits recommendations.
*   **Independent Plugin System**: Pluggable collector adapters make it simple to append new sources (including VS Code, Obsidian, Spotify, tmux, and browser watchers).

---

## Architecture

LifeLens adheres to **Clean Architecture** patterns, ensuring complete separation of concerns, SOLID interfaces, and a decoupled plugin model.

```mermaid
graph TD
    subgraph Collectors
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
        
        BrowserExt --> sync_c[Sync Agent]
        WinWatch --> sync_c
        AFKWatch --> sync_c
        VSCodeWatch --> sync_c
        InputWatch --> sync_c
        SteamWatch --> sync_c
        MediaWatch --> sync_c
        SpotifyWatch --> sync_c
        TmuxWatch --> sync_c
        ObsidianWatch --> sync_c
        UtilWatch --> sync_c
    end

    subgraph Backend [Render / Django REST]
        sync_c -->|JSON Batches + API Key| api[Ingestion Controller]
        api --> validator[Payload Validator]
        validator --> dedup[Deduplicator / Merger]
        dedup --> db[(Neon PostgreSQL)]
        
        db --> analytics[Analytics Aggregator]
        analytics --> ai[AI Insights Engine]
    end

    subgraph Frontend [Vercel / Next.js]
        dashboard[Interactive Dashboard] -->|Fetch Analytics + JWT| api
        clerk[Neon Auth / Clerk] -->|Token Issuance| dashboard
    end
```

---

## Tech Stack

*   **Frontend**: Next.js (App Router), React, TypeScript, Tailwind CSS, shadcn/ui, Recharts.
*   **Backend**: Django, Django REST Framework.
*   **Database**: Neon PostgreSQL (fully portable to any PostgreSQL setup).
*   **Authentication**: Neon Auth (Clerk integration) for users; database personal API keys for headless sync agents.

---

## Directory Structure

Once the project is generated, the directory structure will look as follows:

```
LifeLens/
├── backend/                  # Django REST framework project
│   ├── manage.py
│   ├── config/               # Project settings and routing
│   ├── apps/
│   │   ├── authentication/   # Clerk JWT validation and API token management
│   │   ├── users/            # Profiles and configurations
│   │   ├── sync/             # Custom Sync Engine and deduplicator
│   │   ├── activity/         # Raw & normalized activity logs
│   │   ├── analytics/        # Analytical query aggregates
│   │   └── ai_engine/        # AI client wrappers (Gemini/Ollama)
│   └── tests/                # Test suites
│
├── frontend/                 # Next.js workspace
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.js
│   ├── app/                  # App Router pages and routes
│   │   ├── layout.tsx
│   │   ├── page.tsx
│   │   ├── (auth)/           # Authentication layout and login
│   │   └── dashboard/        # Dashboard panels, analytics, and settings
│   ├── components/           # Shared React components (charts, headers)
│   └── hooks/                # Custom React hooks
│
└── docs/                     # Detailed architectural documents
```

---

## Documentation Index

The following system design, requirement, and API contract documents are maintained in the root directory for developer guidance:

1.  **[PRD.md](PRD.md)** - Product Requirements and Scope definitions.
2.  **[HLD.md](HLD.md)** - System Architecture and Flow charts.
3.  **[LLD.md](LLD.md)** - Class layouts, patterns, and internal directory systems.
4.  **[Architecture.md](Architecture.md)** - Clean architecture, SOLID, boundaries, and plugins constraints.
5.  **[Design.md](Design.md)** - UX/UI design guidelines, CSS colors, and components specifications.
6.  **[Schema.md](Schema.md)** - DB schemas, constraints, indexing, and migration pipelines.
7.  **[API_Contract.md](API_Contract.md)** - Complete specification of REST endpoints.
8.  **[Sync_Design.md](Sync_Design.md)** - Conflict resolution, deduplication, and parsing algorithms.
9.  **[Authentication.md](Authentication.md)** - Identity verification mechanisms for users & sync clients.
10. **[Dashboard.md](Dashboard.md)** - Design layouts and rendering systems for visualizations.
11. **[Testing_Plan.md](Testing_Plan.md)** - Unit, integration, and load testing instructions.
12. **[Deployment_Guide.md](Deployment_Guide.md)** - Docker configurations and cloud hosting deployment procedures.
13. **[Implementation_Plan.md](Implementation_Plan.md)** - Detailed plan of work.
14. **[TODO_Tracker.md](TODO_Tracker.md)** - Backlog checklist.
15. **[AI_Rules.md](AI_Rules.md)** - Core prompts and rules governing AI summarizations.
16. **[Changelog.md](Changelog.md)** - Release notes and file revisions.

---

## License

This project is open-source under the MIT License. See LICENSE for details.
