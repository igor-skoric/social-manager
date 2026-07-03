# Security

> Security requirements and practices for the Social Report SaaS platform.

**Status:** Active  
**Last updated:** 2026-07-03  
**Authority:** [PROJECT_RULES.md](./PROJECT_RULES.md)

This document defines the security requirements for the Social Report SaaS platform.

Security is mandatory and must be considered **before every implementation**.

---

## Table of Contents

- [Security Goals](#security-goals)
- [Authentication](#authentication)
- [Authorization](#authorization)
- [Environment Variables](#environment-variables)
- [External API Tokens](#external-api-tokens)
- [HTTPS](#https)
- [Data Protection](#data-protection)
- [Logging](#logging)
- [Database Security](#database-security)
- [Background Jobs](#background-jobs)
- [Future Security Features](#future-security-features)
- [Security Checklist](#security-checklist)
- [Related Documentation](#related-documentation)

---

## Security Goals

The application must guarantee:

| Goal | Description |
|------|-------------|
| **Tenant isolation** | Company data is strictly separated; no cross-tenant access |
| **Confidentiality** | Sensitive data is accessible only to authorized users |
| **Integrity** | Data cannot be modified without proper authorization |
| **Availability** | The platform remains reliable under normal and adverse conditions |
| **Least privilege** | Users and services receive only the access they need |
| **Secure defaults** | Safe configuration out of the box; explicit opt-in for risk |

---

## Authentication

### Requirements

- **Django Authentication** — use the framework's built-in auth stack and session management.
- **Email as unique login** — email is the sole authentication identifier.
- **Passwords must never be stored in plain text** — only hashed values via Django's password hashers.
- **Password reset must use secure tokens** — time-limited, single-use tokens; no credentials in URLs or emails beyond the token itself.
- **Sessions must be invalidated on logout** — session data cleared server-side on sign-out.
- **Future support for MFA** — architecture must not block multi-factor authentication.

### Session Security

- Production sessions use secure, HTTP-only cookies (see [HTTPS](#https)).
- Session fixation and hijacking mitigations follow Django defaults and production hardening.

---

## Authorization

The application is **multi-tenant**. Authorization is enforced through:

```
User
    → Membership
    → Company
    → ClientAccess (when applicable)
```

See [ARCHITECTURE.md](./ARCHITECTURE.md) for the full permission flow.

### Rules

- **Never trust client-side permissions** — every check is enforced server-side.
- **Every request must validate access** — no implicit trust from URL shape or prior requests.
- **Users may never access data outside their company** — all querysets are company-scoped.
- **Client users may only access assigned clients** — enforced via **ClientAccess** and role (`client_viewer`).

Permissions belong in `permissions.py`. Critical permission checks must have tests. See [PROJECT_RULES.md](./PROJECT_RULES.md).

---

## Environment Variables

The following values must **always** come from environment variables — never hardcoded:

| Category | Examples |
|----------|----------|
| Application | `SECRET_KEY` |
| Database | Database credentials |
| Integrations | Meta, TikTok, Google credentials |
| Email | SMTP credentials |
| Infrastructure | Redis credentials |
| APIs | API secrets |

### Rules

- **Never commit `.env`** — use `.env.example` for documentation only.
- **Never expose secrets in logs** — see [Logging](#logging).

---

## External API Tokens

Access tokens for Meta, TikTok, Google, and other platforms must:

- **Never be logged**
- **Never be returned by APIs** to clients or frontends
- **Never be displayed in the UI**
- **Be stored securely** in the database or secret store
- **Be prepared for encryption at rest** — design storage so encryption can be enabled without schema redesign
- **Be refreshed when required** — handle expiry and rotation per platform rules

Token handling lives in **services**, not views or models. See [ARCHITECTURE.md](./ARCHITECTURE.md).

---

## HTTPS

Production must enforce:

| Control | Requirement |
|---------|-------------|
| **HTTPS** | All traffic encrypted in transit |
| **Secure cookies** | `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE` |
| **CSRF protection** | Enabled on all state-changing requests |
| **HSTS** | Strict transport security headers configured |
| **Secure headers** | XSS filter, content-type sniffing protection, frame options |

`DEBUG` must be disabled in production. `ALLOWED_HOSTS` must be explicitly configured.

---

## Data Protection

### Sensitive Information

The following is classified as sensitive:

- Access tokens
- Refresh tokens
- Emails
- Password hashes
- Internal identifiers (UUIDs used in authorization context)

### Rules

- **Never expose sensitive information unnecessarily** — minimize data in API responses, logs, and error messages.
- Validate ownership before every read, update, and delete operation.
- Assume every request is malicious until validated.

---

## Logging

### Never Log

- Passwords
- Tokens (access, refresh, API)
- Secrets

### Do Log

- Errors (with safe context)
- Permission failures
- Authentication events
- Sync failures

Logs should provide **enough context for debugging** without exposing confidential information. Prefer structured logging where possible. See [PROJECT_RULES.md](./PROJECT_RULES.md) — Logging Rules.

---

## Database Security

- **UUID primary keys** — all primary models inherit **BaseModel**.
- **Validate ownership before every query** — not only on writes.
- **Scope every queryset by company** — no unscoped tenant queries.
- **Add indexes** for frequently filtered fields (company, client, dates).

**Historical analytics must never be deleted accidentally** — snapshots are append-oriented; destructive operations require explicit authorization and safeguards.

---

## Background Jobs

Background workers must:

- **Validate permissions** — jobs run in tenant context with correct company scope.
- **Retry safely** — idempotent where possible; no duplicate side effects.
- **Avoid duplicate processing** — use locking or deduplication for sync and report jobs.
- **Never expose secrets in logs** — same rules as application logging.

Sync and integration logic runs in **services** triggered by jobs, never on page load.

---

## Future Security Features

Planned improvements:

| Feature | Purpose |
|---------|---------|
| MFA | Stronger account protection |
| Audit logs | Traceability of sensitive actions |
| API rate limiting | Abuse prevention |
| API keys | Programmatic access with scoped credentials |
| IP restrictions | Network-level access control |
| Device management | Session and device visibility |
| SSO | Enterprise identity provider integration |
| Webhooks signature verification | Validate inbound webhook authenticity |
| Token encryption | Encryption at rest for OAuth tokens |

---

## Security Checklist

Before every release, verify:

- [ ] No secrets committed to version control
- [ ] `DEBUG` disabled in production
- [ ] HTTPS enabled
- [ ] Secure cookies enabled
- [ ] CSRF enabled
- [ ] `ALLOWED_HOSTS` configured
- [ ] Permissions verified on new endpoints and views
- [ ] Tokens protected (not logged, not exposed in API/UI)
- [ ] Sensitive logging reviewed

---

## Related Documentation

| Document | Purpose |
|----------|---------|
| [PROJECT_RULES.md](./PROJECT_RULES.md) | Constitution — security rules and non-negotiables |
| [ARCHITECTURE.md](./ARCHITECTURE.md) | Permission flow, data layers, integrations |
| [CODING_STANDARDS.md](./CODING_STANDARDS.md) | Secure implementation conventions |
| [ROADMAP.md](./ROADMAP.md) | Security-related delivery plan |

---

## Revision History

| Date | Summary |
|------|---------|
| 2026-07-03 | Initial production-ready security document |
