# -*- coding: utf-8 -*-
"""Builds the project audit PDF (English edition) for Tasador SD.

Run with the rental-sd venv (has reportlab):
    python build_audit_pdf.py
Output: ../TASADOR-SD-AUDIT.pdf with cover, TOC, page numbers.
"""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

OUT = Path(__file__).resolve().parent.parent / "TASADOR-SD-AUDIT.pdf"

NAVY = colors.HexColor("#0B1121")
CARD = colors.HexColor("#141D33")
ACCENT = colors.HexColor("#0E7490")
MUTED = colors.HexColor("#475569")
LIGHT = colors.HexColor("#F1F5F9")
BORDER = colors.HexColor("#CBD5E1")

S = {
    "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=30, leading=36, textColor=NAVY),
    "subtitle": ParagraphStyle("subtitle", fontName="Helvetica", fontSize=13, leading=18, textColor=MUTED),
    "h1": ParagraphStyle("H1T", fontName="Helvetica-Bold", fontSize=17, leading=22, textColor=NAVY,
                          spaceBefore=18, spaceAfter=8),
    "h2": ParagraphStyle("H2T", fontName="Helvetica-Bold", fontSize=12.5, leading=16, textColor=ACCENT,
                          spaceBefore=12, spaceAfter=5),
    "h3": ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=10.5, leading=14, textColor=NAVY,
                          spaceBefore=8, spaceAfter=3),
    "p": ParagraphStyle("p", fontName="Helvetica", fontSize=9.5, leading=13.5, textColor=colors.HexColor("#1E293B"),
                         spaceAfter=5),
    "li": ParagraphStyle("li", fontName="Helvetica", fontSize=9.5, leading=13.5, textColor=colors.HexColor("#1E293B"),
                          leftIndent=14, bulletIndent=4, spaceAfter=2.5),
    "cell": ParagraphStyle("cell", fontName="Helvetica", fontSize=8, leading=10.5, textColor=colors.HexColor("#1E293B")),
    "cellb": ParagraphStyle("cellb", fontName="Helvetica-Bold", fontSize=8, leading=10.5, textColor=NAVY),
    "cellh": ParagraphStyle("cellh", fontName="Helvetica-Bold", fontSize=8, leading=10.5, textColor=colors.white),
    "toc1": ParagraphStyle("toc1", fontName="Helvetica-Bold", fontSize=10.5, leading=15, textColor=NAVY),
    "toc2": ParagraphStyle("toc2", fontName="Helvetica", fontSize=9.5, leading=13, leftIndent=14, textColor=MUTED),
}

story = []


def h1(text):
    story.append(Paragraph(text, S["h1"]))


def h2(text):
    story.append(Paragraph(text, S["h2"]))


def h3(text):
    story.append(Paragraph(text, S["h3"]))


def p(text):
    story.append(Paragraph(text, S["p"]))


def li(*items):
    for item in items:
        story.append(Paragraph(item, S["li"], bulletText="•"))


def sp(h=6):
    story.append(Spacer(1, h))


