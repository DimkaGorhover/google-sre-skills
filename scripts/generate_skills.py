#!/usr/bin/env python3
"""Generate the Google SRE Cursor skill pack from structured definitions."""

from __future__ import annotations

import json
from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / ".cursor" / "skills"

TITLE_OVERRIDES = {
    "sli-slo-design": "SLI / SLO Design",
    "ai-supports-sre": "How AI Supports SRE",
    "sre-supports-ai": "How SRE Supports AI",
    "nalsd-system-design": "NALSD — Non-Abstract Large System Design",
    "safety-engineering-stpa-cast": "Safety Engineering with STPA / CAST",
    "pager-hygiene": "Pager Hygiene",
    "chaos-engineering": "Chaos Engineering",
    "seasonal-peak-readiness": "Seasonal Peak Readiness",
}


def pretty_title(name: str) -> str:
    if name in TITLE_OVERRIDES:
        return TITLE_OVERRIDES[name]
    acronyms = {
        "sli",
        "slo",
        "slos",
        "sre",
        "ai",
        "dr",
        "stpa",
        "cast",
        "nalsd",
        "cu j",
    }
    parts = []
    for part in name.split("-"):
        if part in acronyms:
            parts.append(part.upper())
        else:
            parts.append(part.capitalize())
    return " ".join(parts)


def skill(
    name: str,
    description: str,
    domain: str,
    sources: list[str],
    when: list[str],
    principles: list[str],
    workflow: list[str],
    decisions: list[str],
    output: str,
    anti: list[str],
    related: list[str],
    urls: list[tuple[str, str]],
    extras: str = "",
) -> dict:
    return {
        "name": name,
        "description": description,
        "domain": domain,
        "sources": sources,
        "when": when,
        "principles": principles,
        "workflow": workflow,
        "decisions": decisions,
        "output": output,
        "anti": anti,
        "related": related,
        "urls": urls,
        "extras": extras,
    }


