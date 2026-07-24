# Architecture Guidelines: LifeLens

## Table of Contents
1. [Clean Architecture Principles](#1-clean-architecture-principles)
2. [Architectural Boundaries](#2-architectural-boundaries)
3. [Decoupled Plugin Architecture](#3-decoupled-plugin-architecture)
4. [Dependency Injection & Inversion](#4-dependency-injection--inversion)
5. [Code Design Constraints (SOLID)](#5-code-design-constraints-solid)

---

## 1. Clean Architecture Principles

LifeLens is built using Clean Architecture concepts. The source code is organized into concentric layers where dependencies only point inward:

```mermaid
graph TD
    subgraph Entities [Core Entities Layer]
        models[Models: Event, Bucket, User]
    end

    subgraph UseCases [Use Cases / Service Layer]
        sync[SyncEventService]
        analytics[AnalyticsBuilder]
    end

    subgraph Adapters [Interface Adapters Layer]
        views[REST Controllers]
        serializers[DRF Serializers]
        ai_adapters[AI Provider Clients]
    end

    subgraph External [External Frameworks Layer]
        nextjs[Next.js App]
        neon_db[Neon PostgreSQL]
        clerk[Clerk Auth Gateway]
    end

    External --> Adapters
    Adapters --> UseCases
    UseCases --> Entities
```

*   **Rule of Dependencies**: Outer layers (External Frameworks/Database/UI) can reference inner layers, but inner layers (Entities/Use Cases) must never know anything about outer layers. For example, database queries must not bleed into core domain logic directly; they must run through repository patterns or clean entity serialization boundaries.

---

## 2. Architectural Boundaries

To avoid tight coupling:
*   **Django Views (Controllers)**: Responsible strictly for receiving HTTP payloads, verifying CORS/rate limits, executing serialization, and returning JSON. Business operations must be delegated to dedicated `Service` classes.
*   **Database Layers**: Model definitions contain simple schema schemas. Query filters are isolated inside Django `QuerySet` subclasses or repository models.
*   **Background Tasks**: Execution blocks (summaries, cleanups) are isolated in task queues (e.g. Django background tasks/Celery).

---

## 3. Decoupled Plugin Architecture

To implement Phase 1-4 integrations without polluting the core codebase, every new data source is designed as a standalone plugin subclassing a base integration definition:

```python
# Conceptual implementation structure inside core/plugins/base.py

from abc import ABC, abstractmethod

class BasePlugin(ABC):
    @property
    @abstractmethod
    def plugin_id(self) -> str:
        """Unique identifier (e.g., 'github_commit', 'vscode_activity')."""
        pass

    @abstractmethod
    def validate_payload(self, raw_payload: dict) -> bool:
        """Validates incoming payload against schema standards."""
        pass

    @abstractmethod
    def normalize(self, raw_payload: dict) -> dict:
        """Translates custom payload keys to LifeLens standard event keys."""
        pass

    @abstractmethod
    def extract_ai_features(self, normalized_event: dict) -> dict:
        """Extracts text or attributes relevant to AI engine metrics."""
        pass
```

### Plugin Boundary Rules
1.  Core database schemas do not contain plugin-specific tables. All plugin data payloads are persisted in the `Event.data` (JSONB) column.
2.  Plugin validation and translation code resides entirely inside the plugin folder. Adding a new integration requires only dropping a new plugin module folder in the plugins path and registering it in `settings.py`.

---

## 4. Dependency Injection & Inversion

Rather than importing concrete class dependencies directly:
*   **AI Engine**: Initiates using a factory model retrieving the active provider string from settings.
*   **Sync Engines**: Resolves plugin normalizers dynamically by querying the registered plugins registry using the bucket identifier prefix (e.g., `browser-extension`, `win-window`, `vscode-activity`, `obsidian-notes`, `tmux-session`, `spotify-media`, `steam-gaming`, `hardware-utilization`).

---

## 5. Code Design Constraints (SOLID)

*   **Single Responsibility Principle (SRP)**: A view class only parses request context; a serializer class only handles JSON schema validations; a service class only handles business updates.
*   **Open/Closed Principle (OCP)**: New features or activity collectors must be added via new plugins without modifying the main sync controllers.
*   **Liskov Substitution Principle (LSP)**: All AI adapters must fulfill `BaseAIProvider` definitions, ensuring swapping Gemini for Ollama does not break the summaries generator.
*   **Interface Segregation Principle (ISP)**: Custom integrations only inherit from collectors/normalizers if they ingest data, separate from AI features.
*   **Dependency Inversion Principle (DIP)**: High-level analytics engines query abstract query aggregates rather than hardcoding queries for specific database engines.
