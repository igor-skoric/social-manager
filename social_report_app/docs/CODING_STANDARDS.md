# Coding Standards

> How code must be written throughout the Social Report SaaS platform.

**Status:** Active  
**Last updated:** 2026-07-03  
**Authority:** [PROJECT_RULES.md](./PROJECT_RULES.md)

This document defines implementation conventions for all contributors and tooling. It complements [ARCHITECTURE.md](./ARCHITECTURE.md) and [SECURITY.md](./SECURITY.md).

---

## Table of Contents

- [General Principles](#general-principles)
- [Project Structure](#project-structure)
- [Models](#models)
- [Views](#views)
- [Services](#services)
- [Selectors](#selectors)
- [Permissions](#permissions)
- [Background Jobs](#background-jobs)
- [Naming](#naming)
- [Database](#database)
- [Error Handling](#error-handling)
- [Performance](#performance)
- [Testing](#testing)
- [Documentation](#documentation)
- [Definition of Done](#definition-of-done)
- [Related Documentation](#related-documentation)

---

## General Principles

- Write clean, readable, and maintainable code.
- Prefer simplicity over cleverness.
- Follow the **Single Responsibility Principle**.
- Keep functions small.
- Avoid duplicated code.
- Explicit is better than implicit.

Use **English everywhere** — code, comments, docstrings, commit messages, and documentation.

---

## Project Structure

The project is organized by **Django apps**. Each app owns a bounded part of the domain.

Each app may contain:

| File / Folder | Purpose |
|---------------|---------|
| `models.py` | Data structure |
| `admin.py` | Django admin registration |
| `urls.py` | URL routing |
| `views.py` | HTTP request/response |
| `forms.py` | Form definitions |
| `permissions.py` | Authorization checks |
| `selectors.py` | Read/query logic |
| `services/` | Business logic, integrations, sync |
| `tests/` | Unit and integration tests |

**Do not create unnecessary folders.** Add structure only when an app outgrows a single file.

Shared foundations (e.g. `BaseModel`) live in `apps/core`.

---

## Models

- All primary models inherit **BaseModel**.
- **UUID** primary keys, `created_at`, `updated_at`.
- Keep models focused on **data** — fields, relationships, and minimal helpers (`__str__`, etc.).
- **Avoid business logic** inside models.
- **Never call external APIs** from models.
- Use `related_name` consistently and predictably.
- Add **indexes** where fields are filtered or ordered frequently.

See [ARCHITECTURE.md](./ARCHITECTURE.md) for domain entities and [PROJECT_RULES.md](./PROJECT_RULES.md) for database rules.

---

## Views

Views should:

- Handle HTTP requests.
- Validate input.
- Call **services** or **selectors**.
- Return responses.

Views should **not** contain business logic, query construction, or external API calls. Keep views **thin**.

---

## Services

Services contain:

- Business logic.
- External API integrations.
- Background job logic.
- Report generation.
- Synchronization logic.

Services should be **reusable** — callable from views, management commands, and background workers without duplication.

Platform-specific logic stays in dedicated service modules (e.g. Meta sync isolated from TikTok sync). See [ARCHITECTURE.md](./ARCHITECTURE.md).

---

## Selectors

Selectors are responsible for **reading data**.

Selectors should:

- Build optimized querysets.
- Apply **permissions** and company scope.
- Use `select_related` and `prefetch_related`.
- **Never modify data** — writes belong in services.

One selector per use case or resource family is preferable to scattering queries across views.

---

## Permissions

- Permissions belong in **`permissions.py`**.
- **Never duplicate** permission checks across multiple views — centralize and reuse.
- **Always validate company ownership** before returning or mutating tenant data.
- For client-scoped users, enforce **ClientAccess** via membership role and assignments.

Critical permission checks must have tests. See [SECURITY.md](./SECURITY.md).

---

## Background Jobs

Background jobs must:

- Be **idempotent** where possible.
- **Retry safely** — no duplicate side effects on retry.
- **Log meaningful errors** — context without secrets.
- **Never duplicate work** unnecessarily — use locking or deduplication for sync and reports.

Jobs invoke **services**; they do not embed business logic inline.

---

## Naming

Use clear **English** names that match the domain.

| Entity | Description |
|--------|-------------|
| `Company` | Tenant / workspace |
| `Membership` | User–company link with role |
| `Client` | Agency client or brand |
| `ClientAccess` | User–client access grant |
| `SocialAccount` | Connected platform account |
| `MetricSnapshot` | Account-level historical metrics |
| `Post` | Synced social content |
| `PostMetricSnapshot` | Post-level historical metrics |
| `Report` | Generated report from snapshots |

**Avoid abbreviations** unless universally understood (`id`, `url`, `api`).

Files and functions: `snake_case`. Classes: `PascalCase`. Constants: `UPPER_SNAKE_CASE`.

---

## Database

- Prefer **explicit relationships** — make ownership clear in the schema.
- Use **ForeignKey** unless **ManyToMany** is truly required.
- **Avoid unnecessary nullable fields** — null should mean something intentional.
- **Store timestamps** via BaseModel (`created_at`, `updated_at`).
- **Keep migrations clean** — one logical change per migration when practical; review destructive operations.

Never overwrite historical analytics. Store snapshots. See [PROJECT_RULES.md](./PROJECT_RULES.md).

---

## Error Handling

- Raise **meaningful exceptions** — specific types where the codebase supports them.
- **Do not silently ignore errors** — log or re-raise with context.
- Provide enough information for **debugging** without exposing secrets, tokens, or stack traces to end users.

---

## Performance

- Use **`select_related`** for forward ForeignKey and OneToOne relations.
- Use **`prefetch_related`** for reverse FK and ManyToMany relations.
- **Avoid N+1 queries** — profile or inspect queries when adding list views.
- **Avoid loading unnecessary columns** — use `.only()` / `.defer()` when justified.
- **Move heavy work to background jobs** — never block page loads with sync or analytics.

Add database indexes for frequently filtered fields.

---

## Testing

- New **business logic** should be testable — prefer services over logic in views.
- **Critical permission logic** should have tests.
- **Multi-tenant isolation** must always be testable — verify company and client scoping in selectors and permissions.

Tests live in each app's `tests/` package. Name tests clearly: `test_<behavior>_<condition>`.

---

## Documentation

- **Public services** should contain concise docstrings when the interface is not self-evident.
- **Complex logic** should be documented — why, not what.
- **Avoid obvious comments** that restate the code.
- Code should **explain itself** whenever possible.

Architectural changes update [ARCHITECTURE.md](./ARCHITECTURE.md), [SECURITY.md](./SECURITY.md), and [ROADMAP.md](./ROADMAP.md) when applicable.

---

## Definition of Done

A task is complete only when:

- [ ] Code follows [PROJECT_RULES.md](./PROJECT_RULES.md)
- [ ] Code follows [ARCHITECTURE.md](./ARCHITECTURE.md)
- [ ] Migrations work (`makemigrations`, `migrate`)
- [ ] `python manage.py check` passes
- [ ] No unrelated files were modified
- [ ] Code is readable and maintainable
- [ ] Permission and tenant-scope changes have tests where required

---

## Related Documentation

| Document | Purpose |
|----------|---------|
| [PROJECT_RULES.md](./PROJECT_RULES.md) | Constitution — principles and non-negotiables |
| [ARCHITECTURE.md](./ARCHITECTURE.md) | System design and layer boundaries |
| [SECURITY.md](./SECURITY.md) | Security requirements |
| [ROADMAP.md](./ROADMAP.md) | Product direction |

---

## Revision History

| Date | Summary |
|------|---------|
| 2026-07-03 | Initial production-ready coding standards |