SKILLS: list[dict] = [
    # --- Foundations ---
    skill(
        name="sre-foundations",
        description=(
            "Teach and apply core Google SRE foundations: reliability as a feature, "
            "software engineering applied to operations, sociotechnical systems, and "
            "when SRE is the right model. Use when onboarding SREs, explaining what "
            "SRE is, framing reliability work, or starting a learning path."
        ),
        domain="foundations",
        sources=["SRE Book 1e Ch1–2", "SRE Book 2e Ch1–3", "Workbook Ch1"],
        when=[
            "Someone asks what SRE is or how it differs from DevOps/ops",
            "Building an SRE team charter or mission",
            "Onboarding a new SRE or reliability partner",
            "Choosing whether to adopt SRE practices",
        ],
        principles=[
            "SRE is a dedicated voice for reliability using a software-engineering approach to operations.",
            "100% is the wrong reliability target — cost and velocity trade off against perfection.",
            "Reliability is a feature with customer, CFO, engineering, and cultural value (Book 2e).",
            "Treat production as a sociotechnical system: people, process, and software together.",
            "Hierarchy of production health (Book 2e): situational awareness → continuous preparedness → infrastructure design → resilient products → emergent reliability.",
        ],
        workflow=[
            "Clarify the audience: aspiring SRE, practitioner, or leader.",
            "Define the reliability problem in user-journey terms (not infra symptoms).",
            "Map current maturity: absent → reactive → proactive → strategic → visionary.",
            "Pick one foundational practice to install first (usually SLOs + error budgets).",
            "Write a one-page charter: mission, scope, services, success metrics, values.",
            "Point learners to the Learning Path skill and the Source Map.",
        ],
        decisions=[
            "If the org has no shared reliability language → start with SLIs/SLOs, not tooling.",
            "If ops is pure ticket toil → prioritize toil measurement + automation before hiring more humans.",
            "If leadership wants 'SRE' as a rename of ops → push back; require engineering time (≥50% aspirational).",
        ],
        output=dedent(
            """\
            # SRE foundations brief
            - Audience:
            - Reliability problem (user journey):
            - Maturity today → target:
            - First practice to install:
            - Charter draft link / text:
            - Canonical docs to read next:
            """
        ),
        anti=[
            "Equating SRE with 'people who carry pagers'.",
            "Buying observability tools before defining user-facing SLIs.",
            "Copying Google org charts without Google's error-budget culture.",
        ],
        related=["value-of-reliability", "sli-slo-design", "learning-path-sre", "sre-culture"],
        urls=[
            ("SRE Book TOC", "https://sre.google/sre-book/table-of-contents/"),
            ("Workbook TOC", "https://sre.google/workbook/table-of-contents/"),
            ("SRE books hub", "https://sre.google/books/"),
            ("SRE ↔ DevOps", "https://sre.google/workbook/how-sre-relates/"),
        ],
    ),
    skill(
        name="value-of-reliability",
        description=(
            "Quantify and communicate the business value of reliability and the cost of "
            "unreliability for customers, finance, and engineering velocity. Use when "
            "pitching SRE investment, justifying error budgets, or writing exec briefs."
        ),
        domain="foundations",
        sources=["SRE Book 2e Ch2"],
        when=[
            "Executive asks for ROI of SRE / reliability work",
            "Prioritizing reliability vs feature work",
            "Explaining error budgets to product/finance",
        ],
        principles=[
            "Unreliability has direct costs, opportunity costs, toil inflation, velocity loss, and retrofit penalties.",
            "Reliability value accrues to customers, CFO, peer teams, culture, and growth — frame for the stakeholder.",
            "Early-stage orgs need lighter SRE patterns than mature platform orgs.",
            "Cost of managing atrophy compounds; postponing reliability work is rarely free.",
        ],
        workflow=[
            "Identify stakeholder (CFO, PM, Eng Dir, customer success).",
            "Collect evidence: incidents, lost revenue/time, engineer hours on toil, delayed launches.",
            "Translate into 2–3 cost categories with ranges (not fake precision).",
            "Propose a reliability investment with measurable outcome (SLO, burn, toil %).",
            "Recommend a governance mechanism (error budget policy) so spend is controlled.",
        ],
        decisions=[
            "If numbers are soft → use ranges + leading indicators (pages/week, change failure rate).",
            "If org is early-stage → argue for lightweight SLOs + on-call hygiene, not a large SRE org.",
        ],
        output=dedent(
            """\
            # Reliability value brief
            - Stakeholder:
            - User/business impact of recent unreliability:
            - Cost categories (range):
            - Proposed investment + success metric:
            - Governance (error budget / freeze rules):
            """
        ),
        anti=[
            "Claiming ROI without linking to incidents or customer impact.",
            "Using uptime marketing numbers as engineering SLOs.",
        ],
        related=["sre-foundations", "error-budget-policy", "sli-slo-design"],
        urls=[
            ("SRE books hub (2e overview)", "https://sre.google/books/"),
            ("2e announcement", "https://cloud.google.com/blog/products/devops-sre/sre-book-second-edition"),
        ],
    ),
    skill(
        name="embracing-risk",
        description=(
            "Apply Google SRE risk thinking: reliability targets below 100%, cost of "
            "reliability, and risk as a product decision. Use when setting targets, "
            "debating uptime goals, or pushing back on perfectionism."
        ),
        domain="foundations",
        sources=["SRE Book 1e Ch3", "SRE Book 2e (risk themes)"],
        when=[
            "Someone wants 100% uptime or five-nines without cost analysis",
            "Choosing an SLO target",
            "Balancing launch risk vs reliability",
        ],
        principles=[
            "Unplanned downtime budget is a resource — spend it deliberately on innovation.",
            "The cost of the next nine of reliability rises nonlinearly.",
            "Manage risk with SLOs + error budgets, not heroics.",
            "Risk tolerance differs by critical user journey; do not force one number on all paths.",
        ],
        workflow=[
            "List critical user journeys and business impact of failure.",
            "Estimate current reliability from data (≥28 days).",
            "Propose target with explicit error budget and cost of missing it.",
            "Document what happens when budget is spent (policy).",
            "Review quarterly; tighten only with evidence of user pain or contract need.",
        ],
        decisions=[
            "If target ≫ current reality → set foundational SLO near reality first.",
            "If marketing SLA ≠ eng SLO → keep both; never confuse them.",
        ],
        output=dedent(
            """\
            # Risk / target decision
            - Journey:
            - Current reliability (window):
            - Proposed SLO + budget:
            - Cost of next nine (qualitative/quantitative):
            - Policy when budget exhausted:
            """
        ),
        anti=["Chasing nines for prestige.", "One global SLO for every microservice."],
        related=["sli-slo-design", "error-budget-policy", "value-of-reliability"],
        urls=[
            ("Embracing Risk", "https://sre.google/sre-book/embracing-risk/"),
            ("Service Level Objectives", "https://sre.google/sre-book/service-level-objectives/"),
        ],
    ),
    skill(
        name="sli-slo-design",
        description=(
            "Design customer-centric SLIs and SLOs from critical user journeys using Google "
            "SRE guidance: elicit CUJs, define good/total/null events, pick measurement "
            "points, set foundational targets, and draft SLO docs. Use when creating or "
            "revising SLIs/SLOs, writing SLO docs, or choosing what to measure."
        ),
        domain="foundations",
        sources=["SRE Book 1e Ch4", "Workbook Ch2–3 + App A", "SRE Book 2e Ch8"],
        when=[
            "New service needs SLIs/SLOs",
            "Existing SLOs are ignored or always green/red",
            "Writing an SLO document",
            "Agent must elicit critical user journeys before proposing SLIs",
            "Per-customer or client-side reliability questions",
        ],
        principles=[
            "Never invent CUJs or SLIs from service names alone — elicit journeys from owners first.",
            "Prefer SLI = good_events / valid_events (0–100% scale → natural error budget).",
            "Every event is good, bad, or null (excluded). Wrong denominator = wrong signal.",
            "Measure from the user's perspective (edge / client / CUJ), then scope to the work unit that does the real job.",
            "Separate objectives: availability, latency, freshness, correctness, completeness.",
            "100% is wrong; start from data; foundational targets near current compliance before aspirational.",
            "Document clarifications and caveats (exclusions, measurement point, known blind spots).",
        ],
        workflow=[
            "STOP and run the Critical User Journey interview (extras) if CUJs are missing or vague — do not draft SLIs yet.",
            "For each CUJ: name the user, steps, success look, and user-visible failure modes.",
            "Map each failure mode to an SLI type and a measurement point (client, edge, work-span, prober, pipeline watermark).",
            "Write the SLI as a ratio with explicit good / valid / null definitions and the exact work unit scoped in.",
            "Validate columns/labels exist; sample true/false/null events against real traffic or traces.",
            "Analyze ≥28–30 days of history (scrub known anomalies / freezes); compute historical compliance.",
            "Set foundational target near compliance with small headroom (~0.5–2%); note aspirational as a follow-on.",
            "Derive error budget = 100% − SLO; choose window (commonly 28–30 days).",
            "Write SLO document (docs/templates/slo-document.md) and list open questions for owners.",
            "Wire burn-rate alerts (skill: alerting-on-slos) and error-budget policy before celebrating.",
        ],
        decisions=[
            "HTTP APIs: success = app-defined good response (often non-5xx); latency with dual thresholds (e.g. 90%/99%).",
            "Pipelines: freshness + completeness + correctness probers beat raw job success.",
            "Low volume: longer windows and/or min-request guards; expect spiky burns.",
            "If owner cannot name a CUJ → treat as discovery task; propose candidate journeys and ask them to confirm/rank.",
            "If only infra metrics exist → instrument or probe the CUJ before claiming an SLO.",
            "Per-customer SLOs (2e): only when contracts/segmentation justify complexity.",
        ],
        output=dedent(
            """\
            # SLO draft
            - Service:
            - CUJs (confirmed by):
            - Per CUJ:
              - User-visible success / failure:
              - SLI type + measurement point:
              - Good / valid / null definitions:
              - Work-unit scope:
              - Historical compliance (window):
              - Foundational SLO + headroom:
              - Error budget:
            - Exclusions / caveats:
            - Open questions for owners:
            - Alerting + policy plan:
            """
        ),
        anti=[
            "Drafting SLIs without interviewing for CUJs.",
            "CPU/disk/queue depth as proxies for user happiness.",
            "Aspirational targets far above current reality with no plan.",
            "Undefined denominators, heartbeats, or healthchecks polluting success rate.",
            "Root-receive / whole-trace SLIs when a specific work span does the job.",
            "One global SLO that hides critical journeys behind high-volume noise.",
        ],
        related=[
            "error-budget-policy",
            "alerting-on-slos",
            "composing-slos",
            "monitoring-observability",
            "chaos-engineering",
            "seasonal-peak-readiness",
        ],
        urls=[
            ("Implementing SLOs", "https://sre.google/workbook/implementing-slos/"),
            ("SLO document example", "https://sre.google/workbook/slo-document/"),
            ("Service Level Objectives", "https://sre.google/sre-book/service-level-objectives/"),
        ],
        extras=dedent(
            """\
            ## Agent rule: elicit before invent

            If the user has not confirmed critical user journeys, **ask these questions first**
            (adapt wording; do not skip). Capture answers before writing formulas.

            ### Critical User Journey interview

            1. **Who is the user?** (end customer, internal operator, partner API, batch consumer)
            2. **What is the job to be done?** One sentence: "When X, the user needs Y so that Z."
            3. **What are the steps in the happy path?** List 3–7 steps the user or client takes.
            4. **Which steps are critical vs optional?** Rank; only critical steps need SLOs first.
            5. **What does success look like to the user?** (page renders, send accepted, export ready, data fresh enough)
            6. **What failures hurt most?** Timeout, hard error, wrong data, stale data, partial completion, silent drop.
            7. **Where should we measure?** Client RUM, edge/LB, application work span, synthetic prober, pipeline watermark.
            8. **What traffic is out of scope?** Healthchecks, internal admin, canaries, retries, known test tenants.
            9. **What is peak vs typical?** Seasonality, launches, batch windows — may need separate windows or guards.
            10. **Who owns the journey and the page?** Product + eng + on-call; no owner → no SLO yet.

            Prefer 1–3 CUJs per service for v1. More journeys only after the first set is measured and alerted.

            ## SLI event semantics

            | Return | Meaning |
            |--------|---------|
            | good | Event met the user promise (counts toward compliance) |
            | bad | Event failed the promise (consumes error budget) |
            | null | Excluded from the denominator (out of scope) |

            Write the ratio as `good / (good + bad)`. Never leave null rules implicit.

            ## Canonical SLI shapes

            | Type | Example good event |
            |------|--------------------|
            | Availability | Request returns app success (not merely TCP OK) |
            | Latency | Completes under threshold T (often dual: e.g. 90% and 99%) |
            | Freshness | Read uses data younger than T |
            | Correctness | Prober expected == actual |
            | Completeness | Batch processed all eligible records |

            ## Work-unit scoping

            Anchor the SLI to the unit of work that delivers the CUJ step — not ambient traffic:

            - Prefer the operation span / handler / consumer that does the job.
            - Avoid raw root receive alone unless the service is that simple.
            - Avoid child infra spans (DB/cache/queue) as the sole SLI unless that *is* the CUJ.
            - Exclude heartbeats and probes via null rules.

            ## Foundational vs aspirational

            | Pattern | Example | Result |
            |---------|---------|--------|
            | Too much headroom | Compliance 99.9%, target 99.0% | Budget never burns; SLO ignored |
            | Foundational | Compliance 99.7%, target 99.5% | Meaningful budget; earlier signal |
            | Aspirational | Target 99.99% with 99.5% reality | Permanent red; no trust |

            Ship foundational first; track aspirational as a reliability project with a plan.

            ## Dual latency thresholds

            Workbook pattern: e.g. 90% < 400ms AND 99% < 850ms — separate budgets and burns.
            """
        ),
    ),
    skill(
        name="error-budget-policy",
        description=(
            "Draft and enforce Google-style error budget policies that balance feature "
            "velocity with reliability: freezes, postmortem triggers, and planning "
            "inputs. Use when defining what happens when an SLO is missed."
        ),
        domain="foundations",
        sources=["Workbook App B", "Workbook Ch2", "SRE Book 1e Ch3–4"],
        when=[
            "SLO exists but no consequences when burned",
            "Product wants to ship during reliability debt",
            "Writing governance for releases vs reliability",
        ],
        principles=[
            "Error budget = 1 − SLO; it is the agreed risk spend for change.",
            "Policy must be binary enough to act: e.g. halt non-P0/security changes when budget exhausted over the window.",
            "Large single-incident burns (e.g. >20% of 4-week budget) mandate postmortem + P0 action.",
            "Recurring class of outages → quarterly P0 reliability work.",
        ],
        workflow=[
            "Confirm SLOs and windows are documented and measured.",
            "Draft policy: green path (releases proceed) vs red path (freeze + reliability focus).",
            "Define exceptions (P0, security) narrowly.",
            "Define postmortem triggers and planning hooks.",
            "Get eng + product + SRE sign-off; publish next to SLO doc.",
            "Review after first freeze — refine fairness and clarity.",
        ],
        decisions=[
            "If political freeze is impossible → start with mandatory reliability allocation % instead of hard freeze, then tighten.",
            "If multiple SLOs → enact policy when ANY objective exhausts its budget.",
        ],
        output=dedent(
            """\
            # Error budget policy
            - Service + SLO window:
            - Green behavior:
            - Red behavior (freeze / focus):
            - Exceptions:
            - Postmortem triggers:
            - Quarterly planning hooks:
            - Owners / escalation:
            """
        ),
        anti=["Policy without measurement.", "Endless exceptions that empty the policy."],
        related=["sli-slo-design", "learning-from-incidents", "release-engineering"],
        urls=[
            ("Example Error Budget Policy", "https://sre.google/workbook/error-budget-policy/"),
            ("Implementing SLOs", "https://sre.google/workbook/implementing-slos/"),
        ],
    ),
    skill(
        name="composing-slos",
        description=(
            "Compose multi-service reliability mathematically: serial vs parallel "
            "dependencies, hedging, and dependency budgets. Use when deriving platform "
            "or path SLOs from dependencies."
        ),
        domain="foundations",
        sources=["SRE Book 2e Appendix E", "Workbook Ch2 (advanced)"],
        when=[
            "Service depends on many backends and needs a path SLO",
            "Debating whether dependency SLOs multiply correctly",
            "Designing hedging / parallel fanout reliability",
        ],
        principles=[
            "Serial dependencies multiply availability (roughly); many 99.9% deps destroy path reliability.",
            "Parallel with hedging can improve latency/availability — model carefully.",
            "Budget dependencies intentionally; do not assume independent failures.",
            "Prefer fewer critical deps and soft dependencies with graceful degradation.",
        ],
        workflow=[
            "Draw the CUJ dependency graph (critical vs soft).",
            "Classify edges: serial, parallel, hedged.",
            "Compute approximate path availability from component SLOs.",
            "Identify weakest links and redesign (cache, degrade, shed).",
            "Document assumptions (independence, correlated failure domains).",
        ],
        decisions=[
            "If product of deps < target → reduce critical path or raise dep SLOs / add fallbacks.",
            "If failures correlate (same zone/region) → treat as shared failure domain, not independent.",
        ],
        output=dedent(
            """\
            # Composed SLO analysis
            - CUJ path:
            - Critical deps + their SLOs:
            - Serial/parallel/hedged model:
            - Estimated path reliability:
            - Gaps vs target + mitigations:
            """
        ),
        anti=["Multiplying SLOs blindly without correlation analysis."],
        related=["sli-slo-design", "designing-for-resilience", "cascading-failures"],
        urls=[
            ("Implementing SLOs", "https://sre.google/workbook/implementing-slos/"),
            ("SRE Book 2e overview", "https://sre.google/books/"),
        ],
    ),
    skill(
        name="monitoring-observability",
        description=(
            "Design monitoring and observability the Google SRE way: four golden signals, "
            "telemetry vs analytics, OpenTelemetry, customer-centric monitoring, and "
            "value-vs-cost of data. Use when building dashboards, instrumentation plans, "
            "or observability architecture."
        ),
        domain="foundations",
        sources=["SRE Book 1e Ch6", "Workbook Ch4", "SRE Book 2e Ch9"],
        when=[
            "Greenfield instrumentation",
            "Dashboard sprawl / blind spots",
            "Choosing metrics vs logs vs traces",
            "Customer-experienced reliability measurement",
        ],
        principles=[
            "Four golden signals: latency, traffic, errors, saturation.",
            "Symptoms over causes for paging; causes for diagnosis.",
            "Observability evolves monitoring: ask new questions without new deploys when possible.",
            "Separate high-availability telemetry (pages you) from analytics telemetry (cost-sensitive).",
            "OpenTelemetry is the modern interchange; standardize thoughtfully.",
            "Cardinality and retention are first-class cost/reliability decisions.",
        ],
        workflow=[
            "List CUJs and failure modes → required signals.",
            "For each signal: metric / trace attribute / log field + owner.",
            "Define RED/USE or golden-signal dashboards per service tier.",
            "Add distributed tracing on critical path spans (not only roots).",
            "Set retention tiers; drop or sample low-value high-cardinality series.",
            "Validate with a game-day: can you diagnose last incident from telemetry alone?",
        ],
        decisions=[
            "Page on symptom SLIs; ticket on causes.",
            "If AI/ML workloads → add accelerator/utilization and nondeterministic-output aware signals (see sre-supports-ai).",
        ],
        output=dedent(
            """\
            # Observability plan
            - Service / CUJ:
            - Golden signals + sources:
            - Trace strategy:
            - Log strategy + PII concerns:
            - Dashboards (symptom vs cause):
            - Retention / cardinality budget:
            """
        ),
        anti=[
            "Paging on CPU alone.",
            "Infinite-cardinality labels (user_id on every metric).",
            "Dashboards nobody uses during incidents.",
        ],
        related=["alerting-on-slos", "anomaly-detection", "effective-troubleshooting", "ai-supports-sre"],
        urls=[
            ("Monitoring Distributed Systems", "https://sre.google/sre-book/monitoring-distributed-systems/"),
            ("Workbook Monitoring", "https://sre.google/workbook/monitoring/"),
            ("SRE on Google Cloud", "https://sre.google/cloud/"),
        ],
    ),
    skill(
        name="alerting-on-slos",
        description=(
            "Turn SLOs into actionable multi-window multi-burn-rate alerts that page on "
            "significant error-budget consumption. Use when creating burn alerts, "
            "replacing threshold spam, or tuning pages-per-shift."
        ),
        domain="foundations",
        sources=["Workbook Ch5", "SRE Book 1e Ch10"],
        when=[
            "Converting SLOs into pages",
            "Alert fatigue from static thresholds",
            "Designing fast/slow burn alerts",
        ],
        principles=[
            "Alert on significant budget burn, not every blip.",
            "Multi-window multi-burn-rate detects both fast outages and slow leaks.",
            "Good alerts: actionable, investigable, unique ownership.",
            "Ticket/queue for low urgency; page only for human-now work.",
        ],
        workflow=[
            "Confirm SLI event counts exist at alerting resolution.",
            "Choose budget window (e.g. 28d / 30d).",
            "Configure at least: fast burn (short window, high burn rate) + slow burn.",
            "Simulate against past incidents: would it have paged? false positives?",
            "Route: page vs ticket vs Slack; document runbook link in alert.",
            "Measure pages/shift; iterate until sustainable (~2/shift aspirational classic guidance — adapt to team).",
        ],
        decisions=[
            "Low-traffic services: require min volume or longer windows to avoid noise.",
            "If alert never fires and outages happen → SLI wrong or thresholds too lax.",
        ],
        output=dedent(
            """\
            # Burn-alert design
            - SLO + window:
            - Fast burn: windows + rate + notify:
            - Slow burn: windows + rate + notify:
            - Exhaustion / projection (optional):
            - Runbook URL:
            - Validation against past incidents:
            """
        ),
        anti=[
            "Threshold on raw QPS without budget context.",
            "Paging on every 5xx spike without burn math.",
        ],
        related=["sli-slo-design", "alert-noise-reduction", "on-call-excellence"],
        urls=[
            ("Alerting on SLOs", "https://sre.google/workbook/alerting-on-slos/"),
            ("Practical Alerting", "https://sre.google/sre-book/practical-alerting/"),
        ],
        extras=dedent(
            """\
            ## Mental model

            Burn rate 1 = spending budget exactly on pace for the window.
            Burn rate 14 ≈ exhaust monthly budget in ~2 days — typically page-worthy with a short confirmation window.
            Always pair long + short windows to cut flapping.
            """
        ),
    ),
    skill(
        name="alert-noise-reduction",
        description=(
            "Diagnose and reduce paging noise using SRE practices: symptom vs cause, "
            "actionability, dependency fan-in, flapping, and SLO-based alerting. Use when "
            "on-call is drowning, auditing alert health, or cutting false positives."
        ),
        domain="foundations",
        sources=["Workbook Ch5", "SRE Book 1e Ch6/10/11", "SRE Book 2e Ch10"],
        when=[
            "High pages/day with low real incidents",
            "Auto-resolve-heavy alert streams",
            "Pre-ownership noise audits",
        ],
        principles=[
            "Noise destroys response quality and retention.",
            "Every page must demand human action now; else demote.",
            "Never silence capacity/safety signals by deleting them — retune, dampen, or convert to burn-rate.",
            "Separate auto-cleared flakes from human-acked work in metrics.",
        ],
        workflow=[
            "Pull ≥28 days of pages: volume, ack/resolve times, auto-resolve rate, top titles.",
            "Classify: true positive / flake / duplicate / non-actionable / wrong owner.",
            "For top offenders: fix SLI, add hysteresis, dependency suppression, or ticket route.",
            "Introduce SLO burn alerts for user impact; demote cause alerts.",
            "Re-measure pages/shift and MTTA after 2 weeks.",
        ],
        decisions=[
            "Duplicate storms → group/dedup or suppress children when parent fires.",
            "Night flakes → confirm window / burn rate, not delete.",
        ],
        output=dedent(
            """\
            # Noise reduction plan
            - Baseline pages/day + auto-resolve %:
            - Top 10 noisy alerts + class:
            - Fixes (owner, change, ETA):
            - Target pages/shift:
            - Re-measure date:
            """
        ),
        anti=[
            "Deleting disk/capacity alarms to 'reduce noise'.",
            "Wide suppressions without expiry.",
        ],
        related=["alerting-on-slos", "on-call-excellence", "pager-hygiene"],
        urls=[
            ("Alerting on SLOs", "https://sre.google/workbook/alerting-on-slos/"),
            ("Being On-Call", "https://sre.google/sre-book/being-on-call/"),
        ],
    ),
    skill(
        name="anomaly-detection",
        description=(
            "Apply statistical and ML-aware anomaly approaches for SRE: baselines, "
            "seasonality, binomial error-rate intuition, and post-alert analysis. Use when "
            "tuning detectors, investigating weird metrics, or adding intelligent alerting."
        ),
        domain="foundations",
        sources=["SRE Book 2e Ch9 + App F/G", "Workbook Ch5"],
        when=[
            "Static thresholds fail on seasonal traffic",
            "Need principled error-rate alerting",
            "Evaluating AI/ML anomaly products",
        ],
        principles=[
            "Monitoring is an imperfect lens; cardinality and noise bound what you can see.",
            "Error rates: use statistical confidence (binomial) especially on low volume.",
            "Latency alerting has dedicated math — do not treat like error rates.",
            "AI detectors need human-defined impact; anomaly ≠ incident.",
            "Prefer detect → triage → confirm user impact via SLI before paging.",
        ],
        workflow=[
            "Characterize metric: volume, seasonality, heavy tails, deployment correlation.",
            "Choose method: burn-rate (preferred for SLIs), seasonal baseline, or change-point.",
            "Backtest on known incidents + quiet periods.",
            "Set page vs ticket thresholds with expected weekly volume.",
            "Add annotation hooks for deploys/config changes.",
        ],
        decisions=[
            "If volume low → widen windows or require min events.",
            "If AI vendor opaque → require shadow mode before paging.",
        ],
        output=dedent(
            """\
            # Detector design
            - Metric / SLI:
            - Method + parameters:
            - Backtest true/false positive notes:
            - Page criteria:
            - Owner + review cadence:
            """
        ),
        anti=["Paging on every z-score blip.", "Training anomaly models on unlabeled toil."],
        related=["alerting-on-slos", "monitoring-observability", "ai-supports-sre"],
        urls=[
            ("Monitoring Distributed Systems", "https://sre.google/sre-book/monitoring-distributed-systems/"),
            ("Alerting on SLOs", "https://sre.google/workbook/alerting-on-slos/"),
        ],
    ),
    skill(
        name="eliminating-toil",
        description=(
            "Identify, measure, and eliminate toil using Google SRE definitions and "
            "automation strategy. Use when on-call is drowning in repetitive work, "
            "planning automation, or defending engineering time."
        ),
        domain="foundations",
        sources=["SRE Book 1e Ch5/7", "Workbook Ch6", "SRE Book 2e Ch13"],
        when=[
            "Measuring toil %",
            "Prioritizing automation backlog",
            "Justifying eng time vs tickets",
        ],
        principles=[
            "Toil: manual, repetitive, automatable, tactical, no enduring value, scales with service growth.",
            "Aspirational: keep toil well under ~50% of time so engineering can happen.",
            "Automate incrementally; avoid big-bang automation snowballs without ROI.",
            "Sometimes temporary toil is correct (rare events, unclear requirements).",
        ],
        workflow=[
            "Inventory recurring tasks for 2–4 weeks (or sample on-call diary).",
            "Classify toil vs engineering; estimate hours.",
            "Score automation candidates: frequency × pain × safety × ROI.",
            "Ship smallest safe automation; measure hours returned.",
            "Feed chronic toil into error-budget / planning conversations.",
        ],
        decisions=[
            "If task is rare and dangerous to automate wrong → checklist/runbook first.",
            "If toil grows linearly with customers → prioritize before hiring.",
        ],
        output=dedent(
            """\
            # Toil reduction plan
            - Current toil % estimate:
            - Top toil items (hours/month):
            - Automation candidates ranked:
            - Next 2 shipped automations:
            - Success metric:
            """
        ),
        anti=["Automating a broken process.", "Counting all ops work as toil."],
        related=["automation-tooling", "operational-overload", "software-engineering-in-sre"],
        urls=[
            ("Eliminating Toil", "https://sre.google/sre-book/eliminating-toil/"),
            ("Workbook Eliminating Toil", "https://sre.google/workbook/eliminating-toil/"),
            ("Evolution of Automation", "https://sre.google/sre-book/automation-at-google/"),
        ],
    ),
    skill(
        name="simplicity",
        description=(
            "Apply Google SRE simplicity principles to design and operations: reduce "
            "essential vs accidental complexity, kill unused features, and prefer boring "
            "reliable designs. Use when reviewing architecture, killing complexity, or "
            "NALSD tradeoffs."
        ),
        domain="foundations",
        sources=["SRE Book 1e Ch9", "Workbook Ch7"],
        when=[
            "Architecture review smells over-engineered",
            "Reliability harmed by complexity",
            "Prioritizing cleanup vs features",
        ],
        principles=[
            "Complexity is a reliable predictor of failure and toil.",
            "Remove accidental complexity aggressively; essential complexity still deserves clarity.",
            "Fewer moving parts beat clever parts.",
            "Simplicity is a feature — budget time for it.",
        ],
        workflow=[
            "List components on the CUJ critical path.",
            "Mark each: essential / accidental / unknown.",
            "Find unused flags, dual paths, orphan jobs, dead dashboards.",
            "Propose deletions with rollback plan.",
            "Measure: fewer deps, lower MTTR, fewer pages.",
        ],
        decisions=[
            "If two systems overlap → merge or delete one with explicit owner.",
            "If abstraction hides failure → simplify until failure modes are visible.",
        ],
        output=dedent(
            """\
            # Simplicity review
            - Critical path components:
            - Accidental complexity finds:
            - Proposed removals:
            - Risk + rollback:
            """
        ),
        anti=["Complexity for resume-driven development.", "Premature platforms."],
        related=["nalsd-system-design", "designing-for-resilience", "configuration-design"],
        urls=[
            ("Simplicity", "https://sre.google/sre-book/simplicity/"),
            ("Workbook Simplicity", "https://sre.google/workbook/simplicity/"),
        ],
    ),
]


