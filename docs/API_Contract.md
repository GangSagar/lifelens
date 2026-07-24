# API Contract: LifeLens

## Table of Contents
1. [General Specifications](#1-general-specifications)
2. [Authentication Endpoints](#2-authentication-endpoints)
3. [Bucket Endpoints](#3-bucket-endpoints)
4. [Sync Engine / Ingestion Endpoints](#4-sync-engine--ingestion-endpoints)
5. [Analytics Endpoints](#5-analytics-endpoints)
6. [AI Insights Endpoints](#6-ai-insights-endpoints)
7. [Error Handling & Schema Standard](#7-error-handling--schema-standard)

---

## 1. General Specifications

*   **Base URL**: `https://api.lifelens.local/api/v1` (Local) / `https://lifelens-backend.onrender.com/api/v1` (Production)
*   **Version**: `v1` (Paths prefixed with `/api/v1/`)
*   **Content Type**: `application/json`
*   **Rate Limits**:
    *   Ingestion sync: 30 requests per minute per IP / API Key.
    *   Dashboard queries: 60 requests per minute per User.

---

## 2. Authentication Endpoints

### 2.1 Get API Keys List
*   **URL**: `/auth/keys/`
*   **Method**: `GET`
*   **Headers**: `Authorization: Bearer <Clerk_JWT>`
*   **Response**: `200 OK`
    ```json
    [
      {
        "id": "e45db0be-7e6e-4ad2-a39c-755716df145a",
        "name": "Dev Laptop Ubuntu",
        "prefix": "ll_live_9a8f",
        "created_at": "2026-07-05T10:12:00Z",
        "expires_at": "2027-07-05T10:12:00Z",
        "is_active": true
      }
    ]
    ```

### 2.2 Create API Key
*   **URL**: `/auth/keys/`
*   **Method**: `POST`
*   **Headers**: `Authorization: Bearer <Clerk_JWT>`
*   **Request Body**:
    ```json
    {
      "name": "Home Desktop Windows"
    }
    ```
*   **Response**: `201 Created`
    ```json
    {
      "id": "7832fd90-bd91-4d32-8dfb-bf98dbdcf92a",
      "name": "Home Desktop Windows",
      "prefix": "ll_live_bb81",
      "secret_key": "ll_live_bb817823f9823f...73289fd", // ONLY displayed once
      "created_at": "2026-07-05T10:15:30Z",
      "expires_at": "2027-07-05T10:15:30Z"
    }
    ```

---

## 3. Bucket Endpoints

### 3.1 Register Bucket
*   **URL**: `/activity/buckets/`
*   **Method**: `POST`
*   **Headers**: `Authorization: Bearer <Clerk_JWT>` or `Authorization: Bearer <API_Key>`
*   **Request Body**:
    ```json
    {
      "client_id": "aw-watcher-window_dev-laptop",
      "type": "window",
      "hostname": "dev-laptop",
      "client_name": "aw-watcher-window-v0.12.0",
      "metadata": {
        "os": "ubuntu",
        "version": "22.04"
      }
    }
    ```
*   **Response**: `201 Created`
    ```json
    {
      "id": "1a2b3c4d-5e6f-7a8b-9c0d-1e2f3a4b5c6d",
      "client_id": "aw-watcher-window_dev-laptop",
      "type": "window",
      "hostname": "dev-laptop",
      "client_name": "aw-watcher-window-v0.12.0",
      "metadata": {
        "os": "ubuntu",
        "version": "22.04"
      }
    }
    ```

---

## 4. Sync Engine / Ingestion Endpoints

### 4.1 Batch Sync Events
*   **URL**: `/sync/events/`
*   **Method**: `POST`
*   **Headers**: `Authorization: Bearer <API_Key>`
*   **Request Body**:
    ```json
    {
      "client_id": "aw-watcher-window_dev-laptop",
      "events": [
        {
          "id": "968c926a-912b-4228-a400-b98a1cfd56a3",
          "timestamp": "2026-07-05T16:00:00.000Z",
          "duration": 30.5,
          "data": {
            "app": "Code",
            "title": "LLD.md - LifeLens"
          }
        },
        {
          "id": "029efd12-1200-4b2a-a9da-1fa3919e91cc",
          "timestamp": "2026-07-05T16:00:30.500Z",
          "duration": 15.0,
          "data": {
            "app": "chrome",
            "title": "Google Search - Django REST Framework"
          }
        }
      ]
    }
    ```
*   **Response**: `201 Created`
    ```json
    {
      "status": "success",
      "received": 2,
      "inserted": 2,
      "skipped": 0
    }
    ```

---

## 5. Analytics Endpoints

### 5.1 Get Top Applications
*   **URL**: `/analytics/top-apps/`
*   **Method**: `GET`
*   **Headers**: `Authorization: Bearer <Clerk_JWT>`
*   **Query Parameters**:
    *   `start`: `2026-07-05T00:00:00Z` (Required)
    *   `end`: `2026-07-05T23:59:59Z` (Required)
*   **Response**: `200 OK`
    ```json
    [
      {
        "app": "Code",
        "total_seconds": 15300,
        "percentage": 65.4
      },
      {
        "app": "chrome",
        "total_seconds": 7200,
        "percentage": 30.8
      }
    ]
    ```

---

## 6. AI Insights Endpoints

### 6.1 Get Summary by Date
*   **URL**: `/ai/summary/`
*   **Method**: `GET`
*   **Headers**: `Authorization: Bearer <Clerk_JWT>`
*   **Query Parameters**:
    *   `date`: `2026-07-05`
    *   `type`: `daily` // daily, weekly, monthly
*   **Response**: `200 OK`
    ```json
    {
      "date": "2026-07-05",
      "type": "daily",
      "summary_text": "### Today's Focus Analysis\n- **Coding Blocks**: You worked for 4.25 hours in VS Code.\n- **Observations**: Context switching increased between 10am and 11am.",
      "metrics_summary": {
        "focus_score": 82,
        "total_active_hours": 7.5
      }
    }
    ```

---

## 7. Error Handling & Schema Standard

All non-200 responses return a standardized error body structure:

### Error Payload Format
```json
{
  "error": {
    "code": "INVALID_TOKEN",
    "message": "The provided credentials are either invalid or expired.",
    "details": {
      "field": "Authorization",
      "reason": "Signature verification failed"
    }
  }
}
```

### Standard Status Codes
*   `400 Bad Request`: Payload validation failed or formatting error.
*   `401 Unauthorized`: Authentication token is missing, signature expired, or prefix mismatch.
*   `403 Forbidden`: Authenticated user does not possess privileges to access bucket or events.
*   `429 Too Many Requests`: Rate limit threshold crossed.
