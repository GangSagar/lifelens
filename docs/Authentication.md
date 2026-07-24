# Authentication & Security Design: LifeLens

## Table of Contents
1. [Authentication Architecture](#1-authentication-architecture)
2. [User Auth Flow (Neon Auth / Clerk)](#2-user-auth-flow-neon-auth--clerk)
3. [Collector Auth Flow (API Keys)](#3-collector-auth-flow-api-keys)
4. [JWKS Verification Logic](#4-jwks-verification-logic)
5. [Token Format & Verification Scripts](#5-token-format--verification-scripts)

---

## 1. Authentication Architecture

LifeLens divides authentication into two channels:
1.  **Dashboard Authenticator**: Uses Neon Auth (powered by Clerk) via OAuth 2.0 / JWT. This is optimized for interactive sessions in browser/mobile environments.
2.  **API Client Authenticator**: Headless background sync agents (e.g. ActivityWatch adapters) use custom API tokens to push logs, avoiding interactive login prompts.

---

## 2. User Auth Flow (Neon Auth / Clerk)

```mermaid
sequenceDiagram
    participant User
    participant Frontend as Next.js Web App
    participant Clerk as Neon Auth (Clerk Gateway)
    participant Backend as Django REST Backend

    User->>Frontend: Click login button
    Frontend->>Clerk: Redirect to Sign-In Page
    User->>Clerk: Submit Credentials / Social login
    Clerk-->>Frontend: Return session token (JWT)
    Frontend->>Backend: API Request (Authorization: Bearer <JWT>)
    Backend->>Backend: Decode & Verify signature using Clerk JWKS
    Backend-->>Frontend: Return analytics payload (200 OK)
```

---

## 3. Collector Auth Flow (API Keys)

Because CLI tools cannot complete Clerk redirections, they communicate using custom API keys:

1.  **Generation**: The user visits the settings dashboard, enters a label (e.g., `Home-Desktop`), and clicks "Generate Key".
2.  **Creation**: The server generates a random 32-character string, signs/hashes it using PBKDF2/SHA256, saves the hash in `auth_personalapikey`, and displays the plaintext key once:
    `ll_live_bb817823f9823f01bc45672abcd1234f`
3.  **Transit**: The collector saves the key locally. Every API sync request appends:
    `Authorization: Bearer ll_live_bb817823f9823f01bc45672abcd1234f`
4.  **Verification**: The Django backend extracts the prefix (`ll_live_bb81`), queries the matching record, validates that `is_active` is true, compares the hashed representation, and maps the request to the owning user profile.

---

## 4. JWKS Verification Logic

To prevent latency overhead from calling Clerk APIs on every dashboard request, the Django backend caches Clerk’s JSON Web Key Sets (JWKS) endpoints.
*   **Verification Steps**:
    1.  Parse the incoming JWT header to extract the key ID (`kid`).
    2.  Check the local memory cache for a matching public key.
    3.  If missing, fetch the active keys list from `https://<CLERK_FRONTEND_API>/.well-known/jwks.json`.
    4.  Verify the JWT signature locally using PyJWT with the matching public key.
    5.  Assert that the claims are valid (e.g., matching client ID, expiration date `exp` is in the future).

---

## 5. Token Format & Verification Scripts

### Key Properties
*   **Length**: 40 characters (Prefix `ll_live_` + 32-character hex secret).
*   **Security Level**: Keys are hashed using PBKDF2, making them unreadable even if the PostgreSQL database is compromised.
*   **Revocation**: Revoking a key is immediate by switching the `is_active` column to `false`.
