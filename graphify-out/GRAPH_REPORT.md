# Graph Report - /home/harshit/Desktop/Projects/LifeLens  (2026-07-20)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 324 nodes · 329 edges · 62 communities (30 shown, 32 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 50 edges (avg confidence: 0.7)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- [[_COMMUNITY_Core System Specifications|Core System Specifications]]
- [[_COMMUNITY_Low-Level Backend Design|Low-Level Backend Design]]
- [[_COMMUNITY_High-Level Sync & Database Design|High-Level Sync & Database Design]]
- [[_COMMUNITY_Clean Architecture & Plugins|Clean Architecture & Plugins]]
- [[_COMMUNITY_Project Milestones & Planning|Project Milestones & Planning]]
- [[_COMMUNITY_Workspace Agent Customizations|Workspace Agent Customizations]]
- [[_COMMUNITY_Workspace Agents Config|Workspace Agents Config]]
- [[_COMMUNITY_Community 7|Community 7]]
- [[_COMMUNITY_Community 8|Community 8]]
- [[_COMMUNITY_Community 9|Community 9]]
- [[_COMMUNITY_Community 10|Community 10]]
- [[_COMMUNITY_Community 11|Community 11]]
- [[_COMMUNITY_Community 12|Community 12]]
- [[_COMMUNITY_Community 13|Community 13]]
- [[_COMMUNITY_Community 14|Community 14]]
- [[_COMMUNITY_Community 15|Community 15]]
- [[_COMMUNITY_Community 16|Community 16]]
- [[_COMMUNITY_Community 17|Community 17]]
- [[_COMMUNITY_Community 18|Community 18]]
- [[_COMMUNITY_Community 19|Community 19]]
- [[_COMMUNITY_Community 20|Community 20]]
- [[_COMMUNITY_Community 21|Community 21]]
- [[_COMMUNITY_Community 22|Community 22]]
- [[_COMMUNITY_Community 23|Community 23]]
- [[_COMMUNITY_Community 25|Community 25]]
- [[_COMMUNITY_Community 26|Community 26]]
- [[_COMMUNITY_Community 27|Community 27]]
- [[_COMMUNITY_Community 28|Community 28]]
- [[_COMMUNITY_Community 29|Community 29]]
- [[_COMMUNITY_Community 30|Community 30]]
- [[_COMMUNITY_Community 31|Community 31]]
- [[_COMMUNITY_Community 32|Community 32]]
- [[_COMMUNITY_Community 33|Community 33]]
- [[_COMMUNITY_Community 34|Community 34]]
- [[_COMMUNITY_Community 36|Community 36]]
- [[_COMMUNITY_Community 40|Community 40]]
- [[_COMMUNITY_Community 46|Community 46]]
- [[_COMMUNITY_Community 49|Community 49]]
- [[_COMMUNITY_Community 51|Community 51]]
- [[_COMMUNITY_Community 52|Community 52]]
- [[_COMMUNITY_Community 53|Community 53]]
- [[_COMMUNITY_Community 54|Community 54]]
- [[_COMMUNITY_Community 55|Community 55]]
- [[_COMMUNITY_Community 56|Community 56]]
- [[_COMMUNITY_Community 57|Community 57]]
- [[_COMMUNITY_Community 58|Community 58]]
- [[_COMMUNITY_Community 59|Community 59]]
- [[_COMMUNITY_Community 60|Community 60]]
- [[_COMMUNITY_Community 61|Community 61]]

## God Nodes (most connected - your core abstractions)
1. `Implementation Plan: LifeLens` - 23 edges
2. `LifeLens: Personal Life Analytics Platform` - 17 edges
3. `compilerOptions` - 16 edges
4. `AnalyticsQueryService` - 12 edges
5. `TestSyncEngine` - 9 edges
6. `TODO Tracker: LifeLens Backlog` - 8 edges
7. `TestAuthentication` - 8 edges
8. `ClerkJWTAuthentication` - 7 edges
9. `SyncEventService` - 7 edges
10. `AISummary` - 7 edges

## Surprising Connections (you probably didn't know these)
- `backend/apps/ai_engine/providers/gemini.py` --references--> `AI Prompter Rules: LifeLens`  [INFERRED]
  backend/apps/ai_engine/providers/gemini.py → .agents/AGENTS.md
- `Implementation Plan: LifeLens` --references--> `backend/apps/sync/services.py`  [EXTRACTED]
  docs/Implementation_Plan.md → backend/apps/sync/services.py
- `AI Prompter Rules: LifeLens` --semantically_similar_to--> `AI Rules Documentation`  [INFERRED] [semantically similar]
  .agents/AGENTS.md → docs/AI_Rules.md
- `Implementation Plan: LifeLens` --references--> `backend/apps/authentication/auth_backend.py`  [EXTRACTED]
  docs/Implementation_Plan.md → backend/apps/authentication/auth_backend.py
- `Implementation Plan: LifeLens` --references--> `backend/apps/authentication/models.py`  [EXTRACTED]
  docs/Implementation_Plan.md → backend/apps/authentication/models.py

## Import Cycles
- None detected.

## Communities (62 total, 32 thin omitted)

### Community 0 - "Core System Specifications"
Cohesion: 0.08
Nodes (24): dependencies, @clerk/nextjs, lucide-react, next, react, react-dom, recharts, devDependencies (+16 more)

