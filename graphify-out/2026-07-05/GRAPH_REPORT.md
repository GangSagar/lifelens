# Graph Report - .  (2026-07-05)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 22 nodes · 22 edges · 7 communities (3 shown, 4 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- [[_COMMUNITY_Community 0|Community 0]]
- [[_COMMUNITY_Community 1|Community 1]]
- [[_COMMUNITY_Community 2|Community 2]]
- [[_COMMUNITY_Community 3|Community 3]]
- [[_COMMUNITY_Community 4|Community 4]]
- [[_COMMUNITY_Community 5|Community 5]]
- [[_COMMUNITY_Community 6|Community 6]]

## God Nodes (most connected - your core abstractions)
1. `LifeLens: Personal Life Analytics Platform` - 16 edges
2. `Low-Level Design (LLD): LifeLens` - 3 edges
3. `Synchronization Engine Design: LifeLens` - 3 edges
4. `Architecture Guidelines: LifeLens` - 2 edges
5. `High-Level Design (HLD): LifeLens` - 2 edges
6. `Implementation Plan: LifeLens` - 2 edges
7. `Database Schema: LifeLens` - 2 edges
8. `TODO Tracker: LifeLens Backlog` - 2 edges
9. `AI Prompter Rules: LifeLens` - 1 edges
10. `API Contract: LifeLens` - 1 edges

## Surprising Connections (you probably didn't know these)
- `LifeLens: Personal Life Analytics Platform` --references--> `AI Prompter Rules: LifeLens`  [EXTRACTED]
  docs/README.md → .agent/AI_Rules.md
- `LifeLens: Personal Life Analytics Platform` --references--> `Architecture Guidelines: LifeLens`  [EXTRACTED]
  docs/README.md → docs/Architecture.md
- `LifeLens: Personal Life Analytics Platform` --references--> `High-Level Design (HLD): LifeLens`  [EXTRACTED]
  docs/README.md → docs/HLD.md
- `LifeLens: Personal Life Analytics Platform` --references--> `Implementation Plan: LifeLens`  [EXTRACTED]
  docs/README.md → docs/Implementation_Plan.md
- `LifeLens: Personal Life Analytics Platform` --references--> `Database Schema: LifeLens`  [EXTRACTED]
  docs/README.md → docs/Schema.md

## Import Cycles
- None detected.

## Communities (7 total, 4 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.20
Nodes (10): AI Prompter Rules: LifeLens, API Contract: LifeLens, Authentication & Security Design: LifeLens, Changelog: LifeLens, Dashboard Interface Design: LifeLens, Deployment Guide: LifeLens, Design Guidelines: LifeLens, Product Requirements Document (PRD): LifeLens (+2 more)

### Community 1 - "Community 1"
Cohesion: 0.67
Nodes (3): BaseAIProvider, SyncEventService, Low-Level Design (LLD): LifeLens

### Community 2 - "Community 2"
Cohesion: 0.67
Nodes (3): High-Level Design (HLD): LifeLens, Database Schema: LifeLens, Synchronization Engine Design: LifeLens

## Knowledge Gaps
- **14 isolated node(s):** `AI Prompter Rules: LifeLens`, `AI Prompter Rules: LifeLens`, `AI Prompter Rules: LifeLens`, `API Contract: LifeLens`, `Authentication & Security Design: LifeLens` (+9 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LifeLens: Personal Life Analytics Platform` connect `Community 0` to `Community 1`, `Community 2`, `Community 3`, `Community 4`?**
  _High betweenness centrality (0.779) - this node is a cross-community bridge._
- **Why does `Low-Level Design (LLD): LifeLens` connect `Community 1` to `Community 0`?**
  _High betweenness centrality (0.167) - this node is a cross-community bridge._
- **Why does `Architecture Guidelines: LifeLens` connect `Community 3` to `Community 0`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Synchronization Engine Design: LifeLens` (e.g. with `High-Level Design (HLD): LifeLens` and `Database Schema: LifeLens`) actually correct?**
  _`Synchronization Engine Design: LifeLens` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `AI Prompter Rules: LifeLens`, `AI Prompter Rules: LifeLens`, `AI Prompter Rules: LifeLens` to the rest of the system?**
  _14 weakly-connected nodes found - possible documentation gaps or missing edges._