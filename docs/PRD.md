# Product Requirements Document (PRD): LifeLens

## Table of Contents
1. [Introduction & Vision](#1-introduction--vision)
2. [Target Audience & Personas](#2-target-audience--personas)
3. [System Scope & Phased Integrations](#3-system-scope--phased-integrations)
4. [Functional Requirements](#4-functional-requirements)
5. [Non-Functional Requirements](#5-non-functional-requirements)
6. [Design & Accessibility Standards](#6-design--accessibility-standards)
7. [Analytics & AI Requirements](#7-analytics--ai-requirements)

---

## 1. Introduction & Vision

**LifeLens** is a privacy-first, local-first (where practical), self-hostable, and modular Personal Life Analytics Platform. In a world where personal data is constantly fragmented across proprietary cloud services, LifeLens aims to serve as a personal database and timeline—essentially a "Personal Operating System" rather than just a time-tracker. It aggregates active screen time, coding metrics, communications, physical health, and financial data into a single unified workspace, providing the user with actionable, AI-driven summaries and behavior forecasting without compromising their privacy.

### Key Objectives
*   **Privacy First**: Personal data belongs to the user. All storage, synchronization, and analytics are designed to prevent corporate profiling.
*   **Deduplication and Synchronization**: Combine multiple activity streams (desktop, laptop, mobile, browser, terminal) into one continuous temporal timeline.
*   **Modular Architecture**: Third-party plugins handle all data collectors and adapters.
*   **Actionable Insights**: Leverage advanced AI models to construct comprehensive daily, weekly, and monthly summaries, productivity metrics, and recommendations.

---

## 2. Target Audience & Personas

### Persona A: The Privacy-Conscious Developer (Devin)
*   **Goal**: Track productivity metrics across devices, IDEs, and browsers without sending raw activity data to third-party brokers.
*   **Needs**: Self-hostable docker containers, customizable SQLite/PostgreSQL storage, local LLM integrations (Ollama), and API key management for background CLI scripting.

### Persona B: The Self-Optimizer (Sophia)
*   **Goal**: Improve daily focus time, balance screen-time with offline hobbies, and analyze screen time correlations with focus levels.
*   **Needs**: Cross-device dashboard showing application usage, heatmaps of activity, streaks, achievements, and readable AI-guided advice.

---

## 3. System Scope & Phased Integrations

The system's features are rolled out in four progressive phases:

```mermaid
graph TD
    P1[Phase 1: Core OS & Input Sync] --> P2[Phase 2: Dev, Notes & Browser Activity]
    P2 --> P3[Phase 3: Work & Comm]
    P3 --> P4[Phase 4: Entertainment & Personal Lifestyle]
    
    subgraph P1
        direction TB
        win_w[aw-watcher-window Windows Watcher]
        afk_w[aw-watcher-afk AFK Watcher]
        inp_w[Custom Input Watcher]
        utl_w[Custom Utilization Watcher]
    end

    subgraph P2
        direction TB
        vsc_w[Custom VSCode Watcher]
        tmx_w[Custom tmux Watcher]
        obs_w[Custom Obsidian Watcher]
        brw_e[aw-watcher-web Browser Extension]
    end

    subgraph P3
        direction TB
        gml[Gmail Headers]
        cal[Google Calendar]
        job[Job Portals]
    end

    subgraph P4
        direction TB
        spot_w[Custom Spotify Watcher]
        stm_w[Custom Steam Watcher]
        med_w[Custom Media Player Watcher]
        exp[Expense Tracker]
        fit[Fitness Tracker]
    end
```

---

## 4. Functional Requirements

### 4.1 Authentication & Authorization
*   **FR-1.1**: The web client must support secure user authentication via Neon Auth (Clerk integration) for web and mobile dashboards.
*   **FR-1.2**: Users must be able to generate, view, and revoke long-lived personal API keys from their settings page for headless collectors (e.g. ActivityWatch adapters, shell hook scripts).
*   **FR-1.3**: Role-Based Access Control (RBAC) must distinguish between `Owner` (full database access) and custom integration/read-only scopes.

### 4.2 Sync Engine & Event Ingestion
*   **FR-2.1**: The server must ingest batches of event streams from client devices.
*   **FR-2.2**: The engine must perform server-side deduplication using UUIDs or hash-based event identities.
*   **FR-2.3**: It must normalize timezones to UTC while preserving local timezone offset details for temporal visualizations.
*   **FR-2.4**: The system must resolve conflicts of overlapping times across active devices (e.g. user browsing on their phone while their laptop screen is idle but active).

### 4.3 Interactive Dashboard
*   **FR-3.1**: Display daily, weekly, and monthly activity timelines utilizing interactive Gantt and bar charts.
*   **FR-3.2**: Show application and website usage breakdown, highlighting "Focus Apps" vs. "Distraction Apps" based on configurable categories.
*   **FR-3.3**: Render Github-style contribution heatmaps for overall activity, coding focus, and achievements.
*   **FR-3.4**: Support a dark-mode-first aesthetic with a responsive design adapting to phone, tablet, and desktop viewports.

---

## 5. Non-Functional Requirements

### 5.1 Security
*   **NFR-1.1**: All communications in transit must enforce TLS 1.3/HTTPS.
*   **NFR-1.2**: All API endpoints must be rate-limited by IP address and authenticated user token to prevent denial of service.
*   **NFR-1.3**: Credentials, database passwords, and API keys must reside strictly in environment variables or vault systems, never hardcoded.

### 5.2 Scalability & Performance
*   **NFR-2.1**: The server sync endpoint must process an ingestion payload of 1,000 events in under 200ms.
*   **NFR-2.2**: Dashboard analytical queries must employ materialized aggregation views or optimized indexes to resolve charts under 500ms for up to 10,000,000 events.
*   **NFR-2.3**: Client sync agents must run asynchronously in the background, consuming less than 1% CPU and 50MB RAM on desktops.

### 5.3 Maintainability & Portability
*   **NFR-3.1**: The platform backend must be packageable as a standard Docker image deployable on any container platform.
*   **NFR-3.2**: Relational database operations must be standard SQL compatible with any PostgreSQL server, preventing vendor lock-in.

---

## 6. Design & Accessibility Standards
*   **Contrast**: Follow WCAG 2.1 AA contrast requirements for dark mode themes.
*   **Keyboard Friendly**: Navigation through active timelines and charts must support keyboard access and screen reader tags.
*   **Micro-interactions**: Interactive cards must use CSS transitions for hover, focus, and state shifts to provide a premium feel.

---

## 7. Analytics & AI Requirements
*   **Productivity Metrics**: Compute hourly focus scores, learning scores, coding scores, and gaming scores.
*   **Trend Tracking**: Detect long-term shifts in sleep patterns, application usage drift, and weekly focus variance.
*   **AI Engine**: Pluggable interface formatting aggregated metric inputs for LLM analysis, returning markdown format summaries, streaks, and recommendations.