def table(headers, rows, widths, header_bg=NAVY):
    data = [[Paragraph(h_, S["cellh"]) for h_ in headers]]
    for row in rows:
        data.append([Paragraph(c, S["cell"]) for c in row])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("GRID", (0, 0), (-1, -1), 0.4, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(t)
    sp(6)


def kv(pairs):
    """Definition-style two-column table for task details."""
    data = [[Paragraph(f"<b>{k}</b>", S["cell"]), Paragraph(v, S["cell"])] for k, v in pairs]
    t = Table(data, colWidths=[3.4 * cm, 12.8 * cm], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.4, BORDER),
        ("BACKGROUND", (0, 0), (0, -1), LIGHT),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(t)
    sp(7)


class AuditDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            name = flowable.style.name
            if name == "H1T":
                self.notify("TOCEntry", (0, flowable.getPlainText(), self.page))
            elif name == "H2T":
                self.notify("TOCEntry", (1, flowable.getPlainText(), self.page))


def on_page(canvas, doc):
    if doc.page == 1:
        return
    canvas.saveState()
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(2 * cm, 1.15 * cm, "Tasador SD - Full product audit - v1.1 (July 2026) - English edition")
    canvas.drawRightString(A4[0] - 2 * cm, 1.15 * cm, f"Page {doc.page}")
    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(0.5)
    canvas.line(2 * cm, 1.45 * cm, A4[0] - 2 * cm, 1.45 * cm)
    canvas.restoreState()


# ============================= COVER =============================
story.append(Spacer(1, 4.2 * cm))
story.append(Paragraph("Tasador SD", S["title"]))
story.append(Spacer(1, 8))
story.append(Paragraph("Full product audit", ParagraphStyle(
    "cover2", fontName="Helvetica-Bold", fontSize=17, leading=22, textColor=ACCENT)))
story.append(Spacer(1, 22))
story.append(Paragraph(
    "Consolidation, technical and security audit, design system, security policy, roadmap and "
    "launch checklists for the rental appraisal SaaS platform for Santo Domingo, Dominican Republic.",
    S["subtitle"]))
story.append(Spacer(1, 14))
story.append(Paragraph(
    "<b>Historical snapshot.</b> This audit describes the product as of July 2026. Many tasks listed "
    "here as pending were completed later (for example, the web app and the API are both deployed on "
    "Vercel). The repository README holds the current status.", S["p"]))
story.append(Spacer(1, 20))
cover_rows = [
    ("Product", "Tasador SD - rental appraisal platform"),
    ("Main repository", "github.com/Criscarr26/tasador-sd"),
    ("Mobile client (demo)", "github.com/Criscarr26/rental-estimator-mobile"),
    ("Document version", "1.1"),
    ("Date", "8 July 2026"),
    ("This edition", "English translation, December 2026. The content matches version 1.1, except that "
                     "test account addresses and references to internal work sessions were removed."),
    ("Prepared for", "Cristian Carrera"),
    ("Classification", "Internal / presentable to investors"),
]
kv(cover_rows)
story.append(PageBreak())

# ============================= CONTENTS =============================
story.append(Paragraph("Table of contents", S["h1"]))
toc = TableOfContents()
toc.levelStyles = [S["toc1"], S["toc2"]]
story.append(toc)
story.append(PageBreak())

# ===================== 1. EXECUTIVE SUMMARY =====================
h1("1. Executive summary")
p("Tasador SD is a SaaS platform that estimates the monthly rent of properties in Santo Domingo with a "
  "machine learning model calibrated by sector. The product started as three independent projects (a "
  "Streamlit demo website, an autonomous data collection agent and a mobile app) and was unified into a "
  "single architecture with one domain contract, one inference source, identity shared between clients "
  "and a data cycle designed to improve the model with real market data.")
p("The current state is solid for a private beta: the monorepo is published with green continuous "
  "integration, the inference API reproduces the trained model's predictions exactly (verified with "
  "contract tests), web and mobile share account and history on Supabase with Row Level Security "
  "verified in production, and basic hardening (CORS with an allowlist, security headers, a CSP with no "
  "violations) is applied and tested.")
p("The gaps between the current state and a commercial launch are known and bounded: apply the database "
  "migrations, deploy the API and the web app on their free platforms, turn email confirmation back on, "
  "replace the synthetic dataset with real data (the agent is already built and paused by a business "
  "decision), add API keys for metered third-party access and integrate the payment gateway. Hardening "
  "of the public surface is already applied and verified (rate limiting by IP, CORS with an allowlist, "
  "security headers, a non-root container and database constraints). This document details every task "
  "with its priority, effort and risk.")
h2("1.1 Verdict")
p("<b>Ready for a private beta right away; ready for commercial use after completing the critical and "
  "high tasks in section 4 (total estimate: 2 to 3 weeks of part-time work).</b> The architecture does "
  "not need to be rebuilt to scale to the first few thousand users.")

# ===================== 2. CONSOLIDATION =====================
h1("2. Project consolidation (Phase 1)")
h2("2.1 Full inventory and consolidation decision")
table(
    ["Component", "Location", "Decision"],
    [
        ["tasador-sd monorepo (FastAPI API, Next.js web, core-py, agent, training, migrations)",
         "github.com/Criscarr26/tasador-sd", "<b>OFFICIAL PRODUCT.</b> All evolution happens here."],
        ["Expo mobile app (rental-estimator-mobile)", "github.com/Criscarr26/rental-estimator-mobile",
         "Official mobile client. Separate repository as a public demo; candidate to join the monorepo in v1.1."],
        ["Streamlit web app (rental-price-estimator-sd)", "rental-price-estimator-sd.streamlit.app",
         "Kept ONLY as a marketing/portfolio demo. It gets no new features."],
        ["Standalone agent (rental-listings-agent)", "github.com/Criscarr26/rental-listings-agent",
         "OBSOLETE as a line of development: the monorepo copy is the official one (it uses tasador-core "
         "and writes to Postgres). The public repository stays as a portfolio piece."],
        ["Local copies in ai-portfolio", "Local ai-portfolio folder",
         "Originals kept intact as a historical archive; do not edit."],
    ],
    [6.2 * cm, 4.6 * cm, 5.4 * cm],
)
h2("2.2 Duplicates and discarded ideas removed")
li("The prediction logic existed twice (the .pkl pipeline and a TypeScript port) and the sector list "
   "three times; today tasador-core is the only definition and the mobile port is checked against "
   "reference cases in CI.",
   "The diverging validation ranges (area 20-500 vs 20-1000 vs 15-1000; age 0-60 vs 0-80) were resolved "
   "with a documented product decision.",
   "The manual weight export to mobile was removed: training produces model_params.json in the same run.",
   "Tools evaluated and discarded earlier: Rork (a paid app generator, same Expo technology with no "
   "integration), graphify and agent-skills (they added nothing to the current workflow).",
   "Corotos as a source for the agent: discarded in v1 (it renders with JavaScript); SuperCasas is the "
   "v1 source.")
h2("2.3 Official monetizable version")
p("<b>The monetizable version is the tasador-sd monorepo + the mobile app</b>, running on a single "
  "Supabase project: the commercial web app (Next.js) and mobile (Expo) as points of sale, the inference "
  "API as the technical product (a future API plan for third parties), and the agent + retraining as a "
  "competitive data advantage. The freemium business model already has working foundations: plans in "
  "the profiles table and the free plan's monthly limit enforced by database triggers.")

# ===================== 3. ARCHITECTURE =====================
h1("3. Final system architecture")
h2("3.1 Component view")
table(
    ["Layer", "Component", "Single responsibility"],
    [
        ["Domain", "packages/core_py (tasador-core)",
         "Schema, sectors, ranges, validation, pipeline construction/prediction and weight export. "
         "Single source of truth; 9 tests including the parity contract."],
        ["Inference", "apps/api (FastAPI)",
         "POST /v1/appraisals (validation + appraisal + confidence range) and GET /v1/model/params "
         "(weights versioned by content hash). The only inference source served."],
        ["Web client", "apps/web (Next.js 16)",
         "Commercial landing page + appraiser (calls the API, never reimplements the model) + history."],
        ["Mobile client", "rental-estimator-mobile (Expo SDK 54)",
         "Field capture with on-device prediction (weights synced from the API, embedded fallback) "
         "and automatic history."],
        ["Identity and data", "Supabase (Auth + Postgres + RLS)",
         "Account shared by web and mobile; saved_estimates (history), listings (agent data), "
         "profiles/usage_counters (plans and limits). RLS on every table."],
        ["Data", "agents/listings-agent + ml/training",
         "Responsible collection of real listings (robots.txt, rate limit, budgets) into Postgres; "
         "reproducible retraining that propagates artifacts to every client."],
        ["Operations", "GitHub Actions CI + Dockerfile + docs/DEPLOY.md",
         "Contract tests and web build on every push; API container ready for HF Spaces."],
    ],
    [2.5 * cm, 5.1 * cm, 8.6 * cm],
)
h2("3.2 Data flow")
li("Appraisal: client -> POST /v1/appraisals -> validation (tasador-core) -> .pkl pipeline -> response "
   "with estimate, range +/- RMSE, sector average and model version.",
   "History: signed-in client -> insert into saved_estimates -> limits trigger (0003) counts the usage -> "
   "RLS guarantees that only the owner reads/deletes their rows.",
   "Data cycle: agent -> listings (upsert by URL, service role) -> retraining reads listings -> new "
   "versioned artifacts -> the API serves them -> mobile syncs the weights and the web calls the API.",
   "Model sync: the version is a hash of the weights' content; retraining changes the version and the "
   "clients detect it with no manual step.")
h2("3.3 Recorded architecture decisions")
li("No Redis or dedicated queues at this scale: in-memory cache in the API and a GitHub Actions cron as "
   "the agent's scheduler. The insertion points are defined for when traffic demands them.",
   "Multi-tenancy prepared, not built: the org_id column gets added when the Agency plan exists; the "
   "natural tenant in the Dominican market is the brokerage with several agents.",
   "Streamlit stays as a demo because it costs nothing to maintain and has marketing value.",
   "System fonts on web and mobile: font CDNs hang on networks with TLS inspection (an operational "
   "lesson from the development environment).")

# ===================== 4. PENDING TASKS =====================
h1("4. Pending tasks that need your action (Phase 2)")
p("A consolidated list of EVERYTHING that was marked as an action for you up to this audit. The table "
  "summarizes; below it, each task has its full detail (reason, exact steps, dependencies and the risk "
  "of not doing it). Recommended dates count from 8 July 2026.")
table(
    ["#", "Priority", "Task", "Time", "Recommended date", "Status"],
    [
        ["1", "<b>Critical</b>", "Apply migrations 0002 and 0003 in Supabase", "10 min", "This week", "Pending"],
        ["2", "<b>Critical</b>", "Deploy the API (Hugging Face Spaces)", "30-45 min", "This week", "Pending"],
        ["3", "<b>Critical</b>", "Deploy the web app (Vercel)", "20 min", "This week", "Pending"],
        ["4", "<b>Critical</b>", "Delete the Supabase test accounts", "3 min", "Today", "Pending"],
        ["5", "High", "Turn email confirmation back on (Confirm email)", "2 min", "Before real users", "Pending"],
        ["6", "High", "Point the mobile app at the deployed API", "5 min", "After task 2", "Pending"],
        ["7", "High", "Decide the monetization plan and authorize the agent run", "Decision + ~US$5", "2 weeks", "Paused (your decision)"],
        ["8", "High", "Retrain with real data and publish", "30 min", "After task 7", "Blocked by 7"],
        ["9", "High", "Create an Anthropic API key for the agent", "10 min", "With task 7", "Pending (reminder requested)"],
        ["10", "Medium", "Sentry + availability monitoring", "45 min", "Week 2", "Pending"],
        ["11", "Medium", "Own domain + update CORS/CSP", "30 min + US$10-15/year", "Week 3", "Pending"],
        ["12", "Medium", "Payment gateway (Stripe; evaluate Azul/CardNet)", "1-2 days", "Month 2", "Pending"],
        ["13", "Medium", "Real iOS distribution (EAS/TestFlight)", "2-3 h + US$99/year", "When there are mobile customers", "Pending"],
        ["14", "Medium", "Privacy policy and terms of use", "2-3 h", "Before the public beta", "Pending"],
        ["15", "Low", "Dependabot + npm audit in the repositories", "20 min", "Week 3", "Pending"],
        ["16", "Low", "Verify Supabase backups and a monthly export", "15 min", "Week 3", "Pending"],
        ["17", "Low", "Flatten the portfolio's 'Otros' folders (left over from earlier work)", "30 min", "No date", "Pending"],
    ],
    [0.7 * cm, 1.8 * cm, 7.3 * cm, 2.3 * cm, 2.6 * cm, 2.6 * cm],
)
h2("4.1 Detail of the critical and high tasks")
h3("Task 1 - Apply migrations 0002 and 0003")
kv([
    ("Reason", "Without 0002 the listings table does not exist (the agent has nowhere to write); without "
               "0003 there are no plans, usage counters or free plan limit. The RLS for those tables comes "
               "inside the migrations."),
    ("What to do", "Supabase -> SQL Editor (with the page NOT machine-translated by the browser) -> paste "
                   "and run supabase/migrations/0002_listings.sql -> Run -> repeat with "
                   "0003_plans_usage.sql. Then verify the RLS of the new tables over REST."),
    ("Dependencies", "None."),
    ("Risk of not doing it", "Freemium cannot be turned on; the agent run is blocked; any user could pile "
                             "up appraisals with no limit."),
])
h3("Task 2 - Deploy the API")
kv([
    ("Reason", "Without a public API the deployed web app cannot appraise and mobile cannot sync weights."),
    ("What to do", "Create an account on huggingface.co -> New Space -> Docker SDK -> upload the repository "
                   "(the root Dockerfile already serves on port 7860) -> under Variables set "
                   "ALLOWED_ORIGINS=https://YOUR-WEB.vercel.app -> check /health. Full guide: docs/DEPLOY.md."),
    ("Dependencies", "A Hugging Face account (free)."),
    ("Risk of not doing it", "The product only works on your machine."),
])
h3("Task 3 - Deploy the web app")
kv([
    ("Reason", "It is the commercial face of the SaaS."),
    ("What to do", "vercel.com -> New Project -> import Criscarr26/tasador-sd -> Root Directory: apps/web "
                   "(critical) -> variables NEXT_PUBLIC_API_URL, NEXT_PUBLIC_SUPABASE_URL, "
                   "NEXT_PUBLIC_SUPABASE_ANON_KEY -> Deploy."),
    ("Dependencies", "Task 2 (for the API URL)."),
    ("Risk of not doing it", "No acquisition channel and no public commercial demo."),
])
h3("Task 4 - Delete the test accounts")
kv([
    ("Reason", "Two test accounts exist with a password that was shared during development. The risk is "
               "low with RLS, but it is basic hygiene."),
    ("What to do", "Supabase -> Authentication -> Users -> delete both accounts (their saved_estimates "
                   "rows are deleted in cascade)."),
    ("Dependencies", "None."),
    ("Risk of not doing it", "Active accounts whose credentials are known outside a password manager."),
])
h3("Task 5 - Turn Confirm email back on")
kv([
    ("Reason", "It was turned off to test quickly. In production it lets anyone register other people's "
               "addresses."),
    ("What to do", "Supabase -> Authentication -> Sign In / Up -> Email -> turn on Confirm email -> Save."),
    ("Dependencies", "Do it right before opening sign-up to real users."),
    ("Risk of not doing it", "Email impersonation, account spam, damaged domain reputation."),
])
h3("Task 6 - Point the mobile app at the API")
kv([
    ("Reason", "It turns on the sync of versioned weights (today it uses the embedded fallback)."),
    ("What to do", "In the rental-estimator-mobile .env: EXPO_PUBLIC_MODEL_API_URL=https://YOUR-SPACE.hf.space "
                   "-> restart npx expo start."),
    ("Dependencies", "Task 2."),
    ("Risk of not doing it", "After a retrain, mobile would keep the old model until a new build ships."),
])
h3("Tasks 7-9 - Monetization, real data and the API key")
kv([
    ("Reason", "The current model is trained on 500 synthetic rows: honest for a demo, not enough to "
               "charge for. The agent is built and validated; its live run (~US$5) was PAUSED by your "
               "decision until the monetization plan is closed. You asked for a reminder to create the "
               "Anthropic API key before the run."),
    ("What to do", "Close the plan for recovering the cost -> create the key in console.anthropic.com "
                   "(Settings -> API Keys) and put it in agents/listings-agent/.env next to "
                   "SUPABASE_SERVICE_KEY -> python agent.py --site supercasas --target 20 --sink supabase -> "
                   "retrain (python ml/training/train.py) -> commit the artifacts -> the model version "
                   "changes on its own for every client."),
    ("Dependencies", "Tasks 1 and 2; your business decision."),
    ("Risk of not doing it", "Selling synthetically calibrated prices: a reputational and accuracy risk."),
])
h2("4.2 Notes on the rest")
li("Sentry (task 10): create a free account, one project for web and one for mobile; the API can start "
   "with the Space logs and UptimeRobot hitting /health every 5 minutes.",
   "Payments (task 12): Stripe works in USD for the Dominican Republic; for local cards in DOP evaluate "
   "Azul or CardNet (they require an RNC and a business bank account: that paperwork is yours). The "
   "anti-fraud design is in section 6.9.",
   "iOS (task 13): Apple keeps Expo Go for iOS frozen at SDK 54; for real customers use EAS Build + "
   "TestFlight with an Apple Developer account.",
   "Privacy (task 14): you store user email addresses; the public beta needs a privacy policy and terms "
   "visible on the web app.")

# ===================== 5. TECHNICAL AUDIT =====================
h1("5. Technical audit (Phase 3)")
h2("5.1 Verified strengths")
li("A single domain contract with a parity test: no client can predict differently from the model "
   "without CI failing. It is the highest-quality finding in the project.",
   "Real end-to-end verification: sign-in, appraisal of the reference case (RD$ 83,862), autosave and "
   "shared history were tested against live services, not only with mocks.",
   "Reproducibility: training with a fixed seed reproduces exact metrics (MAE 3,983 / RMSE 6,749 / R2 "
   "0.928) on the synthetic dataset.",
   "Data security in the right place: RLS in Postgres (verified: an anonymous user sees 0 rows), not in "
   "the clients.",
   "Current infrastructure cost: US$0 per month (free tiers everywhere).")
h2("5.2 Problems found, impact and solution")
table(
    ["Problem", "Why it matters / impact", "Proposed solution", "Priority"],
    [
        ["The API's public appraiser is anonymous (no account)",
         "Intentional: the landing page appraisal is the acquisition funnel and must work without signing "
         "in. The risk of compute abuse is ALREADY bounded by the rate limit by IP (60/min, configurable). "
         "Metered access for paying third parties is missing.",
         "Done: rate limit by IP. Pending (public beta): an api_keys table with hashes for third-party "
         "integrations and appraisal counts per key; /v1 already versions the API so it can evolve "
         "without breaking.",
         "<b>Medium</b> (the rate limit already mitigates; API keys before selling access)"],
        ["Model trained on synthetic data",
         "Real accuracy against the market is unknown; reputational risk when charging.",
         "Run the flywheel that is already built (tasks 7-9) and re-evaluate the metrics on a real hold-out set.",
         "<b>High</b>"],
        ["Partial observability (no error aggregation or uptime)",
         "The API already emits structured logging per request (method, path, status, latency); client "
         "error capture and availability monitoring are missing, so a failure is only noticed when a "
         "user reports it.",
         "Add Sentry (web + mobile) and UptimeRobot on /health; the API's JSON logging is already there.",
         "Medium"],
        ["The usage limit lives in saving, not in appraising",
         "The 0003 trigger counts inserts into saved_estimates; anonymous appraisals through the API do "
         "not count.",
         "When auth reaches the API, count appraisals too (a usage table per API) and unify the usage metric.",
         "Medium (together with API auth)"],
        ["Cold starts on free tiers",
         "HF Spaces/Render sleep; the first appraisal after inactivity can take 20-60 s.",
         "A periodic ping (UptimeRobot does it for free) or a tier upgrade once there is revenue.",
         "Low"],
        ["Dependencies with warnings (14 moderate npm vulnerabilities, old pip/setuptools in venvs)",
         "Maintenance debt; mostly the development chain, not the runtime.",
         "Dependabot in both repositories + npm audit fix in a controlled window + update pip/setuptools.",
         "Low"],
        ["The .pkl requires the exact scikit-learn version",
         "Loading the pipeline with another major version can fail (already pinned in CI/Docker, but it "
         "is a real constraint).",
         "Keep the 1.9.0 pin and re-serialize the model on every planned scikit-learn upgrade.",
         "Low (documented)"],
    ],
    [4.2 * cm, 5.1 * cm, 4.9 * cm, 2.0 * cm],
)
h2("5.3 Scalability")
p("The API is stateless (the model loads in memory, ~1 ms per linear regression prediction): horizontal "
  "scaling behind a load balancer is trivial. Supabase free supports the beta; the first real bottleneck "
  "will be the Postgres connection pool at around tens of thousands of active users, solvable with the "
  "Pro tier and PgBouncer (included). The web app is static/SSR on Vercel's CDN. With thousands of users "
  "there are no architectural changes; with millions, split history reads (replicas) and move rate "
  "limiting to an edge/WAF. Nothing in the current design prevents it.")
h2("5.4 Developer experience (DX)")
li("A monorepo with one-command verification per piece (unittest, npm run build, --dry-run) and CI on "
   "every push.",
   "A Windows environment with documented quirks: TLS inspection (pip --trusted-host, truststore in the "
   "agent), a .pth file to install core_py in venvs with old setuptools, and Metro as the server for "
   "screenshots.",
   "Minor debt: the venvs share purposes (rental-sd hosts the API); one dedicated venv per app once the "
   "team grows.")

# ===================== 6. SECURITY AUDIT =====================
h1("6. Security audit (Phase 5)")
p("A white-box penetration testing approach over the real code and configuration, plus preventive design "
  "for the components not built yet (payments). Status by domain and actionable findings.")
h2("6.1 Backend and injection")
li("<b>SQL/NoSQL injection: mitigated.</b> There is no raw SQL in the product; the clients use PostgREST "
   "(parameterized) and the API does not touch the database. The migrations are static DDL. As defense "
   "in depth, migration 0004 adds CHECK constraints on values in saved_estimates: even if a tampered "
   "client writes to its own rows (RLS confines it to them), it cannot insert values outside the domain.",
   "<b>RCE / deserialization: low risk.</b> The only deserialized artifact is our own .pkl, produced by "
   "the repository's training pipeline; never load models from an external source without a signature.",
   "<b>SSRF/XXE/path traversal/file upload/command injection: not applicable</b> to the API (no fetching "
   "of user URLs, no XML, no user paths, no uploads, no shell). The only component that visits URLs is "
   "the agent, covered in 6.8.")
h2("6.2 Frontend")
li("<b>XSS: low.</b> React escapes by default and dangerouslySetInnerHTML is not used. Residual: the CSP "
   "allows 'unsafe-inline' in scripts (a Next requirement without nonces). Recommended improvement: CSP "
   "nonces via Next middleware (medium priority).",
   "<b>Clickjacking: mitigated</b> (frame-ancestors 'none' + X-Frame-Options DENY, verified live).",
   "<b>CSRF: not applicable</b> because no session cookies are used: tokens live in storage and travel as "
   "Bearer. A conscious trade-off: XSS could reach the token, hence the CSP and the dependency discipline.",
   "<b>CSP: active and verified with no violations</b>, with connect-src limited exactly to Supabase and "
   "the API.")
h2("6.3 APIs, authentication and authorization")
li("Supabase Auth issues signed JWTs; data authorization is row-level RLS (verified in production for "
   "saved_estimates; listings/profiles/usage arrive with the pending migrations).",
   "<b>Status:</b> rate limiting by IP is already applied and tested (a test checks the 429 with "
   "Retry-After). The public appraiser is anonymous by design (acquisition funnel); saving to history "
   "does require a session and is confined by RLS. Pending before selling access: api_keys with hashes "
   "for third parties and counts per key; /v1 versioning already exists so the API can evolve without "
   "breaking.",
   "Secret rotation: the publishable key is public by design; the service_role key only exists in the "
   "agent's local .env (gitignored, verified). If it is ever exposed, rotate it in Supabase and update "
   "the .env.")
h2("6.4 Infrastructure")
li("HTTPS/TLS: termination managed by Vercel/HF/Supabase with automatic certificates; HSTS is already sent.",
   "Docker: python:3.11-slim image with pinned dependencies, <b>a non-root user (uid 10001) already "
   "applied</b> and a .dockerignore that keeps .env, node_modules and .git out of the build context. "
   "Remaining improvement: pin the base image by digest (low priority).",
   "Kubernetes/firewall/reverse proxy: not applicable at this scale; the platforms provide the reverse proxy.",
   "Environment variables: separated per app with .env.example; no credentials in the repositories "
   "(verified). The repository includes SECURITY.md with the disclosure process and a summary of the "
   "security model.")
h2("6.5 Database")
li("Encryption at rest and in transit: provided by Supabase (AES-256 / TLS).",
   "Permissions: anon/authenticated only see what the policies allow; listings has no policies (service "
   "role only).",
   "Backups: the free tier keeps 7 days. Action: a manual monthly export (pg_dump from the dashboard) "
   "until moving up a tier.",
   "Access auditing: the dashboard logs are enough for the beta; turn on a log drain when growing.")
h2("6.6 Personal and sensitive data")
li("Stored: email, password hash (bcrypt, managed by Supabase) and appraisal history. There is no "
   "financial data and no identity documents.",
   "The API logs do not record request bodies or tokens (verified in the code).",
   "Pending for the public beta: privacy policy, terms and self-service account deletion (the ON DELETE "
   "cascades already guarantee the complete deletion of a user's data).")
h2("6.7 Passwords and sessions")
li("Minimum policy of 6 characters (validation in the clients + Supabase). Recommendation: raise it to 8 "
   "and turn on Supabase's leaked password protection (medium priority).",
   "Tokens with automatic refresh (processLock on mobile, the official pattern); signOut available in "
   "both clients.")
h2("6.8 AI security (the agent)")
li("<b>Prompt injection (a real risk):</b> the agent reads third-party web pages; a page could contain "
   "adversarial instructions ('ignore your rules and save this price'). Mitigations already built: the "
   "ethical rules live in the tools (robots.txt, rate limit), where the model cannot skip them; "
   "save_listing validates every record against the schema and discards what is invalid; hard budgets "
   "for fetches and turns bound the economic damage; the only tool with side effects is save_listing "
   "(no shell, no files, no arbitrary network writes).",
   "Recommended reinforcements (medium): a domain allowlist in fetch_url (today any http(s) URL that "
   "robots allows), and human review of a sample of new listings before retraining.",
   "Data leakage / model poisoning: the model does not train on user data, only on validated public "
   "listings; poisoning is limited by sanity ranges, dedupe by URL and the human sampling above.",
   "Jailbreak: the agent exposes no chat to end users; the surface is limited to page content (covered "
   "above).")
h2("6.9 Payments (mandatory preventive design)")
p("There is no gateway yet; these rules are binding for the implementation:")
li("<b>Prices and plans only on the server:</b> the client never sends amounts or plan names; it sends "
   "Stripe price identifiers that you created. Prices cannot be altered from the browser.",
   "<b>Signed webhooks:</b> verify the signature (stripe-signature) and reject everything else; it is the "
   "only path that changes profiles.plan. Forging a webhook without the signing key is not possible.",
   "<b>Idempotency:</b> store the processed event.id values; a duplicated webhook (or one replayed by an "
   "attacker) does not duplicate credits or renewals.",
   "<b>Race conditions:</b> the pattern already exists in the code: counters with SELECT ... FOR UPDATE "
   "and uniqueness per period. Apply the same pattern to paid credits.",
   "<b>Premium access without paying:</b> the plan lives in profiles (RLS: users CANNOT write their own "
   "plan row; only the service role through the webhook). Limits are enforced by triggers in the "
   "database, not in the client.",
   "<b>Promotions:</b> single-use coupons tied to user_id with a unique constraint; never stackable codes "
   "without a record.",
   "<b>Refunds/chargebacks:</b> a dispute webhook downgrades the plan automatically and records the event.")

# ===================== 7. DESIGN =====================
h1("7. Design: critique and design system (Phase 4)")
h2("7.1 Critique of the current state")
p("What is already at product level: a consistent web/mobile identity (navy #0B1121 + a cyan-indigo "
  "accent), a clear type hierarchy, cards with consistent elevation, loading (skeletons), empty and error "
  "states in the main flows, and basic microinteractions (hover with elevation, bar transitions, a "
  "gradient button with a pressed state).")
p("What is missing to look like a large company:")
table(
    ["Area", "Gap", "Redesign action", "Priority"],
    [
        ["Landing page", "It sells the tool, not the business: no pricing page, testimonials/cases, FAQ or "
         "direct sign-up CTA.", "Add Pricing (3 plans), How it works (3 steps), FAQ and a footer with legal "
         "links. The appraiser becomes the demo inside the funnel.", "High (before the public beta)"],
        ["Forms", "Validation only on submit in the web app; no per-field messages.",
         "Inline validation with messages under each field and aria-invalid; disable submit only when "
         "there are errors.", "Medium"],
        ["Navigation", "Two flat pages; no dashboard.", "An app shell with a sidebar (Appraiser, History, "
         "Statistics, Account, Plan) once the user metrics dashboard exists.", "Medium (v1.0)"],
        ["Accessibility", "The contrast of the muted text (#8FA3C4 on navy) is close to the AA minimum at "
         "small sizes; the visible focus depends on the browser default.", "Raise muted one step "
         "(#9FB3D4) for text below 14 px and define a custom focus ring (2px accent outline + offset).",
         "Medium"],
        ["Microinteractions", "No page transitions and no success feedback beyond text.",
         "Confirmation toasts, entry transitions (100-150 ms, respecting prefers-reduced-motion) and an "
         "animated counter on the result price.", "Low"],
        ["Mobile", "The stepper and the bottom sheet are good; haptic feedback and pull-to-refresh in "
         "History are missing.", "expo-haptics on primary actions; RefreshControl on the list.", "Low"],
    ],
    [2.2 * cm, 5.3 * cm, 6.7 * cm, 2.0 * cm],
)
h2("7.2 Design system (official tokens)")
p("A formalization of what is already built; these values are the reference for web (CSS variables), "
  "mobile (constants/theme.ts) and any future piece:")
table(
    ["Token", "Value", "Use"],
    [
        ["--bg / background", "#0B1121", "Base background (dark-first)"],
        ["--card / card", "#141D33", "Raised surfaces"],
        ["--card-2 / cardSelected", "#1C2A4A", "Selected/hover surface"],
        ["--border", "#243252 (+ a soft 14% alpha variant)", "Borders and dividers"],
        ["--text", "#F1F5F9", "Main text"],
        ["--muted", "#8FA3C4 (raise to #9FB3D4 for small text)", "Secondary text"],
        ["--accent / gradient", "#38BDF8 -> #818CF8 (135°)", "CTAs, highlights, brand"],
        ["--success / --danger", "#34D399 / #FB7185", "States"],
        ["Typography", "System stack (Segoe UI Variable / SF Pro / Roboto)", "No external CDNs (operational decision)"],
        ["Type scale", "12 / 13.5 / 15 / 17 / 21 / 26 / 32 / 40 px (ratio ~1.25)", "Full hierarchy"],
        ["Spacing", "4 / 8 / 16 / 24 / 32 / 64 px", "One scale for web + mobile"],
        ["Radii", "10 (inputs) / 12 (buttons) / 14 (controls) / 18-24 (cards/sheets)", "Elevation through rounding"],
        ["Card shadow", "0 18px 44px rgba(2,6,23,0.38)", "The only elevation; do not stack shadows"],
        ["Component states", "default / hover / active / focus-visible / disabled / loading / error / empty",
         "Every new component defines all 8"],
    ],
    [3.6 * cm, 6.6 * cm, 6.0 * cm],
)
h2("7.3 Inventory of reusable components")
li("Existing: Card, primary (gradient) and secondary buttons, Input/Select/Stepper, SectorPicker (bottom "
   "sheet on mobile / select on web), Skeleton, EmptyState, error banner, history card, market bars, "
   "Header with session.",
   "To build in v1.0: Toast, confirmation Modal (replaces the double tap to delete), plan Badge, pricing "
   "table, Sidebar/AppShell, dashboard usage chart.",
   "Icons: Ionicons on mobile; adopt Lucide on web (same stroke style, tree-shakeable) with an 18/20 px "
   "base size and a 1.5 stroke.")

# ===================== 8. RECOMMENDATIONS =====================
h1("8. Prioritized improvement recommendations")
table(
    ["Priority", "Recommendation", "Expected result"],
    [
        ["1 - Critical", "Complete tasks 1-4 in section 4 (migrations, deploys, account hygiene).",
         "Product live on the internet with full RLS."],
        ["2 - High", "API keys (api_keys with hashes) for metered third-party access and unified appraisal "
         "counting. (Rate limiting by IP is already applied.)",
         "Freemium and B2B API access become enforceable."],
        ["3 - High", "Run the real data flywheel (agent -> retrain -> publish).",
         "Real market accuracy; an honest sales argument."],
        ["4 - High", "Business landing page (pricing, how it works, FAQ) + privacy policy.",
         "A conversion funnel and minimum compliance for the public beta."],
        ["5 - Medium", "Sentry + UptimeRobot + structured logging.", "Failures visible before a customer reports them."],
        ["6 - Medium", "Payment gateway following the rules in 6.9.", "Revenue with a minimized fraud surface."],
        ["7 - Medium", "CSP nonces, a custom focus ring, AA contrast, inline validation.",
         "Large-company quality in visible details."],
        ["8 - Low", "Dependabot, base image digest pinning, monthly database export, EAS/TestFlight.",
         "Sustained operational hygiene."],
    ],
    [2.2 * cm, 8.0 * cm, 6.0 * cm],
)

# ===================== 9. SECURITY POLICY =====================
h1("9. Security policy (Phase 6)")
p("Operational policy of Tasador SD, version 1.1 (July 2026). It applies to all of the product's code, "
  "data and infrastructure. The repository includes an operational copy in SECURITY.md with the "
  "disclosure process. Today the founder holds every role; each responsibility is delegated explicitly "
  "when the team grows.")
h2("9.1 Objectives and scope")
li("Protect user data (email, credentials, appraisal history) and the integrity of the model and its "
   "training data.",
   "Guarantee reasonable service availability and the ability to recover from incidents.",
   "Scope: the tasador-sd monorepo, the mobile repository, the Supabase project, the deployments (HF "
   "Spaces, Vercel, Expo), platform accounts and their secrets.")
h2("9.2 Roles and responsibilities")
li("Product and security owner: Cristian Carrera (approves schema changes, secrets, deployments and "
   "incident response).",
   "Every future collaborator accepts these rules before getting access; access is granted by role and "
   "with least privilege.")
h2("9.3 Access management, authentication and authorization")
li("Platform accounts (GitHub, Supabase, Vercel, HF, Anthropic) with a unique password kept in a password "
   "manager and 2FA turned on (immediate action if any is missing).",
   "End users: Supabase Auth with email confirmation in production; passwords of at least 8 characters "
   "and leaked password checks turned on.",
   "Data authorization only through RLS in Postgres; no access business rules in the clients.",
   "The API will validate Supabase JWTs for user operations and hashed api_keys for integrations.")
h2("9.4 Secrets management")
li("Committing secrets is forbidden; .env is gitignored in every repository (verified). The examples use "
   "placeholders.",
   "The service_role key only exists in the agent's local .env and in platform variables; never in "
   "clients or logs.",
   "Rotation: immediate on any suspected exposure; scheduled yearly for long-lived keys.")
h2("9.5 Secure development (SDLC) and change management")
li("Every change goes through git with green CI (contract tests + build) before deploying.",
   "Schema changes only through files in supabase/migrations, numbered and applied in order.",
   "Mandatory review (human or assisted) for changes to auth, RLS, payments or the agent.",
   "Dependencies: Dependabot on; npm audit and pip list --outdated reviewed monthly; security updates in "
   "less than 7 days.")
h2("9.6 Data protection, privacy and encryption")
li("Personal data limited to the minimum (email and history); no financial data of our own (the gateway "
   "holds it).",
   "Encryption in transit (TLS on every origin; HSTS on) and at rest (managed by Supabase).",
   "User rights: deleting an account removes its data by cascade; a public privacy policy before the "
   "open beta.",
   "Logs never contain tokens, passwords or request bodies with personal data.")
h2("9.7 Backups and disaster recovery")
li("Supabase: automatic backups (7 days on the current tier) + a manual monthly export archived locally "
   "outside OneDrive.",
   "Code: GitHub is the source; the model artifacts are versioned in the repository (full recovery with "
   "git clone + DEPLOY.md).",
   "Beta RTO target: 24 h; RPO: 24 h. A restore drill once per quarter.")
h2("9.8 Incident response")
li("Detection: Sentry/UptimeRobot/logs. Classify within 1 h: is any data compromised?",
   "Containment: rotate the affected keys, pause deployments, turn off sign-up if needed.",
   "Eradication and recovery: a patch with a test that covers the root cause; restore from backup if "
   "there is corruption.",
   "Communication: if personal data is affected, notify users within 72 h with the scope and the measures "
   "taken.",
   "A blameless post-mortem within 7 days with dated preventive actions.")
h2("9.9 Logging, monitoring and compliance")
li("Uptime check on /health every 5 min; client and server errors centralized; weekly review of the auth "
   "logs (anomalous sign-ups).",
   "Compliance: a product aimed at the Dominican Republic (Law 172-13 on personal data protection as the "
   "reference); if EU users are served, evaluate GDPR before accepting those sign-ups.")
h2("9.10 Secure deployment checklist (every release)")
li("Green CI (contracts + build) and npm audit with no new critical issues.",
   "No new secrets in the diff (git diff --stat + a search for key patterns).",
   "Migrations applied in order and RLS verified if the schema changed.",
   "Production environment variables confirmed (ALLOWED_ORIGINS, NEXT_PUBLIC_*, MODEL_DIR).",
   "Post-deploy smoke test: /health, one appraisal, one sign-in and one history read.",
   "Sentry with no new errors in the first 30 minutes.")

# ===================== 10. ROADMAP =====================
h1("10. Roadmap (Phase 7)")
table(
    ["Stage", "Content", "Estimated duration", "Exit criterion"],
    [
        ["<b>MVP</b> (completed)", "Unification, inference API, web and mobile with shared auth and "
         "history, limits in the database, CI, basic hardening.", "Done (Jul 2026)", "Everything verified "
         "end to end - met."],
        ["<b>Private beta</b>", "Critical tasks 1-4; Sentry + uptime; 5-10 invited real estate agents; "
         "weekly feedback iterations.", "2 weeks", "10 active users and 0 critical errors in 2 weeks."],
        ["<b>Public beta</b>", "Real data (flywheel), api_keys for third parties, Confirm email, business "
         "landing page, privacy/terms, own domain.", "4-6 weeks", "Open sign-up and retention metrics being "
         "collected."],
        ["<b>Version 1.0</b>", "Payments (Stripe; evaluate Azul), enforceable Pro plan, PDF export of "
         "appraisals, user dashboard, iOS TestFlight.", "8-12 weeks", "First paying customer."],
        ["<b>Future (1.x-2.0)</b>", "Agency multi-tenancy (org_id), public API with keys for third parties, "
         "more cities (Santiago), store apps, comparables from photos (vision).", "Ongoing",
         "Decide by traction, not by calendar."],
    ],
    [2.8 * cm, 8.2 * cm, 2.6 * cm, 2.6 * cm],
)

# ===================== 11. PRE-LAUNCH CHECKLIST =====================
h1("11. Pre-launch checklist (public beta)")
li("[ ] Migrations 0002 and 0003 applied and RLS verified by an external probe.",
   "[ ] API deployed with the correct ALLOWED_ORIGINS; /health monitored.",
   "[ ] Web app on Vercel with the 3 variables and the security headers served (check with curl -I).",
   "[ ] Mobile pointing at the public API; weight sync confirmed.",
   "[ ] Test accounts deleted; Confirm email on; minimum password length 8.",
   "[x] Rate limiting active in the API (done). [ ] API keys for third parties if B2B access is sold.",
   "[ ] Model retrained with real data and honest metrics published on the landing page.",
   "[ ] Privacy policy and terms published and linked from sign-up.",
   "[ ] Sentry receiving events from web and mobile; UptimeRobot active.",
   "[ ] Full end-to-end test in production (sign-in, appraisal, history, deletion).",
   "[ ] Database export archived (launch point-zero backup).")

# ===================== 12. PRODUCTION CHECKLIST =====================
h1("12. Production checklist (ongoing operations)")
li("[ ] Weekly: review Sentry, uptime, auth logs and free tier consumption.",
   "[ ] Monthly: database export; npm audit / pip outdated; review cost if a tier nears its limit.",
   "[ ] Every release: the full secure deployment checklist (section 9.10).",
   "[ ] Quarterly: backup restore drill; rotation of long-lived keys if needed; review of this policy.",
   "[ ] After each retrain: check the new version in /health, compare metrics and have a person sample "
   "the listings used.",
   "[ ] On an incident: apply 9.8 and record a post-mortem in docs/.")

# ===================== 13. RISKS =====================
h1("13. Technical risks and mitigation plan")
table(
    ["Risk", "Prob.", "Impact", "Mitigation"],
    [
        ["A change in SuperCasas' HTML/robots breaks collection",
         "Medium", "No fresh data for retraining",
         "The agent reads text (not fragile selectors); alert if a run saves 0 listings; the Corotos "
         "sitemap as the v2 source."],
        ["Apple keeps Expo Go frozen (iOS distribution)",
         "High", "iOS demo limited to SDK 54",
         "Already mitigated by pinning SDK 54; for real customers, EAS Build + TestFlight (task 13)."],
        ["Abuse of the public appraisal API",
         "Low", "Costs/outage of the free tier",
         "Mitigated: rate limit by IP (60/min) + ALLOWED_ORIGINS. Low residual risk until metered B2B "
         "access with api_keys arrives."],
        ["scikit-learn version drift against the .pkl",
         "Low", "The API does not start after a careless upgrade",
         "Version pinned in CI/Docker/requirements; re-serialize the model on planned upgrades."],
        ["Dependence on free tiers (sleep, limits)",
         "Medium", "Perceived latency / interruptions",
         "Uptime ping; an upgrade budget defined (~US$45/month covers Supabase Pro + hosting) at the first "
         "recurring revenue."],
        ["Loss of the local environment (the only development machine)",
         "Low", "Days of delay",
         "Everything reproducible from GitHub + DEPLOY.md; secrets can be reissued; database backups."],
        ["A customer mistakes synthetic data for real data",
         "Medium", "Reputational",
         "The disclaimer already exists on the web app and the demo; remove it only after the real retrain."],
    ],
    [4.6 * cm, 1.4 * cm, 3.2 * cm, 7.0 * cm],
)

# ===================== 14. APPENDIX =====================
h1("14. Appendix: scope and method of this audit")
li("Sources: the full code of both repositories, the record of decisions and pending items kept in the "
   "project notes (including earlier agreements: the agent paused until the monetization plan is "
   "closed, the API key reminder, the portfolio standards), and live checks against Supabase, the local "
   "API and production builds.",
   "Limits: agreements reached outside this line of work appear here only as far as they were recorded "
   "in the project notes. The monetization plan was still open at the time; its conclusions should feed "
   "tasks 7-9 once it is closed.",
   "This document is regenerated with docs/audit/build_audit_pdf.py; keep it versioned together with the code.")

doc = AuditDoc(
    str(OUT), pagesize=A4,
    leftMargin=2 * cm, rightMargin=2 * cm, topMargin=2 * cm, bottomMargin=2 * cm,
    title="Tasador SD - Full product audit",
    author="Cristian Carrera",
)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
doc.addPageTemplates([PageTemplate(id="main", frames=[frame], onPage=on_page)])
doc.multiBuild(story)
print(f"OK: {OUT}")
