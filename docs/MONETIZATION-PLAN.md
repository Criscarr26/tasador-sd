# Monetization plan

## Goal

Turn Tasador SD into a **clear, repeatable and scalable** offer for the
Dominican real estate market, starting with revenue that needs no payment
infrastructure and moving toward self-service subscriptions.

## Segments and value ladder

| Segment | What they get | Plan |
|---|---|---|
| **Individual user** (agent, owner) | Fast appraisals, personal history, monthly limit | Free → Pro |
| **Agency / brokerage** (commercial focus) | Reports by sector, market history, multiple users, aggregated insights | Agency |
| **Integrator / partner** (portal, proptech) | Use of the appraisal API, integration with their systems | Partner API |

## The plans

### Free — acquisition
- A limited number of appraisals per month (the limit is already in the database).
- Basic web app + estimate history per user.
- Goal: let agents see the value and use it every day.

### Pro — individual professional
- Higher monthly volume, longer history.
- Reports by sector.
- Priority support.

### Agency — brokerage
- Multiple users under one organization.
- Market dashboards and premium reports.
- SLA and support.

### Partner API — B2B expansion
- Access to the appraisal API with an API key and usage-based billing.
- For portals and integrators that embed appraisals in their own product.

## What is ALREADY built (not aspirational)

- **Plans and usage limits in the database** (`profiles.plan` +
  `usage_counters`), enforced by **Postgres triggers**. No client can get
  around the limit: the rule lives in the database, not in the browser.
- **RLS on every table**: each user sees only their own data; the agent's
  tables are service-role only.
- **The seed of the reports product**: the n8n `resumen-semanal` (weekly
  summary) workflow already aggregates the market by sector. It is the
  draft of the monthly report sold to agencies.

## The first revenue (no payment gateway)

**Entry product: a monthly market report by sector**, sold to brokerages
for **RD$ 2,000–5,000 per month**, paid by **bank transfer + manual
invoice**. It needs no Azul, CardNet or Stripe: it is sold as a
professional service. Technical requirement: accumulated real data (see
[SCALABILITY-ROADMAP.md](SCALABILITY-ROADMAP.md), data flywheel phase) and
the report built from `resumen-semanal`.

The order is deliberate: **validate willingness to pay before investing
in self-service billing.**

## Usage control and billing (for the self-service plans)

1. **Usage control** — already exists (triggers + `usage_counters`). It
   still has to be shown in the UI (usage counter, warning near the
   limit).
2. **Organization roles** — agency accounts with several users (an
   `org_id` column, planned in the architecture but not built yet).
3. **Payment gateway** — only for self-service Pro/Agency, from month 2
   on. Stripe is the fastest to set up; Azul and CardNet require an RNC
   (Dominican tax ID) and entry fees, so evaluate them when volume
   justifies it.
4. **Partner API** — an `api_keys` table with hashed keys + usage-based
   billing, once there is B2B demand.

## Launch recommendation

Launching in this order lowers the risk and keeps the commercial focus:

1. **A useful tool for agents** (Free/Pro) — build usage and trust.
2. **Market report for agencies** (paid by transfer) — first real
   revenue, no gateway.
3. **Self-service billing** (Pro/Agency) — once demand is proven.
4. **Partner API** — expansion, once the product has traction.

The natural upsell is the data: an appraisal is looked up once; a
**feed of bargains and a trends report** are paid for every month. That
price history is the asset that makes recurring revenue defensible.
