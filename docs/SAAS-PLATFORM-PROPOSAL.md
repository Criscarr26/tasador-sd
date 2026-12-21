# Proposal: from appraiser to real estate SaaS platform

*Architecture and product proposal, 28 July 2026. This is a historical
document: it was written before any of it existed. Since then, part of it
has been built: the value advisor panel and the chat assistant with tool
use (`apps/web/src/lib/ai`), with an Anthropic provider and an
OpenAI-compatible one. The rest is still a proposal.*

---

## 1. Executive summary

The vision (a SaaS platform with a chatbot and proactive recommendations)
is sound and achievable. But there is **a sequencing tension that has to
be resolved before writing code**, and it is the most important point of
this document:

> **The recommendation engine that was requested needs a property
> inventory that does not exist today.** "Similar properties",
> "investment opportunities", "recently added properties" and "areas that
> fit a budget" all assume a catalog. The `listings` table is **empty**:
> the data agent has never run.

Building the recommendations interface on an empty base would produce a
product that looks good but delivers nothing, which is exactly what the
external evaluation (47/100) called the biggest strategic mistake:
*building the ecosystem before proving a product that can be monetized*.

**The good news, and the central finding of this proposal:** there is a
real, differentiating and honest intelligence layer that **can be built
today, without a single new data point and at no cost**. See §2.

---

## 2. Finding: the model can already explain itself

`GET /v1/model/params` exposes `coef`, `intercept`, `scaler_mean`,
`scaler_scale`, `numeric_features` and `sectors`. In a standardized
linear model:

```
price = intercept + Σ coef_i · (x_i − mean_i) / scale_i
```

So the **actual marginal value** of each feature is `coef_i / scale_i`,
in pesos. This means that today, without collecting anything, the
platform can answer with exact, verifiable figures:

| User question | Where the answer comes from |
|---|---|
| Why is my property worth that? | Breakdown of the prediction by feature |
| How much does a parking spot add? | `coef_parking / scale_parking` |
| How much is furnishing it worth? | `coef_furnished / scale_furnished` |
| How much does it lose to age? | `coef_age / scale_age × years` |
| What would the same property be worth in Naco? | Difference between sector coefficients |
| With a budget of RD$X, which sectors suit me? | Inverting the model by sector |

This delivers three of the requested capabilities outright (*explain the
AI's result*, *suggest improvements that raise the value* and *guide by
budget*) with three properties no alternative has: **it is free, it is
instant and it cannot hallucinate**, because these are arithmetic
operations on the deployed model, not generated text.

**Proposal: call it the "Value advisor" and make it the product's
differentiator.** An appraiser says *how much*. This says *why* and *what
to do about it*, which is exactly what a brokerage pays for.

---

## 3. Proposed architecture

### 3.1 Provider-agnostic AI layer

Explicit requirement: switch providers with minimal effort.

```
apps/web/src/lib/ai/
├── types.ts            ChatMessage, ToolCall, ToolResult, StreamChunk
├── provider.ts         interface AIProvider { chat(msgs, tools): AsyncIterable<StreamChunk> }
├── providers/
│   ├── anthropic.ts    Claude (default)
│   ├── openai.ts       GPT
│   └── ollama.ts       local models (free, for development)
├── tools/              tool definitions, provider-agnostic
└── index.ts            factory: getProvider() based on AI_PROVIDER in env
```

Design rules:
- **Keys live only on the server.** The browser talks to the app's own
  `/api/chat`, never to the provider. The CSP's `connect-src 'self'`
  stays untouched.
- **Switching providers = changing one environment variable.** The rest
  of the code (tools, prompt, UI) does not notice.
- **Ollama included from day one** so development costs nothing.

### 3.2 The chatbot does not make up prices: it uses tools

A principle the project already follows (*the model has exactly one
definition*) extended to the chatbot. **The bot never estimates from
memory**; it calls the same sources as the web app:

| Tool | What it does |
|---|---|
| `tasar_propiedad(...)` | `POST /v1/appraisals`, the same API the web app uses |
| `promedio_sector(sector)` | The model's sector averages |
| `explicar_tasacion(...)` | Breakdown by feature (§2) |
| `valor_marginal(caracteristica)` | How much each improvement adds or subtracts |
| `sectores_por_presupuesto(monto)` | Which sectors that budget reaches |
| `comparables(...)` | *(phase 2, needs an inventory)* |

Benefit: a chatbot answer and the result card **can never contradict each
other**, because both come from the same endpoint. It is the same *tool
use* pattern that already drives `services/listings-agent`.

### 3.3 A two-level recommendation engine

```
RecommendationService
├── ModelStrategy       ← available TODAY, no new data, zero cost
│     value improvements · sectors by budget · position vs. sector
└── InventoryStrategy   ← needs listings with real data
      similar · opportunities · recently added · trends
```

