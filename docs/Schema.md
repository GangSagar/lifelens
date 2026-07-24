# Database Schema: LifeLens

## Table of Contents
1. [Entity Relationship Diagram (ERD)](#1-entity-relationship-diagram-erd)
2. [Data Dictionary & Table Definitions](#2-data-dictionary--table-definitions)
3. [Constraints & Data Integrity](#3-constraints--data-integrity)
4. [Indexing Strategy](#4-indexing-strategy)
5. [Partitioning Strategy for Event Data](#5-partitioning-strategy-for-event-data)
6. [Migration Strategy](#6-migration-strategy)

---

## 1. Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    USERS_USER ||--o{ AUTH_PERSONALAPIKEY : generates
    USERS_USER ||--o{ ACTIVITY_BUCKET : owns
    ACTIVITY_BUCKET ||--o{ ACTIVITY_EVENT : contains
    USERS_USER ||--o{ AI_SUMMARY : generates

    USERS_USER {
        uuid id PK
        string email UK
        string username UK
        timestamp date_joined
    }

    AUTH_PERSONALAPIKEY {
        uuid id PK
        uuid user_id FK
        string name
        string prefix
        string hashed_key
        timestamp created_at
        timestamp expires_at
        boolean is_active
    }

    ACTIVITY_BUCKET {
        uuid id PK
        uuid user_id FK
        string client_id UK
        string type
        string hostname
        string client_name
        jsonb metadata
    }

    ACTIVITY_EVENT {
        uuid id PK
        uuid bucket_id FK
        timestamp timestamp
        interval duration
        jsonb data
        string data_hash UK
        timestamp created_at
    }

    AI_SUMMARY {
        uuid id PK
        uuid user_id FK
        date date
        string type
        text summary_text
        jsonb metrics_payload
        timestamp created_at
    }
```

---

## 2. Data Dictionary & Table Definitions

### Table: `users_user`
*   `id`: Primary Key (UUIDv4).
*   `email`: User's primary contact email.
*   `username`: Custom display name.
*   `date_joined`: UTC timestamp of account creation.

### Table: `auth_personalapikey`
*   `id`: Primary Key (UUIDv4).
*   `user_id`: Foreign Key pointing to `users_user.id` (ON DELETE CASCADE).
*   `name`: Label describing the API key (e.g. "Dev-Laptop-Win").
*   `prefix`: First 8 chars of API key to identify matching records on verification.
*   `hashed_key`: PBKDF2/SHA256 hash of the generated secret API token.
*   `created_at`: Creation date.
*   `expires_at`: Expiration date (defaults to 1 year from creation).
*   `is_active`: Boolean flag allowing immediate key revocation.

### Table: `activity_bucket`
*   `id`: Primary Key (UUIDv4).
*   `user_id`: Foreign Key pointing to `users_user.id` (ON DELETE CASCADE).
*   `client_id`: Unique identifier registered by sync agent (e.g., `aw-watcher-window_dev-laptop`).
*   `type`: Type of events contained (e.g., `window`, `afk`, `coding`).
*   `hostname`: Name of host client machine.
*   `client_name`: Label describing client software version.
*   `metadata`: JSONB column storing extra collector registration attributes.

### Table: `activity_event`
*   `id`: Primary Key (UUIDv4).
*   `bucket_id`: Foreign Key pointing to `activity_bucket.id` (ON DELETE CASCADE).
*   `timestamp`: Start time of the activity event (UTC).
*   `duration`: Elapsed time of this activity (Interval).
*   `data`: JSONB column containing actual activity attributes (e.g., `app`, `title`, `url`).
*   `data_hash`: Unique SHA256 signature generated from `timestamp`, `duration`, and `data` keys to prevent double-syncing (Deduplication).
*   `created_at`: Ingestion date on the server.

### Table: `ai_summary`
*   `id`: Primary Key (UUIDv4).
*   `user_id`: Foreign Key pointing to `users_user.id` (ON DELETE CASCADE).
*   `date`: Target date (or start date of week/month).
*   `type`: Summary frequency classification (`daily`, `weekly`, `monthly`).
*   `summary_text`: Generated Markdown response from the AI model.
*   `metrics_payload`: Aggregated JSON snapshots utilized to construct this summary.

---

## 3. Constraints & Data Integrity

1.  **Unique Data Hashes**: The `activity_event.data_hash` constraint prevents duplicate event uploads. If a sync cycle retries a failed chunk, the database rejects existing entries via `ON CONFLICT DO NOTHING`.
2.  **Date Spans**: Constraints ensure that event `duration` is non-negative.
3.  **Cascade Actions**: Deleting a User profile triggers cascade removal of all related API keys, buckets, events, and AI summaries.

---

## 4. Indexing Strategy

To keep query performance under 100ms:
*   **Time Series Querying**: Index on `activity_event(bucket_id, timestamp DESC)`. This is essential for dashboard timeline rendering.
*   **JSONB Querying**: GIN Index on `activity_event.data` using `jsonb_path_ops` to enable rapid searches inside application titles or browser URLs:
    ```sql
    CREATE INDEX idx_activity_event_data_gin ON activity_event USING gin (data jsonb_path_ops);
    ```
*   **API Verification**: Index on `auth_personalapikey(prefix)` for lookup during client sync events.

---

## 5. Partitioning Strategy for Event Data

Because event logs can easily accumulate millions of rows per user per year:
*   **Mechanism**: Declarative Table Partitioning by Range of `timestamp`.
*   **Interval**: Monthly partitions (e.g., `activity_event_y2026m07`).
*   **Benefit**: Old history (e.g., data from 2 years ago) can be easily archived or deleted, and range-based filters query only the partition table containing active dates, keeping indexes thin.

---

## 6. Migration Strategy

*   Use standard Django migrations (`makemigrations`, `migrate`).
*   Run database schema updates during quiet hours.
*   Ensure that any migration altering large historical tables does not execute lock-locking statements without timeout configurations (`SET statement_timeout = 10000;`).