def more_skills() -> list[dict]:
    """Second batch to keep file maintainable — imported inline below."""
    return []


# Append remaining skills in companion module pattern via exec of data
# For maintainability we continue defining SKILLS.extend([...]) below.

SKILLS.extend(
    [
        skill(
            name="on-call-excellence",
            description=(
                "Design healthy on-call: load targets, escalation, handoffs, compensation "
                "of cognitive load, and sustainable rotations per Google SRE. Use when "
                "creating schedules, fixing burnout, or reviewing on-call health."
            ),
            domain="operations",
            sources=["SRE Book 1e Ch11", "Workbook Ch8", "SRE Book 2e Ch10"],
            when=[
                "Building or fixing an on-call rotation",
                "Burnout / too many pages",
                "Handoff quality problems",
            ],
            principles=[
                "On-call must be sustainable; paging load is a first-class SLO for the team.",
                "Clear escalation, ownership, and compensatory time/pay matter.",
                "Handoffs need written state, not tribal knowledge.",
                "Secondary/escalation exists to bound primary load.",
            ],
            workflow=[
                "Measure pages/shift, night pages, MTTA, interrupted sleep.",
                "Set a target load and alert noise budget.",
                "Ensure runbooks linked from every page.",
                "Define escalation tree and incident commander path.",
                "Standardize handoff template (see docs/templates/).",
                "Review monthly: tune alerts, not heroes.",
            ],
            decisions=[
                "If nights are brutal → fix noise before adding people.",
                "If follow-the-sun → explicit timezone ownership of services.",
            ],
            output=dedent(
                """\
                # On-call health review
                - Rotation + coverage model:
                - Pages/shift (28d):
                - Top noisy alerts:
                - Handoff quality:
                - Actions:
                """
            ),
            anti=["Badge of honor for suffering.", "Unpaid endless secondary."],
            related=["alert-noise-reduction", "incident-management", "operational-overload"],
            urls=[
                ("Being On-Call", "https://sre.google/sre-book/being-on-call/"),
                ("Workbook On-Call", "https://sre.google/workbook/on-call/"),
            ],
        ),
        skill(
            name="effective-troubleshooting",
            description=(
                "Run structured troubleshooting: problem statement, hypothesis tree, "
                "divide-and-conquer, and evidence logging per Google SRE. Use during "
                "incidents or deep production debugging."
            ),
            domain="operations",
            sources=["SRE Book 1e Ch12"],
            when=[
                "Active incident investigation",
                "Mysterious production behavior",
                "Coaching juniors on debug method",
            ],
            principles=[
                "Start with a clear problem statement (what, since when, impact, scope).",
                "Form falsifiable hypotheses; test the cheapest discriminating checks first.",
                "Change one variable at a time when experimenting.",
                "Write down what you tried — future you (and AI helpers) need the trail.",
            ],
            workflow=[
                "Write problem statement in incident doc.",
                "Establish blast radius and timeline of changes.",
                "Build hypothesis list ordered by likelihood × ease of test.",
                "Gather telemetry (golden signals, traces, logs) against hypotheses.",
                "Mitigate user impact in parallel when possible.",
                "Capture learnings for postmortem even if 'just a blip'.",
            ],
            decisions=[
                "If recent change correlates → roll forward/back consideration early.",
                "If data contradicts pet theory → kill the theory.",
            ],
            output=dedent(
                """\
                # Troubleshooting log
                - Problem statement:
                - Impact / scope:
                - Recent changes:
                - Hypotheses + tests + results:
                - Current best theory:
                - Next action:
                """
            ),
            anti=["Random restarting without hypothesis.", "Tunnel vision on one layer."],
            related=["incident-management", "monitoring-observability", "ai-supports-sre"],
            urls=[
                ("Effective Troubleshooting", "https://sre.google/sre-book/effective-troubleshooting/"),
            ],
        ),
        skill(
            name="incident-management",
            description=(
                "Run Google-style incident management: roles (IC, comms, ops), severity, "
                "lifecycle detection→triage→investigate→mitigate→resolve→learn, and "
                "state documents. Use for live incidents and process design."
            ),
            domain="operations",
            sources=["SRE Book 1e Ch14 + App C", "Workbook Ch9", "SRE Book 2e Ch10"],
            when=[
                "Live incident",
                "Designing incident process",
                "Training ICs",
            ],
            principles=[
                "Declare early; clarity beats ego.",
                "Separate roles: Incident Commander, Communications, Operations/Scribe.",
                "Mitigation before root cause when users are hurting.",
                "Single source of truth state doc; periodic stakeholder updates.",
                "AI may assist triage/hypotheses — humans retain authority for risky mitigations (2e).",
            ],
            workflow=[
                "Detect & declare; assign severity and IC.",
                "Spin roles; open state doc from template.",
                "Triage: impact, CUJ, customer scope.",
                "Investigate with troubleshooting skill; mitigate ASAP.",
                "Communicate on cadence (internal + external as needed).",
                "Resolve; schedule postmortem if budget/severity thresholds met.",
            ],
            decisions=[
                "If IC also deep in debug → hand IC role off.",
                "If security angle → engage security-incident-response.",
            ],
            output=dedent(
                """\
                # Incident state
                - Severity / IC / roles:
                - Impact statement:
                - Timeline (UTC):
                - Hypotheses:
                - Mitigations applied:
                - Next update at:
                """
            ),
            anti=["Silent heroic debugging.", "Root-cause rabbit holes while users burn."],
            related=["emergency-response", "crisis-management", "learning-from-incidents", "effective-troubleshooting"],
            urls=[
                ("Managing Incidents", "https://sre.google/sre-book/managing-incidents/"),
                ("Workbook Incident Response", "https://sre.google/workbook/incident-response/"),
                ("Example Incident State Doc", "https://sre.google/sre-book/example-state-message/"),
            ],
        ),
        skill(
            name="emergency-response",
            description=(
                "Execute emergency response playbooks: what to do when paged, "
                "prioritization under stress, and safe emergency changes. Use for "
                "Sev-level events and emergency rollouts."
            ),
            domain="operations",
            sources=["SRE Book 1e Ch13", "SRE Book 2e Ch14 (emergency rollouts)"],
            when=[
                "Pager for user-visible outage",
                "Need emergency rollback/config",
                "Drilling emergency response",
            ],
            principles=[
                "Stop the bleeding first; aesthetics later.",
                "Prefer tested rollbacks/feature flags over novel hotfixes when possible.",
                "Keep an audit trail of emergency actions.",
                "Practice — emergencies are poor times to invent process.",
            ],
            workflow=[
                "Ack page; open runbook + dashboards.",
                "Assess severity; escalate/declare incident if needed.",
                "Apply known-good mitigation (rollback, flag, capacity, shed load).",
                "Verify user-facing SLI recovery.",
                "Log actions; transition to incident-management if ongoing.",
            ],
            decisions=[
                "If fix is untested and blast radius high → mitigate with disable/rollback first.",
            ],
            output=dedent(
                """\
                # Emergency actions log
                - Page / symptom:
                - Severity:
                - Actions (time, who, what):
                - SLI verification:
                - Follow-up incident/postmortem?:
                """
            ),
            anti=["Unreviewed prod edits without notes.", "Skipping verification."],
            related=["incident-management", "canarying-releases", "handling-overload"],
            urls=[
                ("Emergency Response", "https://sre.google/sre-book/emergency-response/"),
            ],
        ),
        skill(
            name="crisis-management",
            description=(
                "Manage organizational crises spanning reliability and security: prestaging, "
                "crisis comms, cross-functional command, and aftermath — from Building "
                "Secure & Reliable Systems. Use for wide-impact disasters and security crises."
            ),
            domain="operations",
            sources=["Building Secure & Reliable Systems Ch16–18"],
            when=[
                "Company-wide or multi-system crisis",
                "Security + reliability joint incident",
                "Disaster plan activation",
            ],
            principles=[
                "Prestage people, systems, and decision rights before the bad day.",
                "Crisis management ≠ routine incident response — scale of coordination differs.",
                "Communications strategy is part of mitigation.",
                "Aftermath: eject/mitigate/learn with deliberate sequencing (esp. attackers).",
            ],
            workflow=[
                "Activate crisis team; clarify authority and legal/comms partners.",
                "Establish facts cadence; separate rumormill from state doc.",
                "Prioritize life-safety / customer trust / data protection as applicable.",
                "Execute technical mitigations with incident-management discipline.",
                "Plan recovery & disclosure; schedule deep retrospective.",
            ],
            decisions=[
                "If active adversary → do not tip off prematurely; coordinate with security.",
            ],
            output=dedent(
                """\
                # Crisis brief
                - Authority / command:
                - Known facts vs unknowns:
                - Customer/trust impact:
                - Comms plan:
                - Technical priorities:
                - Aftermath owners:
                """
            ),
            anti=["Ad-hoc exec pile-on without IC.", "Destroying forensic evidence early."],
            related=["incident-management", "security-incident-response", "disaster-planning"],
            urls=[
                ("Building Secure & Reliable Systems", "https://google.github.io/building-secure-and-reliable-systems/"),
                ("SRE books hub", "https://sre.google/books/"),
            ],
        ),
        skill(
            name="learning-from-incidents",
            description=(
                "Run blameless postmortems and learning systems: action items that fix "
                "systems not people, CAST/systems thinking awareness, and follow-through. "
                "Use after incidents and when improving learning culture."
            ),
            domain="operations",
            sources=["SRE Book 1e Ch15 + App D", "Workbook Ch10", "SRE Book 2e Ch11–12"],
            when=[
                "Writing a postmortem/RCA",
                "Action items never finish",
                "Culture is blame-heavy",
            ],
            principles=[
                "Blameless: improve systems, incentives, and defenses.",
                "Meeting threshold examples: large budget burn, Sev, novel failure.",
                "Action items need owners, priority, and due dates — track to close.",
                "Consider systems-theoretic views (STPA/CAST) for complex socio-technical failures (2e).",
            ],
            workflow=[
                "Collect timeline with evidence (UTC).",
                "Impact: users, duration, budget burn, data.",
                "Root causes + contributing factors (5 Whys + system factors).",
                "What went well / poorly / luckily.",
                "Action items: prevent, detect, mitigate faster — prefer P0 structural fixes.",
                "Publish; track; review overdue monthly.",
            ],
            decisions=[
                "If only 'be more careful' actions → reject; demand system change.",
            ],
            output=dedent(
                """\
                # Postmortem skeleton
                - Summary:
                - Impact:
                - Timeline:
                - Root causes / factors:
                - Lessons:
                - Action items (owner, P, due):
                """
            ),
            anti=["Blame language.", "Orphan action items.", "Skipping writing when busy."],
            related=["incident-management", "safety-engineering-stpa-cast", "error-budget-policy"],
            urls=[
                ("Postmortem Culture", "https://sre.google/sre-book/postmortem-culture/"),
                ("Workbook Postmortems", "https://sre.google/workbook/postmortem-culture/"),
                ("Example Postmortem", "https://sre.google/sre-book/example-postmortem/"),
            ],
        ),
        skill(
            name="safety-engineering-stpa-cast",
            description=(
                "Apply STAMP/STPA/CAST safety engineering for hazard analysis and richer "
                "postmortems: model control loops, unsafe control actions, process-model "
                "flaws, and feedback blind spots beyond linear root cause. Use for complex "
                "incident learning, proactive change safety, and preparing STAMP-ready evidence."
            ),
            domain="operations",
            sources=["SRE Book 2e Ch12"],
            when=[
                "Complex incident with multiple control failures",
                "Proactive hazard analysis for a change or seasonal peak",
                "Traditional 5 Whys / component-failure RC feels insufficient",
                "Preparing a control-structure map before chaos or architecture review",
            ],
            principles=[
                "Accidents arise from inadequate control in sociotechnical systems, not only broken components.",
                "STAMP is the model; STPA is forward-looking hazard analysis; CAST is backward-looking accident analysis.",
                "Controllers act on a process model — wrong/stale models cause unsafe control even when parts work.",
                "Every loop needs controller, actuator, controlled process, and feedback sensors.",
                "Complements — does not always replace — classic blameless postmortems and chaos experiments.",
            ],
            workflow=[
                "Gather STAMP prep inputs (extras): CUJs/losses, controllers, actuators, sensors, recent incidents, scale/automation paths.",
                "Scope losses of interest in user terms (data loss, failed send, unusable UI, stalled pipeline).",
                "Draw the control structure for one CUJ: who commands what, through which actuator, with which feedback.",
                "List process-model assumptions (what the controller believes is true) and where feedback can lie (green HC, wrong 404, lagging metrics).",
                "Enumerate unsafe control actions (UCAs) for each control action: not provided / provided incorrectly / wrong timing / stopped too soon or applied too long.",
                "Build causal scenarios that combine UCA + context (migration, peak load, deploy, shared fate).",
                "Translate into enforceable constraints: timeouts, isolation, feedback signals, abort criteria, runbook checks.",
                "Feed constraints into design, chaos hypotheses (`chaos-engineering`), and postmortem actions; assign owners.",
            ],
            decisions=[
                "If team is new → pilot STPA on one CUJ before mandating org-wide.",
                "If 'root cause' is a single machine → still ask which control loop failed to contain blast radius.",
                "If sensors only answer 'process up' → add CUJ/SLO feedback before claiming control.",
                "If automation can act faster than humans → treat the automator as a controller with its own UCAs.",
            ],
            output=dedent(
                """\
                # STPA/CAST worksheet
                - Scope / losses (user terms):
                - Prep inputs available / missing:
                - Control structure (controller → actuator → process ← sensor):
                - Process-model assumptions:
                - Feedback blind spots:
                - Unsafe control actions (by type):
                - Scenarios (context + UCA):
                - New constraints / owners / verification (test, chaos, alert):
                """
            ),
            anti=[
                "Using STPA jargon without actionable constraints and owners.",
                "Stopping at component failure when a control loop allowed the loss.",
                "Healthcheck-only feedback for a multi-step CUJ.",
                "Treating STPA as paperwork after the design is frozen.",
            ],
            related=[
                "learning-from-incidents",
                "designing-for-resilience",
                "chaos-engineering",
                "cascading-failures",
                "sli-slo-design",
            ],
            urls=[
                ("SRE Book 2e overview", "https://sre.google/books/"),
                ("2e blog", "https://cloud.google.com/blog/products/devops-sre/sre-book-second-edition"),
            ],
            extras=dedent(
                """\
                ## Prepare for STAMP (what to collect first)

                Before drawing loops, assemble:

                | Input | Why |
                |-------|-----|
                | Confirmed CUJs + losses | Bounds what "accident" means |
                | Controllers | Humans, autoscalers, deploy systems, WAF/rate limiters, retry clients, feature flags |
                | Actuators | Config knobs, replica counts, timeouts, ACLs, kill switches, queue depth limits |
                | Sensors / feedback | Healthchecks, SLIs/SLOs, lag, error rates, business KPIs, tickets |
                | Shared fate | Multi-tenant pools, shared DBs, single edge, global control planes |
                | Recent incidents / near-misses | Seed UCAs and flawed models |
                | Change paths | Deploy, config, scale-up, traffic shift — who can act how fast |

                Ask owners: "Who can force this journey into a bad state, how do they know it worked, and what stops them if feedback is wrong?"

                ## Four STPA unsafe control action types

                | Type | Prompt |
                |------|--------|
                | Not provided | Missing timeout, retry budget, shed, isolation, or rollback |
                | Provided incorrectly / wrong scope | Block shared IP; scale wrong pool; treat "not found" as hard failure |
                | Wrong timing / order | Sync retries (thundering herd); scale arrives after cliff; race on migrate |
                | Stopped too soon / applied too long | Abort cancelled early; unbounded call pins workers past LB idle |

                ## Process-model failure patterns (common in SRE)

                - Green health while critical dependency path is dead
                - Migration / partial state read as "entity missing"
                - Autoscaler using a lagging or wrong metric
                - Rate limits keyed by shared identity (IP) instead of tenant
                - Operator believes freeze is on while a path still deploys

                ## CAST vs STPA

                - **STPA:** design-time / change-time — prevent losses.
                - **CAST:** after an accident — reconstruct control structure and why constraints failed.
                Use CAST to improve the next STPA, not to blame individuals.
                """
            ),
        ),
        skill(
            name="outage-tracking",
            description=(
                "Track outages for trends: taxonomy, budget impact, and planning inputs "
                "per Google SRE. Use for reliability reporting and quarterly planning."
            ),
            domain="operations",
            sources=["SRE Book 1e Ch16", "Workbook App C"],
            when=[
                "Building outage database / scorecards",
                "Quarterly reliability review",
            ],
            principles=[
                "What gets tracked gets improved — with care to avoid vanity metrics.",
                "Tag by cause class, detection, mitigation, CUJ, budget burn.",
                "Use trends to fund reliability themes, not blame teams.",
            ],
            workflow=[
                "Define mandatory outage record fields.",
                "Ensure every Sev/postmortem feeds the tracker.",
                "Monthly rollup: top classes, MTT* , budget consumers.",
                "Feed top classes into planning as P0 themes.",
            ],
            decisions=[
                "If scorecards are gamed → shift to outcome SLOs + learning quality.",
            ],
            output=dedent(
                """\
                # Outage rollup
                - Window:
                - Count by severity/class:
                - Worst budget burns:
                - Themes for planning:
                """
            ),
            anti=["Weaponized scorecards without context."],
            related=["learning-from-incidents", "error-budget-policy", "production-meetings"],
            urls=[
                ("Tracking Outages", "https://sre.google/sre-book/tracking-outages/"),
            ],
        ),
    ]
)


