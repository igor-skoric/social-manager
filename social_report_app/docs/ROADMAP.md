# Roadmap

> Long-term vision and delivery plan for the Social Report SaaS platform.

**Status:** Active  
**Last updated:** 2026-07-03  
**Authority:** [PROJECT_RULES.md](./PROJECT_RULES.md)

---

## Table of Contents

- [Long-Term Vision](#long-term-vision)
- [Phase 1 — Foundation](#phase-1--foundation)
- [Phase 2 — MVP](#phase-2--mvp)
- [Phase 3 — Reporting](#phase-3--reporting)
- [Phase 4 — Multi Platform](#phase-4--multi-platform)
- [Phase 5 — Automation](#phase-5--automation)
- [Phase 6 — Enterprise](#phase-6--enterprise)
- [Related Documentation](#related-documentation)

---

## Long-Term Vision

The platform should become a **central analytics and reporting hub** for marketing agencies managing multiple clients across multiple social media platforms.

The system should **eliminate manual reporting** and provide fast, secure, historical analytics and professional client reports.

Guiding priorities: scalability, tenant isolation, snapshot-based analytics, and extensible platform integrations. See [ARCHITECTURE.md](./ARCHITECTURE.md).

---

## Phase 1 — Foundation

**Goal:** Build a solid, scalable architecture.

**Status:** In Progress

### Tasks

- [x] Project structure
- [x] Documentation
- [x] BaseModel
- [x] Authentication
- [ ] Company
- [ ] Membership
- [ ] Permissions
- [ ] Client
- [ ] ClientAccess
- [ ] Security
- [ ] Background jobs
- [x] Local & Production configuration

### Exit Criteria

- Multi-tenant domain models in place
- Permission flow enforced (User → Membership → Company → ClientAccess)
- Background job infrastructure ready for sync
- Documentation complete and aligned with implementation

---

## Phase 2 — MVP

**Goal:** A working application for agencies.

**Status:** Planned

### Features

- Connect Meta account
- Connect Instagram Business
- Connect Facebook Pages
- Synchronize accounts
- Store analytics
- Dashboard
- Charts
- Client portal
- User roles
- Manual synchronization

### Exit Criteria

- Agency can onboard a company, clients, and social accounts
- Meta data syncs into snapshot tables
- Dashboard reads from local database only
- Client users see only assigned clients

---

## Phase 3 — Reporting

**Goal:** Automated, professional client reporting from stored snapshots.

**Status:** Planned

### Features

- Monthly reports
- Weekly reports
- Daily reports
- PDF export
- Email reports
- White-label reports
- Company branding
- Historical comparisons
- Top performing content

### Exit Criteria

- Reports generated from snapshots, not live API calls
- Export and delivery workflows operational
- Branding configurable per company

---

## Phase 4 — Multi Platform

**Goal:** Expand beyond Meta to additional social and business platforms.

**Status:** Future

### Features

- TikTok
- LinkedIn
- Google Business Profile
- YouTube
- Additional Meta features

### Exit Criteria

- Each platform isolated in its own service layer
- Unified internal models (`SocialAccount`, `Post`, snapshots) regardless of source
- Sync jobs per platform with shared patterns

See [ARCHITECTURE.md](./ARCHITECTURE.md) — Future Platform Integrations.

---

## Phase 5 — Automation

**Goal:** Reduce manual work through scheduling, alerts, and intelligent summaries.

**Status:** Future

### Features

- Automatic scheduled sync
- Automatic report delivery
- Notifications
- AI-generated report summaries
- KPI alerts
- Goal tracking

### Exit Criteria

- Sync and report delivery run without manual triggers
- Users notified of meaningful events and threshold breaches

---

## Phase 6 — Enterprise

**Goal:** Commercial scale — billing, compliance, programmatic access, and enterprise identity.

**Status:** Future

### Features

- Billing
- Stripe subscriptions
- Teams
- Audit logs
- API
- Webhooks
- Public API
- SSO
- MFA
- API Keys
- Rate limiting
- Usage analytics

### Exit Criteria

- Self-serve or sales-assisted subscription flow
- Enterprise security features (SSO, MFA, audit) operational
- Public API with keys, rate limits, and webhooks documented

See [SECURITY.md](./SECURITY.md) — Future Security Features.

---

## Phase Summary

| Phase | Focus | Status |
|-------|-------|--------|
| 1 — Foundation | Architecture, auth, multi-tenancy | In Progress |
| 2 — MVP | Meta connect, sync, dashboard, client portal | Planned |
| 3 — Reporting | PDF, email, white-label, comparisons | Planned |
| 4 — Multi Platform | TikTok, LinkedIn, Google, YouTube | Future |
| 5 — Automation | Scheduled sync, alerts, AI summaries | Future |
| 6 — Enterprise | Billing, API, SSO, MFA, audit | Future |

---

## Related Documentation

| Document | Purpose |
|----------|---------|
| [PROJECT_RULES.md](./PROJECT_RULES.md) | Constitution and delivery rules |
| [ARCHITECTURE.md](./ARCHITECTURE.md) | System design and domain model |
| [CODING_STANDARDS.md](./CODING_STANDARDS.md) | Implementation conventions |
| [SECURITY.md](./SECURITY.md) | Security requirements and planned features |

---

## Revision History

| Date | Summary |
|------|---------|
| 2026-07-03 | Initial production-ready roadmap |
