# Project Rules

> The constitution of this project. Every contributor and every code change must follow these rules without exception.

**Status:** Active  
**Last updated:** 2026-07-03  
**Applies to:** All code, documentation, infrastructure, and review processes

---

## Table of Contents

- [Purpose](#purpose)
- [Core Principles](#core-principles)
- [Multi-Tenant Principles](#multi-tenant-principles)
- [User Access](#user-access)
- [Security Rules](#security-rules)
- [Performance Rules](#performance-rules)
- [Coding Rules](#coding-rules)
- [Database Rules](#database-rules)
- [External Integrations](#external-integrations)
- [API Design Rules](#api-design-rules)
- [Logging Rules](#logging-rules)
- [Testing Rules](#testing-rules)
- [AI Collaboration Rules](#ai-collaboration-rules)
- [Documentation Rules](#documentation-rules)
- [Before Every Code Change](#before-every-code-change)
- [Canonical Documentation](#canonical-documentation)

---

## Purpose

This project is a long-term production-ready multi-tenant SaaS platform for social media analytics and automated reporting.

The goal is to provide agencies and companies with a centralized dashboard where they can connect social media accounts, synchronize analytics, generate reports, and share them with clients.

The project must prioritize:

- **Scalability** — the platform must grow with tenants, users, and data volume without architectural rewrites.
- **Maintainability** — the codebase must remain understandable and modifiable years from now.
- **Security** — tenant isolation, access control, and data protection are non-negotiable.
- **Performance** — heavy work is deferred; reads are fast; queries are deliberate.
- **Clean architecture** — boundaries are explicit; responsibilities are separated.
- **Extensibility** — new integrations, features, and tenants must plug in without destabilizing the core.

---

## Core Principles

- Architecture comes before implementation.
- Never introduce features that violate the architecture.
- Keep the project easy to maintain for many years.
- Avoid unnecessary complexity.
- Every implementation should support future integrations.
- Prefer readability over clever code.
- Business logic must be testable.

---

## Multi-Tenant Principles

The application is fully multi-tenant.

Every business object belongs directly or indirectly to a **Company**.

Users never access global data.

Every query must be scoped by company and permissions.

---

## User Access

Users may belong to multiple companies.

Roles belong to **Membership**, not **User**.

Client users may only access clients explicitly assigned to them.

---

## Security Rules

- Never hardcode secrets.
- Never commit `.env`.
- Never expose tokens.
- Validate ownership before every read, update, and delete operation.
- Assume every request is malicious until validated.
- Use least privilege.

---

## Performance Rules

- Never calculate heavy analytics on page load.
- Use background jobs.
- Use snapshot tables.
- Always optimize ORM queries using `select_related` and `prefetch_related` where appropriate.
- Add indexes where necessary.

---

## Coding Rules

- Use English everywhere — code, comments, documentation, commit messages, and user-facing copy in the codebase.
- Keep views thin.
- Business logic belongs in **services**.
- Query logic belongs in **selectors**.
- Permissions belong in `permissions.py`.
- Do not place external API calls inside views or models.

---

## Database Rules

- All primary models inherit **BaseModel**.
- **UUID** primary keys.
- `created_at`
- `updated_at`
- Never overwrite historical analytics.
- Store historical snapshots.

---

## External Integrations

Supported integration targets:

| Platform |
|----------|
| Meta |
| Instagram |
| Facebook |
| TikTok |
| LinkedIn |
| Google |

All integrations must be isolated inside **services**. No integration logic in views, models, or templates.

---

## API Design Rules

- APIs must be RESTful.
- Use consistent naming.
- Never expose internal implementation details.
- All endpoints must validate permissions.
- Pagination is mandatory for large datasets.
- Filtering and ordering should be implemented where applicable.
- API responses should remain backward compatible whenever possible.

---

## Logging Rules

- Never log passwords.
- Never log access tokens.
- Never log refresh tokens.
- Never log sensitive user information.
- Errors should contain enough context for debugging.
- Use structured logging whenever possible.

---

## Testing Rules

- New business logic should be testable.
- Services should be unit-test friendly.
- Critical permission checks must have tests.
- Multi-tenant isolation must always be tested.

---

## AI Collaboration Rules

Cursor is an implementation assistant.

- Cursor must not redesign the architecture.
- Cursor must not introduce new libraries without approval.
- Cursor must not rename models or folders unless requested.
- Cursor must not refactor unrelated code.
- Cursor should implement only the requested scope.
- When uncertain, prefer asking rather than assuming.

All architectural decisions are documented in [ARCHITECTURE.md](./ARCHITECTURE.md) and [PROJECT_RULES.md](./PROJECT_RULES.md).

---

## Documentation Rules

Any architectural change must update the following documents when applicable:

| Document | Update when |
|----------|-------------|
| [ARCHITECTURE.md](./ARCHITECTURE.md) | Structure, boundaries, data flow, or deployment changes |
| [SECURITY.md](./SECURITY.md) | Auth, permissions, data handling, or threat surface changes |
| [ROADMAP.md](./ROADMAP.md) | Scope, priorities, phases, or milestone changes |

See also [CODING_STANDARDS.md](./CODING_STANDARDS.md) for implementation conventions.

---

## Before Every Code Change

Cursor and all contributors must:

1. **Read** [PROJECT_RULES.md](./PROJECT_RULES.md).
2. **Preserve** existing behavior unless a change is explicitly requested otherwise.
3. **Explain** which files will be modified before making changes.
4. **Avoid** unnecessary refactoring — minimize scope to what the task requires.
5. **Run** the following when applicable:

   ```bash
   python manage.py check
   python manage.py makemigrations
   python manage.py migrate
   ```

---

## Canonical Documentation

This document is the highest authority for project governance. In case of conflict, these rules take precedence over ad-hoc decisions.

| Document | Role |
|----------|------|
| [PROJECT_RULES.md](./PROJECT_RULES.md) | Constitution — governance, principles, non-negotiables |
| [ARCHITECTURE.md](./ARCHITECTURE.md) | System design and structural decisions |
| [CODING_STANDARDS.md](./CODING_STANDARDS.md) | Implementation conventions |
| [SECURITY.md](./SECURITY.md) | Security requirements and practices |
| [ROADMAP.md](./ROADMAP.md) | Product direction and delivery plan |

---

## Revision History

| Date | Author | Summary |
|------|--------|---------|
| 2026-07-03 | — | Initial production-ready constitution |
| 2026-07-03 | — | Added API Design, Logging, Testing, and AI Collaboration rules |