def write_skill(s: dict) -> Path:
    d = SKILLS_DIR / s["name"]
    d.mkdir(parents=True, exist_ok=True)
    when = "\n".join(f"- {x}" for x in s["when"])
    principles = "\n".join(f"- {x}" for x in s["principles"])
    workflow = "\n".join(f"{i}. {x}" for i, x in enumerate(s["workflow"], 1))
    decisions = "\n".join(f"- {x}" for x in s["decisions"])
    anti = "\n".join(f"- {x}" for x in s["anti"])
    related = ", ".join(f"`{x}`" for x in s["related"])
    sources = ", ".join(s["sources"])
    urls = "\n".join(f"- [{t}]({u})" for t, u in s["urls"])
    extras = f"\n{s['extras']}\n" if s.get("extras") else ""
    body = f"""---
name: {s['name']}
description: >-
  {s['description']}
---

# {pretty_title(s['name'])}

**Domain:** `{s['domain']}`  
**Sources:** {sources}

## When to use

{when}

## Principles

{principles}

## Workflow

{workflow}

## Decision guide

{decisions}

## Output template

```markdown
{s['output'].rstrip()}
```

## Anti-patterns

{anti}
{extras}
## Related skills

{related}

## Canonical references

{urls}

## Agent notes

- Prefer live data (metrics, tickets, pages) over generic advice.
- Cite which Google SRE source informed a recommendation when useful.
- Keep outputs tactical: decisions, owners, next actions.
"""
    (d / "SKILL.md").write_text(body, encoding="utf-8")
    ref = f"""# Reference — {s['name']}

## Source map

{sources}

## Links

{urls}

## Domain

`{s['domain']}`

## See also

{related}
"""
    (d / "reference.md").write_text(ref, encoding="utf-8")
    return d


def main() -> None:
    # Load extended skills from sibling file if present
    ext = Path(__file__).with_name("skills_data_ext.py")
    if ext.exists():
        ns: dict = {}
        exec(ext.read_text(encoding="utf-8"), ns)
        SKILLS.extend(ns["EXT_SKILLS"])

    catalog = []
    for s in SKILLS:
        write_skill(s)
        catalog.append(
            {
                "name": s["name"],
                "domain": s["domain"],
                "description": s["description"],
                "sources": s["sources"],
            }
        )
    out = ROOT / "docs" / "catalog.json"
    out.write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(catalog)} skills to {SKILLS_DIR}")


if __name__ == "__main__":
    main()
