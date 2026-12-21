# Production-ready, scalable structure

## Guiding principle

The project is organized as **a product with a single face toward the
customer**, not as a set of demos or loose repositories. Each top-level
folder maps to one clear business responsibility, so that a customer, an
investor or a new developer can understand the product without reading
code.

## The four layers of the product

| Layer | Folder(s) | Business responsibility |
|---|---|---|
| **Product** | `apps/web` | The commercial face: what the customer opens and pays for |
| **Engine / contract** | `apps/api`, `api/`, `packages/core_py` | Stable inference and a single definition of the model |
| **Data flywheel** | `services/` | Real-data ingestion, validation and automation that improve the product with use |
| **Operations** | `infra/`, `supabase/`, `.github/` | Deployment, CI/CD, database and security |

## Actual repository structure

```text
tasador-sd/
├─ apps/
│  ├─ web/                     # commercial product (Next.js), the face that sells
│  └─ api/                     # inference engine (container), stable public contract
├─ api/                        # same contract, serverless build (deployed on Vercel)
├─ packages/
│  └─ core_py/                 # tasador-core: single source of the model's domain
├─ services/                   # automation and data flywheel
│  ├─ listings-agent/          # autonomous collector of real listings (Anthropic tool use)
│  └─ n8n/                     # product automation: bargain alerts, market reports
├─ ml/
│  └─ training/                # reproducible training; emits versioned artifacts
├─ supabase/
│  └─ migrations/              # formal database history (RLS, plans, price history)
├─ infra/                      # deployment, CI/CD and operations
│  ├─ README.md                # deployment topology and runbook
│  └─ ci-cd/                   # CI pipeline and quality gates
├─ docs/                       # architecture, monetization and growth
└─ README.md                   # the product's commercial narrative
```

## What changed compared with a "collection of demos"

1. **One face to the customer.** `apps/web` is the product. The Streamlit
   demo (a separate repository) stays as portfolio evidence, not as the
   face of the business. One path to value.

2. **The model is not duplicated.** All domain logic lives in
   `packages/core_py` (tasador-core). The API serves it; the web and
   mobile apps consume it. No client reimplements the model, and a parity
   test in CI guarantees it.

3. **The data flywheel is a top-level layer, not a stray script.**
   `services/` groups what turns usage into an asset: the agent that
   collects real listings and the automation (n8n) that turns them into
   alerts and sellable reports.

4. **Operations are explicit.** `infra/` documents how the product is
   deployed, how CI/CD runs and how it is operated, which is what
   separates a product from a prototype.

## Deployment constraints (why some things live where they live)

- `api/index.py`, the root `requirements.txt` and `vercel.json` **must
  stay at the root**: Vercel deploys the serverless function from there,
  and `vercel.json` includes `ml/training/models/model_params.json` in the
  bundle. Moving any of them breaks the live deployment.
- `apps/web` is a separate Vercel project with Root Directory `apps/web`.
- The root `Dockerfile` is the container build (self-hosting / HF Spaces)
  and expects that context.

These paths are documented in [infra/README.md](../infra/README.md); they
are not reorganized because the cost (breaking production) outweighs the
cosmetic benefit.

## Target state

With this structure, the project is presented and sold as:

- a **rental appraisal platform** with a clear commercial face,
- with a **stable API** and a **versioned model**,
- with a **data flywheel** that improves quality with use,
- with **plans and usage control** already in the database,
- and with a documented **growth path** (see
  [SCALABILITY-ROADMAP.md](SCALABILITY-ROADMAP.md)).