One interface, two strategies. The second turns on when there is an
inventory, **without rewriting the first one or the UI**. That is what
avoids rebuilding the project, which is exactly what was asked.

### 3.4 What I do NOT propose building yet

As the architect, I flag what would be over-engineering at this scale,
and why:

| Ruled out for now | Reason |
|---|---|
| Microservices | A monorepo with a serverless API scales comfortably for the first few hundred customers |
| Message queue / Redis | No load justifies it; the insertion points are already defined |
| Full multi-tenancy (`org_id`) | Added when the first Agency plan exists, not before |
| Vector database / RAG | With 10 sectors and a linear model, arithmetic beats RAG on accuracy and cost |

---

## 4. What can be built today vs. what is blocked

### Today, with no new data and no cost
- **Value advisor** (§2): explanation of the appraisal, improvements that
  raise the price, sectors by budget. *The real differentiator.*
- **SEO**: per-page metadata, `sitemap.xml`, `robots.txt`, Open Graph,
  structured data. Today the site is invisible to Google.
- **Analytics**: Vercel Analytics (free) to see what visitors look at.
- **Error monitoring**: Sentry (free plan).
- **Performance**: the site already renders dynamically because of the
  CSP nonce; it can be optimized without giving up security.
- **Premium UX**: live recalculation, scenario comparison, loading states
  with real content.

### Needs the Anthropic API key (~US$5 + cents per use)
- **AI chatbot** (§3.1, §3.2).
- Note: with local Ollama, developing the chatbot costs **US$0**; the key
  is only needed for production.

### Blocked by real data (the agent has never run)
- Similar properties, investment opportunities, recently added.
- Real market trends (today they are sample placeholders in the UI).
- Property-level comparables on the map.
- **Retraining the model**: without this, the product cannot be sold
  with a straight face.

---

## 5. Real costs of operating commercially

An important finding for the business decision:

> **Vercel's Hobby plan forbids commercial use.** The moment a customer
> is charged, the project breaks the terms and Vercel can suspend it. It
> needs **Pro: US$20/month**.

| Item | Cost | When |
|---|---|---|
| Anthropic credit (data agent) | US$5 once | Now; it unblocks everything |
| Continuous collection | ~US$1-2/month | From activation |
| **Vercel Pro** | **US$20/month** | **Before the first paying customer** |
| Supabase Pro | US$25/month | When the free tier gets tight (500 MB / pause after inactivity) |
| Chatbot in production | ~US$1-5/month | With low traffic, Haiku model |
| Own domain | ~US$12/year | Before selling |
| Sentry, Analytics | US$0 | Now |

**To launch commercially: ~US$25-50/month.** This changes the pricing
math: a single customer at RD$2,000/month (~US$33) already covers the
operation.

---

## 6. Proposed sequence

Ordered by **value delivered ÷ effort**, not by technical enthusiasm.

**Phase 0 — Unblock (1.5 h, US$5)**
API key → first collection → recurrence. Without this, three of the
requested features are impossible and the model stays synthetic.

**Phase 1 — The differentiator (no cost)**
Value advisor + SEO + analytics + Sentry. This is what turns "another
appraisal form" into a product with its own judgment, and it depends on
nothing external.

**Phase 2 — Chatbot (US$0 in development with Ollama)**
Provider-agnostic layer + tools over the real API. Developed and tested
locally at no cost; only production uses credit.

**Phase 3 — With real data (weeks 2-3)**
Retrain, replace the sample placeholders with real data, turn on the
recommendation engine's `InventoryStrategy`.

**Phase 4 — Commercial (with the first customer)**
Vercel Pro, domain, terms and privacy policy, payment gateway.

---

## 7. Risks

| Risk | Severity | Mitigation |
|---|---|---|
| Building the chatbot and recommendations before the data | **High** | Phase 0 first; Phase 1 does not depend on data |
| Vercel Hobby suspended once charging starts | **High** | Move to Pro before the first charge |
| Chatbot that hallucinates prices | **High** | Tool architecture (§3.2): it never estimates from memory |
| Uncontrolled LLM cost | Medium | Message limit per plan, Haiku model, cache for frequent answers |
| Prompt injection through the chat | Medium | The bot only has read tools; none writes to the database |
| Over-engineering | Medium | §3.4: explicit list of what is not built yet |

---

## 8. Pending decision

This document is a **proposal**, not an approved plan. The concrete
question is the order of execution, in particular whether Phase 1 (value
advisor, free, no dependencies) goes before Phase 2 (chatbot, needs a
key), or whether to start with the chatbot even knowing that its most
valuable answers depend on data that does not exist yet.
