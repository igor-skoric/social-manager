# Architecture

> System design and structural decisions for the Social Report SaaS platform.

**Status:** Active  
**Last updated:** 2026-07-03  
**Authority:** [PROJECT_RULES.md](./PROJECT_RULES.md)

---

## Table of Contents

- [System Overview](#system-overview)
- [Core Domain Structure](#core-domain-structure)
- [Data Flow](#data-flow)
- [Permission Flow](#permission-flow)
- [Application Layers](#application-layers)
- [Background Jobs](#background-jobs)
- [Future Platform Integrations](#future-platform-integrations)
- [Architecture Rules](#architecture-rules)
- [Related Documentation](#related-documentation)

---

## System Overview

This is a **multi-tenant Django SaaS platform** for social media analytics and automated client reporting.

Agencies and companies use a centralized dashboard to connect social media accounts, synchronize analytics, generate reports, and share them with clients.

**Key design decision:** the dashboard reads from the **local database**, not directly from external APIs. External platforms are accessed only through sync services and background jobs. This keeps page loads fast, reduces API rate-limit risk, and preserves historical data.

---

## Core Domain Structure

### User

- Authentication identity only.
- May belong to multiple companies.
- **No** `company` or `role` field on the model.

### Company

- Tenant / workspace.
- Owns clients, social accounts, metrics, and reports.

### Membership

- Connects **User** and **Company**.
- Stores the user's role within a company.

| Role | Purpose |
|------|---------|
| `owner` | Full control of the company workspace |
| `admin` | Manage users, clients, and integrations |
| `member` | Standard internal user |
| `client_viewer` | External or limited user scoped to assigned clients |

### Client

- Belongs to **Company**.
- Represents an agency client or brand.

### ClientAccess

- Connects **User** to **Client**.
- Used when client users or employees should access only selected clients.

### SocialAccount

- Belongs to **Client**.
- Represents Instagram, Facebook, and future platforms.
- Stores platform identifiers and connection status.

### MetricSnapshot

- Historical account-level analytics.
- Stores daily, weekly, or monthly snapshots.

### Post

- Social media content stored from API sync.

### PostMetricSnapshot

- Historical post-level analytics.

### Report

- Generated from stored snapshots, **not** live API calls.

### Entity Relationships (Summary)

```
Company
 ├── Membership ── User
 ├── Client
 │    ├── ClientAccess ── User
 │    ├── SocialAccount
 │    │    ├── MetricSnapshot
 │    │    └── Post
 │    │         └── PostMetricSnapshot
 │    └── Report
```

---

## Data Flow

External data enters the system through sync pipelines and is served to users from the database.

```
External API
    → Sync Service
    → Background Job
    → Database Snapshot Tables
    → Dashboard
    → Report Export
```

1. **Sync Service** fetches data from external platforms (Meta, etc.).
2. **Background Job** runs the sync on a schedule or on demand.
3. **Snapshot tables** persist account- and post-level metrics over time.
4. **Dashboard** reads snapshots for display.
5. **Report Export** builds output from stored data.

---

## Permission Flow

Every request is authorized before data is queried or returned.

```
Request
    → Authenticated User
    → Company Membership
    → ClientAccess (when required)
    → Scoped Queryset
    → Response
```

1. Identify the authenticated user.
2. Resolve company context via **Membership** and role.
3. For `client_viewer` or scoped users, enforce **ClientAccess**.
4. Apply company (and client) scope to all querysets.
5. Return only authorized data.

---

## Application Layers

Responsibilities are separated strictly. See [PROJECT_RULES.md](./PROJECT_RULES.md) for coding conventions.

| Layer | Responsibility |
|-------|----------------|
| **Views** | Thin — handle HTTP request and response only |
| **Selectors** | Read and query logic — scoped, optimized querysets |
| **Services** | Business logic, sync logic, external API calls |
| **Models** | Data structure only — no business or API logic |

External API calls belong in **services**, never in views or models.

---

## Background Jobs

Background jobs handle work that must not run during page requests.

| Job type | Examples |
|----------|----------|
| Platform sync | Meta sync, future TikTok sync |
| Reporting | Report generation |
| Analytics | Heavy calculations, snapshot aggregation |

Jobs write results to the database. The dashboard and reports consume those results.

---

## Future Platform Integrations

The architecture is designed to support additional platforms without major refactoring.

### Planned Integrations

| Platform |
|----------|
| Meta |
| Instagram |
| Facebook |
| TikTok |
| LinkedIn |
| YouTube |
| Google Business Profile |

### Integration Principles

- Each integration should implement a **common internal interface** where possible.
- Platform-specific logic must remain **isolated inside its own service layer**.
- The application should expose a **unified internal model** regardless of the external platform.

External APIs are consumed only through sync services and background jobs. Dashboard, reports, and selectors work against the normalized domain models (`SocialAccount`, `Post`, `MetricSnapshot`, etc.) — never against platform-specific response shapes.

---

## Architecture Rules

These rules are non-negotiable. Full governance is in [PROJECT_RULES.md](./PROJECT_RULES.md).

- Never query tenant data without **company scope**.
- Never call external APIs directly from dashboard pages.
- Never store analytics only as calculated frontend values.
- **Historical analytics must be stored** in snapshot tables.
- Every primary model should inherit **BaseModel** (UUID primary key, `created_at`, `updated_at`).

---

## Related Documentation

| Document | Purpose |
|----------|---------|
| [PROJECT_RULES.md](./PROJECT_RULES.md) | Constitution — principles and non-negotiables |
| [CODING_STANDARDS.md](./CODING_STANDARDS.md) | Implementation conventions |
| [SECURITY.md](./SECURITY.md) | Security requirements and practices |
| [ROADMAP.md](./ROADMAP.md) | Product direction and delivery plan |

---

## Revision History

| Date | Summary |
|------|---------|
| 2026-07-03 | Initial architecture document |
| 2026-07-03 | Added Future Platform Integrations section |
