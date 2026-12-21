# Scalability roadmap

A realistic path from MVP to platform, without over-engineering. Each
phase builds on the previous one; nothing jumps straight to a "big
platform" from day one.

## Phase 1 — MVP (done)

- [x] Stable commercial web app in production (`apps/web`).
- [x] Inference API with a stable contract (`api/` + `apps/api`).
- [x] Model versioned by content hash.
- [x] Sign-in and per-user history (Supabase).

**Status:** live. The base of the product exists and works end to end.

## Phase 2 — Real operations (in progress)

- [x] Rate limiting by IP (with the real IP from `X-Forwarded-For`).
- [x] Security headers + CSP with a per-request nonce.
- [x] RLS on every table.
- [ ] Observability (Sentry on web + API + mobile) and error alerts.
- [x] Availability monitoring: the production watch checks the API and
  the web app every six hours. Its database check needs two repository
  secrets (see the README).
- [ ] Verify the database backups.

**Goal:** a production failure gets detected and handled instead of going
unnoticed.

## Phase 3 — Monetization (foundation ready)

- [x] Plans and usage limits in the database, enforced by triggers.
- [ ] Show usage control in the UI (counter, limit warning).
- [ ] Monthly market report by sector (first revenue, no gateway).
- [ ] Self-service billing (Stripe) for Pro/Agency.

**Goal:** first recurring revenue. See
[MONETIZATION-PLAN.md](MONETIZATION-PLAN.md).

## Phase 4 — Data flywheel (built, being activated)

The engine that turns usage into a defensible asset:

- [x] Agent that collects real listings (`services/listings-agent`), with
  sitemap discovery, a queue and responsible collection.
- [x] Price history: a trigger snapshots every price change
  (`listing_prices`), the trends index nobody else has.
- [x] Product automation (`services/n8n`): bargain alerts, ingestion
  monitor, weekly market summary.
- [ ] Scheduled recurring collection (outside n8n: cron or GitHub
  Actions).
- [ ] Retrain the model on real data and publish it (clients pick up the
  new version on their own).

**Goal:** the model improves with use, and the price history becomes the
competitive moat. Every week of ingestion is history that cannot be
recovered later, which is why this phase starts early.

## Phase 5 — Commercial scale (multi-tenant)

- [ ] Organization accounts (`org_id`). The natural tenant in the
  Dominican market is the brokerage with several agents. The
  architecture already allows for it; it gets built once the Agency plan
  has demand.
- [ ] Market dashboards per customer.
- [ ] Partner API (`api_keys` with hashed keys, usage-based billing).
- [ ] Business metrics (activation, retention, usage by plan).

**Goal:** serve several organizations on the same base, without
rewriting the product.

## Scalability principles

- **Horizontal scaling of the API** — it is serverless and stateless, so
  it scales by itself. The rate limit is best-effort per instance
  (documented); a hard shared limit (Redis/Upstash) gets added when
  traffic demands it.
- **Model versioning** — the content hash already allows retraining and
  rolling out without touching the clients.
- **No infrastructure ahead of time** — no Redis, dedicated queues or
  Kubernetes until a paying customer justifies it. The insertion points
  are defined; the complexity is deferred.

## Recommendation

Do not turn the project into a big platform from the start. Grow it from
a solid base: a useful product, a versioned model, a stable API and a
data system that improves with use. The order of the phases is the
lowest-risk path to a real business.
