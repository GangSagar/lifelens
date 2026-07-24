# TODO Tracker: LifeLens Backlog

## Table of Contents
1. [Milestone 1: Foundations & Documentation (Current)](#1-milestone-1-foundations--documentation-current)
2. [Milestone 2: Backend Core & Sync Engine](#2-milestone-2-backend-core--sync-engine)
3. [Milestone 3: Interactive Dashboard & UI System](#3-milestone-3-interactive-dashboard--ui-system)
4. [Milestone 4: AI Insights Integration](#4-milestone-4-ai-insights-integration)
5. [Future Integration Backlog](#5-future-integration-backlog)

---

## 1. Milestone 1: Foundations & Documentation (Current)

| Task ID | Task Description | Target Files | Status | Notes |
| :--- | :--- | :--- | :--- | :--- |
| M1-1 | Create standard system documentation | Root files (PRD, HLD, LLD, etc.) | `[x]` | Core system documents written |
| M1-2 | Create agent TODO Tracker | `/TODO_Tracker.md` | `[x]` | Backlog tracker file created |
| M1-3 | Create verification plan & implementation plan | `/Implementation_Plan.md` | `[x]` | Approved |

---

## 2. Milestone 2: Backend Core & Sync Engine

| Task ID | Task Description | Target Files | Status | Notes |
| :--- | :--- | :--- | :--- | :--- |
| M2-1 | Scaffold Django project structure | `backend/` | `[x]` | Configure directories, setup deps |
| M2-2 | Configure PostgreSQL & Neon connection | `backend/config/settings.py` | `[x]` | Install psycopg2 and setup pool |
| M2-3 | Build Clerk JWT custom Auth backend | `backend/apps/authentication/` | `[x]` | Implement JWKS fetcher & decoder |
| M2-4 | Build API Key CRUD & middle authentication | `backend/apps/authentication/` | `[x]` | Prefix lookup + PBKDF2 hash checking |
| M2-5 | Implement Sync Engine ingestion endpoint | `backend/apps/sync/` | `[x]` | Setup serializers & process batch |
| M2-6 | Write Sync Engine Deduplication tests | `backend/apps/sync/tests.py` | `[x]` | Verify `ON CONFLICT` constraints |

---

## 3. Milestone 3: Interactive Dashboard & UI System

| Task ID | Task Description | Target Files | Status | Notes |
| :--- | :--- | :--- | :--- | :--- |
| M3-1 | Scaffold Next.js frontend workspace | `frontend/` | `[x]` | Setup Tailwind, TS, App Router |
| M3-2 | Setup Clerk Auth context provider | `frontend/app/layout.tsx` | `[x]` | Secure routes on clients |
| M3-3 | Configure styling theme variables | `frontend/tailwind.config.js` | `[x]` | Apply slate HSL palette & dark mode |
| M3-4 | Build unified Gantt timeline chart | `frontend/components/Timeline.tsx`| `[x]` | Render swimlanes, tooltips, zooms |
| M3-5 | Connect React hooks to Django REST API | `frontend/hooks/` | `[x]` | Implement data fetchers + loading states|

---

## 4. Milestone 4: AI Insights Integration

| Task ID | Task Description | Target Files | Status | Notes |
| :--- | :--- | :--- | :--- | :--- |
| M4-1 | Define abstract AI Engine client interface | `backend/apps/ai_engine/` | `[x]` | Pluggable base class structure |
| M4-2 | Implement Gemini & Ollama adapters | `backend/apps/ai_engine/` | `[x]` | Connect endpoints and serialize JSON |
| M4-3 | Create prompt template system rules | `/AI_Rules.md` | `[x]` | Define prompt syntax |
| M4-4 | Write metrics pre-aggregator queries | `backend/apps/analytics/` | `[x]` | Combine SQL duration aggregates |

---

## 5. Future Integration Backlog

*   **Phase 1 - Core Ingestion & Watchers**:
    *   Windows Watcher (using ActivityWatch `aw-watcher-window`).
    *   AFK Watcher (using ActivityWatch `aw-watcher-afk`).
    *   Input Watcher (Custom: keypress and click frequency counting).
    *   Utilization Watcher (Custom: system CPU/RAM/GPU usage monitoring).
*   **Phase 2 - Workspaces, Writing & Web Watchers**:
    *   Browser Extension (using ActivityWatch `aw-watcher-web` extension).
    *   VSCode Watcher (Custom: active workspace code edits & line activity).
    *   tmux Watcher (Custom: terminal pane and multiplexer sessions).
    *   Obsidian Watcher (Custom: note writing and vault statistics).
    *   GitHub Webhook integration service.
*   **Phase 3 - Communications & Work**:
    *   Google API OAuth for Calendar events reading.
    *   Gmail headers metadata parser.
*   **Phase 4 - Entertainment & Personal Lifestyle**:
    *   Spotify Watcher (Custom: realtime track details).
    *   Steam Watcher (Custom: active gaming logs).
    *   Media Player Watcher (Custom: local media playback logs).
    *   Expense tracker CSV normalizer.
    *   Fitness tracker API sync integration.