### Community 1 - "Low-Level Backend Design"
Cohesion: 0.11
Nodes (24): backend/apps/activity/models.py, Meta, backend/apps/ai_engine/models.py, Meta, backend/apps/ai_engine/providers/base.py, backend/apps/ai_engine/providers/gemini.py, backend/apps/ai_engine/tasks.py, backend/apps/authentication/auth_backend.py (+16 more)

### Community 2 - "High-Level Sync & Database Design"
Cohesion: 0.15
Nodes (7): AISummary, TestAISummaryView, TestAnalyticsQueryService, TestPIIScrubbing, AnalyticsQueryService, scrub_pii(), TestCase

### Community 3 - "Clean Architecture & Plugins"
Cohesion: 0.12
Nodes (6): Bucket, Event, backend/apps/sync/services.py, SyncEventService, TestAuthentication, TestSyncEngine

### Community 4 - "Project Milestones & Planning"
Cohesion: 0.10
Nodes (19): compilerOptions, allowJs, esModuleInterop, incremental, isolatedModules, jsx, lib, module (+11 more)

### Community 5 - "Workspace Agent Customizations"
Cohesion: 0.12
Nodes (19): AI Prompter Rules: LifeLens, AI Implementation and Documentation Alignment Rules, AI Engine, AI Engine App, Analytics App, GitHub Copilot & AI Agent Instructions, AI Rules Documentation, Graphify Report (+11 more)

### Community 6 - "Workspace Agents Config"
Cohesion: 0.12
Nodes (18): AI Prompter Rules: LifeLens, API Contract: LifeLens, Architecture Guidelines: LifeLens, Authentication & Security Design: LifeLens, BaseAIProvider, BasePlugin, SyncEventService, Changelog: LifeLens (+10 more)

### Community 7 - "Community 7"
Cohesion: 0.15
Nodes (5): ABC, TestAIProviders, BaseAIProvider, GeminiProvider, OllamaProvider

### Community 8 - "Community 8"
Cohesion: 0.18
Nodes (5): AISummaryView, APIView, EventBatchSerializer, EventSerializer, EventIngestionView

### Community 9 - "Community 9"
Cohesion: 0.19
Nodes (8): Timeline(), TimelineEvent, TimelineProps, fallbackDistribution, fallbackEvents, fallbackTrends, apiFetch(), APIKey

### Community 10 - "Community 10"
Cohesion: 0.18
Nodes (6): ActivityConfig, AIEngineConfig, AnalyticsConfig, AppConfig, AuthenticationConfig, SyncConfig

### Community 12 - "Community 12"
Cohesion: 0.20
Nodes (4): Meta, PersonalAPIKeyCreateSerializer, PersonalAPIKeySerializer, PersonalAPIKeyViewSet

### Community 13 - "Community 13"
Cohesion: 0.20
Nodes (10): Authentication App, Sync Engine App, backend/config/settings.py, psycopg2-binary, PyJWT, LifeLens Project, M2-3: Build Clerk JWT custom Auth backend, M2-4: Build API Key CRUD & middle authentication (+2 more)

### Community 14 - "Community 14"
Cohesion: 0.29
Nodes (7): AI Prompter Adapter, Edge Collectors / Watchers, Neon PostgreSQL DB, Sync Engine Controller, LifeLens Vision, Event Deduplication Logic, Timeline Merging & Priority Algorithm

### Community 15 - "Community 15"
Cohesion: 0.40
Nodes (3): geistMono, geistSans, metadata

### Community 18 - "Community 18"
Cohesion: 0.67
Nodes (3): Clean Architecture Principles, Backend Core (Django), Phase 1: Core Foundation

### Community 21 - "Community 21"
Cohesion: 0.67
Nodes (3): Next.js Frontend, Django REST Framework, Milestone 3: Interactive Dashboard & UI System

## Knowledge Gaps
- **119 isolated node(s):** `AI Prompter Rules: LifeLens`, `AI Prompter Rules: LifeLens`, `API Contract: LifeLens`, `Authentication & Security Design: LifeLens`, `Changelog: LifeLens` (+114 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Implementation Plan: LifeLens` connect `Low-Level Backend Design` to `Clean Architecture & Plugins`, `Workspace Agent Customizations`, `Workspace Agents Config`?**
  _High betweenness centrality (0.119) - this node is a cross-community bridge._
- **Why does `AISummary` connect `High-Level Sync & Database Design` to `Community 8`, `Low-Level Backend Design`, `Community 7`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Why does `TODO Tracker: LifeLens Backlog` connect `Workspace Agent Customizations` to `Low-Level Backend Design`, `Community 13`, `Workspace Agents Config`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `AnalyticsQueryService` (e.g. with `TestAIProviders` and `TestAISummaryView`) actually correct?**
  _`AnalyticsQueryService` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Are the 2 inferred relationships involving `TestSyncEngine` (e.g. with `Bucket` and `Event`) actually correct?**
  _`TestSyncEngine` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AI Prompter Rules: LifeLens`, `AI Prompter Rules: LifeLens`, `API Contract: LifeLens` to the rest of the system?**
  _125 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Core System Specifications` be split into smaller, more focused modules?**
  _Cohesion score 0.08 - nodes in this community are weakly interconnected._