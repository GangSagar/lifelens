# Low-Level Design (LLD): LifeLens

## Table of Contents
1. [Backend Directory & Package Layout](#1-backend-directory--package-layout)
2. [Sync Engine Module Design](#2-sync-engine-module-design)
3. [AI Adapter System Design](#3-ai-adapter-system-design)
4. [Next.js Page and Route Layout](#4-nextjs-page-and-route-layout)
5. [Class & Interface Diagrams](#5-class--interface-diagrams)

---

## 1. Backend Directory & Package Layout

The Django backend follows a domain-driven architectural layout split into independent sub-apps inside the `apps` directory:

```
backend/
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── apps/
│   ├── authentication/
│   │   ├── auth_backend.py        # Custom Clerk JWKS Validator
│   │   ├── models.py              # Personal API Keys table
│   │   ├── views.py               # Token management endpoints
│   │   └── serializers.py
│   ├── activity/
│   │   ├── models.py              # Bucket, Event, RawEvent tables
│   │   ├── views.py               # Activity management queries
│   │   └── serializers.py
│   ├── sync/
│   │   ├── services.py            # Deduplicator & Normalizer engines
│   │   ├── views.py               # Event Ingestion API View
│   │   └── serializers.py         # Batch ingest payload schema
│   ├── analytics/
│   │   ├── query_service.py       # Metrics compile and aggregated query engines
│   │   └── views.py               # Chart data endpoints
│   └── ai_engine/
│       ├── providers/
│       │   ├── base.py            # Pluggable AI Client interface
│       │   ├── gemini.py          # Gemini AI Adapter
│       │   └── ollama.py          # Ollama Local Adapter
│       ├── service.py             # Prompt builder & cache service
│       └── views.py
```

---

## 2. Sync Engine Module Design

The sync process is executed via a service class containing dedicated pipelines for payload validation, timezone extraction, deduplication, and database insertion:

```python
# Conceptual implementation structure inside apps/sync/services.py

class SyncEventService:
    def __init__(self, user):
        self.user = user

    def process_ingestion_batch(self, batch_payload: dict) -> dict:
        """
        Processes a batch of event payloads from a device collector.
        1. Validate schema using Django REST Framework serializer.
        2. Resolve or create target Bucket.
        3. Iterate events, deduplicating against DB hashes.
        4. Normalize timestamps to UTC.
        5. Bulk insert new events.
        """
        pass

    def _normalize_event(self, event_data: dict) -> dict:
        """Converts local timestamps to UTC and extracts timezone offset."""
        pass

    def _deduplicate_events(self, events: list) -> list:
        """Compares incoming event UUIDs or timestamps/data hashes against existing records."""
        pass
```

---

## 3. AI Adapter System Design

To support both cloud and local AI summarizers, we introduce a pluggable provider pattern:

```python
# Conceptual implementation structure inside apps/ai_engine/providers/base.py

from abc import ABC, abstractmethod

class BaseAIProvider(ABC):
    @abstractmethod
    def generate_summary(self, aggregated_metrics: dict, prompt_template: str) -> str:
        """
        Receives aggregated JSON metrics and returns a structured markdown summary.
        """
        pass
```

---

## 4. Next.js Page and Route Layout

The React frontend organizes its routes inside the `app/` folder to leverage Next.js App Router parallel layouts and loading states:

```
frontend/
├── app/
│   ├── layout.tsx                 # Core styling root & Clerk Provider
│   ├── page.tsx                   # Public landing page
│   ├── (auth)/
│   │   ├── sign-in/page.tsx       # Clerk login
│   │   └── sign-up/page.tsx       # Clerk registration
│   └── dashboard/
│       ├── layout.tsx             # Shared Dashboard Sidebar and Navigation
│       ├── page.tsx               # Main Dashboard Grid (Daily view)
│       ├── timeline/
│       │   └── page.tsx           # Multi-device timeline Gantt component
│       ├── analytics/
│       │   └── page.tsx           # Charts, application limits, heatmaps
│       ├── focus/
│       │   └── page.tsx           # Pomodoro sessions and custom timer controls
│       └── settings/
│           └── page.tsx           # Sync client tokens & categories setup
```

---

## 5. Class & Interface Diagrams

The relationships and responsibilities of the core backend models are outlined below:

```mermaid
classDiagram
    class User {
        +UUID id
        +String username
        +String email
        +DateTime date_joined
    }

    class PersonalAPIKey {
        +UUID id
        +ForeignKey user_id
        +String name
        +String prefix
        +String hashed_key
        +DateTime created_at
        +DateTime expires_at
        +Boolean is_active
        +has_expired() Boolean
    }

    class Bucket {
        +UUID id
        +ForeignKey user_id
        +String client_id
        +String type
        +String hostname
        +String client_name
        +JSON metadata
    }

    class Event {
        +UUID id
        +ForeignKey bucket_id
        +DateTime timestamp
        +Duration duration
        +JSON data
        +String data_hash
        +DateTime created_at
    }

    User "1" --> "0..*" PersonalAPIKey : generates
    User "1" --> "0..*" Bucket : owns
    Bucket "1" --> "0..*" Event : contains
```
