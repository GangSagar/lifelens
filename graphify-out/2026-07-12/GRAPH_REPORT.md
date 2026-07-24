# Graph Report - /home/harshit/Desktop/Projects/LifeLens  (2026-07-12)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 55 nodes · 61 edges · 12 communities (7 shown, 5 thin omitted)
- Extraction: 87% EXTRACTED · 13% INFERRED · 0% AMBIGUOUS · INFERRED: 8 edges (avg confidence: 0.86)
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

## God Nodes (most connected - your core abstractions)
1. `LifeLens: Personal Life Analytics Platform` - 17 edges
2. `Implementation Plan: LifeLens` - 12 edges
3. `TODO Tracker: LifeLens Backlog` - 6 edges
4. `AI Prompter Rules: LifeLens` - 5 edges
5. `AI Rules Documentation` - 5 edges
6. `TODO Tracker: LifeLens Backlog` - 5 edges
7. `Sync Engine Controller` - 4 edges
8. `Low-Level Design (LLD): LifeLens` - 3 edges
9. `Synchronization Engine Design: LifeLens` - 3 edges
10. `backend/apps/analytics/query_service.py` - 3 edges

## Surprising Connections (you probably didn't know these)
- `backend/apps/ai_engine/providers/gemini.py` --references--> `AI Prompter Rules: LifeLens`  [INFERRED]
  backend/apps/ai_engine/providers/gemini.py → .agents/AGENTS.md
- `AI Prompter Rules: LifeLens` --semantically_similar_to--> `AI Rules Documentation`  [INFERRED] [semantically similar]
  .agents/AGENTS.md → docs/AI_Rules.md
- `Implementation Plan: LifeLens` --references--> `backend/apps/activity/models.py`  [EXTRACTED]
  docs/Implementation_Plan.md → backend/apps/activity/models.py
- `Implementation Plan: LifeLens` --references--> `backend/apps/ai_engine/models.py`  [EXTRACTED]
  docs/Implementation_Plan.md → backend/apps/ai_engine/models.py
- `Implementation Plan: LifeLens` --references--> `backend/apps/authentication/auth_backend.py`  [EXTRACTED]
  docs/Implementation_Plan.md → backend/apps/authentication/auth_backend.py

## Import Cycles
- None detected.

## Communities (12 total, 5 thin omitted)

### Community 0 - "Core System Specifications"
Cohesion: 0.21
Nodes (12): backend/apps/activity/models.py, backend/apps/ai_engine/models.py, backend/apps/ai_engine/providers/base.py, backend/apps/ai_engine/providers/gemini.py, backend/apps/ai_engine/tasks.py, backend/apps/authentication/auth_backend.py, backend/apps/authentication/models.py, backend/requirements.txt (+4 more)

### Community 1 - "Low-Level Backend Design"
Cohesion: 0.20
Nodes (10): AI Prompter Rules: LifeLens, API Contract: LifeLens, Authentication & Security Design: LifeLens, Changelog: LifeLens, Dashboard Interface Design: LifeLens, Deployment Guide: LifeLens, Design Guidelines: LifeLens, Product Requirements Document (PRD): LifeLens (+2 more)

### Community 2 - "High-Level Sync & Database Design"
Cohesion: 0.31
Nodes (10): AI Prompter Rules: LifeLens, AI Implementation and Documentation Alignment Rules, AI Engine App, Analytics App, Sync Engine App, AI Rules Documentation, LifeLens: Personal Life Analytics Platform, TODO Tracker: LifeLens Backlog (+2 more)

### Community 3 - "Clean Architecture & Plugins"
Cohesion: 0.29
Nodes (7): AI Prompter Adapter, Edge Collectors / Watchers, Neon PostgreSQL DB, Sync Engine Controller, LifeLens Vision, Event Deduplication Logic, Timeline Merging & Priority Algorithm

### Community 4 - "Project Milestones & Planning"
Cohesion: 0.67
Nodes (3): Clean Architecture Principles, Backend Core (Django), Phase 1: Core Foundation

### Community 5 - "Workspace Agent Customizations"
Cohesion: 0.67
Nodes (3): BaseAIProvider, SyncEventService, Low-Level Design (LLD): LifeLens

### Community 6 - "Workspace Agents Config"
Cohesion: 0.67
Nodes (3): High-Level Design (HLD): LifeLens, Database Schema: LifeLens, Synchronization Engine Design: LifeLens

## Knowledge Gaps
- **28 isolated node(s):** `AI Prompter Rules: LifeLens`, `AI Prompter Rules: LifeLens`, `API Contract: LifeLens`, `Authentication & Security Design: LifeLens`, `Changelog: LifeLens` (+23 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LifeLens: Personal Life Analytics Platform` connect `Low-Level Backend Design` to `Core System Specifications`, `High-Level Sync & Database Design`, `Workspace Agent Customizations`, `Workspace Agents Config`, `Community 7`?**
  _High betweenness centrality (0.365) - this node is a cross-community bridge._
- **Why does `Implementation Plan: LifeLens` connect `Core System Specifications` to `Low-Level Backend Design`, `High-Level Sync & Database Design`?**
  _High betweenness centrality (0.231) - this node is a cross-community bridge._
- **Why does `AI Rules Documentation` connect `High-Level Sync & Database Design` to `Low-Level Backend Design`?**
  _High betweenness centrality (0.098) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `AI Prompter Rules: LifeLens` (e.g. with `AI Engine App` and `AI Rules Documentation`) actually correct?**
  _`AI Prompter Rules: LifeLens` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AI Prompter Rules: LifeLens`, `AI Prompter Rules: LifeLens`, `API Contract: LifeLens` to the rest of the system?**
  _31 weakly-connected nodes found - possible documentation gaps or missing edges._