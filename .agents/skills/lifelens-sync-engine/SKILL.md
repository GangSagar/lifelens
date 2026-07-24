---
name: lifelens-sync-engine
description: Technical guidelines for sync engine event deduplication, UTC timezone normalization, device offset retention, and multi-device overlap priority algorithms in LifeLens.
---

# LifeLens Sync Engine Skill

This skill defines the technical algorithms and ingestion rules for the LifeLens Sync Engine (`backend/apps/sync/`).

## Key Responsibilities

1. **Batch Ingestion**: Receive event batches from edge watchers (ActivityWatch plugins, VSCode watcher, browser extension, custom hooks).
2. **Deduplication**: Prevent duplicate logs across repeated sync requests using hash-based or UUID event identifiers (`ON CONFLICT DO NOTHING`).
3. **Timezone Normalization**: Standardize all timestamps to UTC while retaining original client device timezone offsets for local temporal analysis.
4. **Multi-Device Overlap Resolution**: Resolve conflicting active events across multiple devices using priority ranking.

## Ingestion Algorithm & Pipeline

```
[Edge Watchers / Agents]
       │ (POST /api/v1/sync/events/)
       ▼
[Sync Engine Controller] ──► Validate API Key & Scopes
       │
       ▼
[Event Deduplicator] ────► Hash/UUID check against PostgreSQL DB
       │
       ▼
[Timezone Normalizer] ───► Convert timestamp to UTC, preserve local offset
       │
       ▼
[Overlap Merger] ───────► Apply priority rules (Active User > Passive Media)
       │
       ▼
[PostgreSQL Database] ───► Bulk INSERT ON CONFLICT DO NOTHING
```

## Overlap Priority Rules

When event timelines from multiple devices overlap during the same time interval:
* **Active Focus Priority**: High-frequency user input (keyboard/mouse in VSCode/Terminal) overrides background states (e.g., video playing in background on secondary monitor).
* **Track Separation**: Maintain raw device source tracks in `Event.data` JSONB while generating a synthesized primary timeline view.

## Performance Requirements

* Ingestion endpoints must process payloads of up to 1,000 events in under 200ms.
* Database inserts must utilize bulk operations (`bulk_create` / raw SQL batch commit).
