"""Extended skill definitions for generate_skills.py."""

from __future__ import annotations

from textwrap import dedent

# Reuse same constructor shape as generate_skills.skill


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


EXT_SKILLS: list[dict] = [
    # --- Resilience / infrastructure ---
    skill(
        name="designing-for-resilience",
        description=(
            "Design resilient products using Google SRE 2e principles: progressive "
            "rollout, defense in depth, failure domains, overload controls, data "
            "resilience, and emergency modes. Use for architecture reviews and "
            "reliability design decisions."
        ),
        domain="resilience",
        sources=["SRE Book 2e Ch17", "SRE Book 1e Ch21–22"],
        when=[
            "Architecture / design review for reliability",
            "Planning failure domains or degrade modes",
            "Adding emergency mode / feature kill switches",
        ],
        principles=[
            "Reliability emerges from change management, dependencies, overload control, and data resilience — not only redundancy.",
            "Progressive rollout + change supervision beat big-bang.",
            "Align failure domains; recover domains deliberately.",
            "Critical data needs independent fallbacks and tested restores.",
            "Practice incident modes for developers, responders, and leadership.",
        ],
        workflow=[
            "List CUJs and their hard dependencies.",
            "For each dep: failure mode, detect, degrade, recover.",
            "Define failure domains (zone/region/cell) and blast radius caps.",
            "Specify overload shedding and client-side controls.",
            "Require progressive delivery + abort criteria.",
            "Document emergency mode behavior and drill it.",
        ],
        decisions=[
            "If no degrade path → treat as launch blocker for critical CUJs.",
            "If shared fate with a weak dep → add bulkhead or cache.",
        ],
        output=dedent(
            """\
            # Resilience design review
            - CUJs:
            - Failure domains:
            - Dep failure matrix:
            - Overload controls:
            - Rollout / abort:
            - Emergency mode:
            - Gaps / blockers:
            """
        ),
        anti=["Hope-based HA.", "Single global control plane without break-glass."],
        related=["cascading-failures", "handling-overload", "canarying-releases", "nalsd-system-design"],
        urls=[
            ("SRE Book 2e", "https://sre.google/books/"),
            ("Addressing Cascading Failures", "https://sre.google/sre-book/addressing-cascading-failures/"),
        ],
    ),
    skill(
        name="load-management",
        description=(
            "Apply load balancing and load management practices from Google SRE: "
            "frontend and datacenter LB concepts, healthy traffic shaping, and "
            "Workbook load guidance. Use when designing traffic systems or fixing "
            "imbalanced load."
        ),
        domain="resilience",
        sources=["SRE Book 1e Ch19–20", "Workbook Ch11"],
        when=[
            "Designing LB / traffic policy",
            "Hotspotting / imbalance",
            "Planning regional failover traffic",
        ],
        principles=[
            "Load systems should prefer healthy backends and contain blast radius.",
            "Global and local load decisions have different information and failure modes.",
            "Connection management, retries, and timeouts are part of load design.",
            "Observe from client and server to catch silent drop issues.",
        ],
        workflow=[
            "Map traffic path: DNS/GSLB → edge → service mesh/LB → instances.",
            "Identify health signals used at each hop.",
            "Check retry budgets and timeout budgets end-to-end.",
            "Simulate backend loss; verify shedding and failover.",
            "Document expected user impact during partial failure.",
        ],
        decisions=[
            "If retries amplify load → add budgeted retries + jitter.",
            "If health checks lie → fix health semantics before more capacity.",
        ],
        output=dedent(
            """\
            # Load management review
            - Path diagram:
            - Health signals:
            - Retry/timeout budget:
            - Failover behavior:
            - Risks:
            """
        ),
        anti=["Infinite retries.", "LB on CPU only."],
        related=["handling-overload", "cascading-failures", "capacity-planning"],
        urls=[
            ("Load Balancing Frontend", "https://sre.google/sre-book/load-balancing-frontend/"),
            ("Load Balancing Datacenter", "https://sre.google/sre-book/load-balancing-datacenter/"),
            ("Managing Load", "https://sre.google/workbook/managing-load/"),
        ],
    ),
    skill(
        name="handling-overload",
        description=(
            "Prevent and handle overload: load shedding, throttling, queue management, "
            "and graceful degradation per Google SRE. Use when systems melt under "
            "traffic or retries, or designing anti-overload controls."
        ),
        domain="resilience",
        sources=["SRE Book 1e Ch21", "SRE Book 2e Ch15/17", "Workbook Ch11"],
        when=[
            "Traffic storms / retry storms",
            "Designing rate limits / shedding",
            "Queue depth explosions",
        ],
        principles=[
            "Overload is inevitable; design explicit degraded modes.",
            "Shed cheapest discardable work first; protect critical CUJs.",
            "Server and client controls both matter; clients must back off.",
            "Queues without bounds become latency weapons.",
        ],
        workflow=[
            "Identify critical vs shedable work.",
            "Set concurrency/queue limits with visible metrics.",
            "Implement prioritized shedding + user-visible degrade.",
            "Add client retry budgets and exponential backoff + jitter.",
            "Load test past expected peaks; verify recoverable collapse.",
        ],
        decisions=[
            "If returning 200 on failure to 'be nice' → stop; fail clearly.",
            "If global lock/queue → partition or shed.",
        ],
        output=dedent(
            """\
            # Overload control plan
            - Critical CUJs:
            - Shed order:
            - Limits (concurrency/QPS/queue):
            - Client backoff policy:
            - Test evidence:
            """
        ),
        anti=["Unbounded queues.", "Synchronized retries."],
        related=["cascading-failures", "load-management", "capacity-planning"],
        urls=[
            ("Handling Overload", "https://sre.google/sre-book/handling-overload/"),
        ],
    ),
    skill(
        name="cascading-failures",
        description=(
            "Detect and break cascading failures: latency death spirals, retry storms, "
            "shared fate, and recovery strategies from Google SRE. Use during incidents "
            "with amplifying failure or design reviews for cascade risk."
        ),
        domain="resilience",
        sources=["SRE Book 1e Ch22", "SRE Book 2e Ch17"],
        when=[
            "Failure spreading across services",
            "Latency amplifying errors",
            "Designing bulkheads",
        ],
        principles=[
            "Cascades often come from retries, shared threads, coupled timeouts, and synchronized behavior.",
            "Break feedback loops: shed, isolate, reduce fanout, freeze bad deploys.",
            "Recover deliberately — thundering herds on recovery are common.",
            "Test partial dependency failure, not only total death.",
        ],
        workflow=[
            "Draw amplifying loops (retry → latency → timeout → retry).",
            "Insert bulkheads: pools, limits, circuit breakers, caches.",
            "Align timeouts decreasing toward the edge or with explicit budgets.",
            "Add load-shed and degrade modes for noncritical paths.",
            "Plan recovery pacing (warmup, token release).",
        ],
        decisions=[
            "If one bad canary poisoned peers via shared state → improve isolation.",
        ],
        output=dedent(
            """\
            # Cascade risk review
            - Amplifying loops:
            - Bulkheads present/missing:
            - Timeout/retry map:
            - Recovery plan:
            """
        ),
        anti=["More retries as the only fix.", "Shared everything clusters."],
        related=["handling-overload", "designing-for-resilience", "effective-troubleshooting"],
        urls=[
            ("Addressing Cascading Failures", "https://sre.google/sre-book/addressing-cascading-failures/"),
        ],
    ),
    skill(
        name="capacity-planning",
        description=(
            "Plan capacity the modern Google SRE way: demand forecasting, uncertainty, "
            "failure domains, shared-dependency cliffs, efficiency, and AI-era accelerator "
            "constraints. Use for capacity reviews, launches, seasonal peaks, and resource risk."
        ),
        domain="resilience",
        sources=["SRE Book 2e Ch15", "SRE Book 1e (related load chapters)"],
        when=[
            "Quarterly capacity plan",
            "Launch sizing",
            "Holiday / seasonal / campaign peak sizing",
            "GPU/TPU or scarce resource planning",
        ],
        principles=[
            "Engineer to reduce fragile manual capacity planning where possible — but do not fly blind.",
            "Quantify uncertainty; plan for demand + failure domain loss.",
            "Headroom on the easy layer (CPU, brokers) is not headroom on shared deps (DB, connection pools, partitions).",
            "Simultaneous scale of many callers into one dependency is a correlated failure, not N independent plans.",
            "Efficiency and reclaiming stranded capacity are reliability work.",
            "AI fleets: fungibility, utilization/loss frameworks, power, and scheduling primitives matter.",
        ],
        workflow=[
            "Forecast demand with ranges; list drivers and leading indicators (incl. seasonality).",
            "Map CUJs → critical path deps; score each dep's live headroom vs peak forecast.",
            "Map capacity to failure domains; reserve for N+1 / region loss as required.",
            "Identify bottlenecks and degrade plans when short; mark 'max replicas == partitions' as no horizontal headroom.",
            "Set utilization targets and stranded capacity hunts.",
            "For launches or peaks: peak model + soak + abort thresholds; prefer `seasonal-peak-readiness` for holiday windows.",
        ],
        decisions=[
            "If supply constrained → demand shaping + prioritization of CUJs.",
            "If callers scale before deps are green → NO-GO; fix deps first.",
            "If only average-day data → do not claim peak readiness.",
        ],
        output=dedent(
            """\
            # Capacity plan
            - Demand forecast (range + seasonal drivers):
            - CUJ → dependency scorecard:
            - Failure domain assumptions:
            - Headroom / cliffs:
            - Efficiency actions:
            - Launch/peak / abort plan:
            """
        ),
        anti=[
            "Planning to average only.",
            "Ignoring correlated failures and shared deps.",
            "Raising every HPA min without a dependency scorecard.",
        ],
        related=[
            "handling-overload",
            "sre-supports-ai",
            "reliable-launches",
            "seasonal-peak-readiness",
            "composing-slos",
        ],
        urls=[
            ("SRE Book 2e", "https://sre.google/books/"),
            ("2e blog (capacity/AI themes)", "https://cloud.google.com/blog/products/devops-sre/sre-book-second-edition"),
        ],
    ),
    skill(
        name="data-integrity",
        description=(
            "Protect data integrity and recoverability: RPO/RTO/RWO, backups vs "
            "snapshots, restore testing, and 'what you read is what you wrote'. Use for "
            "data risk reviews and backup strategy."
        ),
        domain="resilience",
        sources=["SRE Book 1e Ch26", "SRE Book 2e Ch16"],
        when=[
            "Backup/restore design",
            "Data loss incident",
            "Data classification & objectives",
        ],
        principles=[
            "Integrity, security, availability, and efficiency of data can conflict — decide explicitly.",
            "Untested backups are fiction; schedule restore tests.",
            "Define RPO/RTO/RWO per data class.",
            "Defense against operator error, app bugs, storage failure, and region loss.",
        ],
        workflow=[
            "Classify data sources and criticality.",
            "Set RPO/RTO/RWO per class.",
            "Choose backup/replication strategy; document restore path.",
            "Run restore drill; record time-to-valid-data.",
            "Alert on backup freshness and restore test age.",
        ],
        decisions=[
            "If only snapshots in-region → insufficient for region loss objectives.",
        ],
        output=dedent(
            """\
            # Data integrity plan
            - Data classes:
            - RPO/RTO/RWO:
            - Backup/replication:
            - Last successful restore test:
            - Gaps:
            """
        ),
        anti=["Backup without restore.", "One bucket for all retention needs."],
        related=["disaster-planning", "data-pipelines", "designing-for-resilience"],
        urls=[
            ("Data Integrity", "https://sre.google/sre-book/data-integrity/"),
        ],
    ),
    skill(
        name="data-pipelines",
        description=(
            "Design reliable data/processing pipelines: correctness, freshness, "
            "completeness, late data, and idempotency per Google SRE. Use for ETL/stream "
            "reliability and pipeline SLOs."
        ),
        domain="resilience",
        sources=["SRE Book 1e Ch25", "Workbook Ch13"],
        when=[
            "Pipeline SLO design",
            "Freshness incidents",
            "Exactly-once / idempotency debates",
        ],
        principles=[
            "Pipeline SLIs often: freshness, correctness, completeness — not just job success.",
            "Idempotency and replay are core reliability tools.",
            "Late data and skew need explicit policy.",
            "Probers with known outcomes beat vibes for correctness.",
        ],
        workflow=[
            "Define consumer CUJs that depend on pipeline output.",
            "Choose SLIs (freshness windows, completeness per hour, correctness prober).",
            "Document failure modes: stuck, skew, poison pill, hotspot.",
            "Add observability: lag, throughput, poison rates, DLQ age.",
            "Alert on budget burn for freshness/completeness.",
        ],
        decisions=[
            "If 'success' jobs skip records → completeness SLI required.",
        ],
        output=dedent(
            """\
            # Pipeline reliability plan
            - Consumers / CUJs:
            - SLIs/SLOs:
            - Failure modes + detections:
            - Replay/idempotency story:
            """
        ),
        anti=["Only monitoring job exit codes.", "Silent drops."],
        related=["sli-slo-design", "data-integrity", "monitoring-observability"],
        urls=[
            ("Data Processing Pipelines", "https://sre.google/sre-book/data-processing-pipelines/"),
            ("Workbook Pipelines", "https://sre.google/workbook/data-processing-pipelines/"),
        ],
    ),
    skill(
        name="nalsd-system-design",
        description=(
            "Practice Non-Abstract Large System Design (NALSD): quantitative design "
            "with back-of-envelope capacity, bottlenecks, and iterative refinement from "
            "the SRE Workbook. Use for design interviews, RFCs, and capacity-aware design."
        ),
        domain="resilience",
        sources=["Workbook Ch12"],
        when=[
            "Writing an RFC / design doc",
            "SRE design interview prep",
            "Estimating if a design can work at scale",
        ],
        principles=[
            "Design with numbers: QPS, payload, fanout, storage growth, failure rates.",
            "Iterate: compute → find bottleneck → redesign → recompute.",
            "Include failure and operational concerns in the design, not as appendix fluff.",
            "Prefer simple designs that meet numbers over elegant ones that do not.",
        ],
        workflow=[
            "State requirements: traffic, latency, durability, cost envelope.",
            "Draw one-page component diagram.",
            "Compute resource needs and bottlenecks.",
            "Add failure modes and ops plan (SLIs, deploy, overload).",
            "Iterate until numbers and complexity are acceptable.",
        ],
        decisions=[
            "If bottleneck is a single writer → shard, batch, or change consistency needs.",
        ],
        output=dedent(
            """\
            # NALSD worksheet
            - Requirements:
            - Diagram:
            - Key calculations:
            - Bottlenecks:
            - Redesign iterations:
            - Ops/SLO plan:
            """
        ),
        anti=["Abstract boxes with no math.", "Ignoring ops until production."],
        related=["capacity-planning", "simplicity", "designing-for-resilience"],
        urls=[
            ("NALSD", "https://sre.google/workbook/non-abstract-design/"),
        ],
    ),
    skill(
        name="distributed-consensus-reliability",
        description=(
            "Reason about distributed consensus for reliability: when to use Paxos/Raft "
            "style systems, failure modes, and operational risks from Google SRE. Use "
            "when designing strongly consistent control planes or debugging quorum pain."
        ),
        domain="resilience",
        sources=["SRE Book 1e Ch23"],
        when=[
            "Choosing consensus-backed storage/coordination",
            "Quorum outages / leader flaps",
            "Control-plane reliability reviews",
        ],
        principles=[
            "Consensus is powerful and operationally expensive — use where consistency is required.",
            "Quorum membership, latency, and network partitions dominate reliability.",
            "Separate control plane consensus from bulk data path when possible.",
            "Observe leader changes, commit latency, and peer health.",
        ],
        workflow=[
            "Confirm consistency requirement vs eventual OK.",
            "Size quorum and failure tolerance (e.g. 2f+1).",
            "Place members across failure domains carefully.",
            "Define backup/restore and membership-change runbooks.",
            "Alert on quorum risk, not only process down.",
        ],
        decisions=[
            "If cross-region sync latency breaks SLOs → rethink topology or consistency.",
        ],
        output=dedent(
            """\
            # Consensus reliability review
            - Why consensus:
            - Topology / failure tolerance:
            - Observed risks:
            - Runbooks:
            """
        ),
        anti=["Using ZooKeeper/etcd for huge data.", "Single-region quorum for multi-region hard needs."],
        related=["data-integrity", "designing-for-resilience"],
        urls=[
            ("Distributed Consensus", "https://sre.google/sre-book/managing-critical-state/"),
        ],
    ),
    # --- Change & delivery ---
    skill(
        name="release-engineering",
        description=(
            "Apply Google release engineering: repeatable builds, hermeticity, policy "
            "as code, and separation of release roles. Use when improving CI/CD "
            "reliability and release process design."
        ),
        domain="delivery",
        sources=["SRE Book 1e Ch8", "SRE Book 2e Ch14"],
        when=[
            "CI/CD reliability problems",
            "Release process redesign",
            "Emergency release path design",
        ],
        principles=[
            "Releases should be automated, repeatable, and policy-enforced.",
            "Build once; promote artifacts; avoid snowflake prod builds.",
            "Fast, safe rollback is a feature of the release system.",
            "Release engineering partners with SRE on change risk.",
        ],
        workflow=[
            "Map current path: commit → artifact → environments → prod.",
            "Find non-hermetic steps and manual gates without evidence.",
            "Add artifact provenance, tests gates, and progressive delivery hooks.",
            "Define emergency release path that is still audited.",
            "Measure change failure rate and time-to-rollback.",
        ],
        decisions=[
            "If rollback > 15–30 min for critical services → treat as reliability bug.",
        ],
        output=dedent(
            """\
            # Release engineering review
            - Path:
            - Risks:
            - Hermeticity gaps:
            - Rollback story:
            - Actions:
            """
        ),
        anti=["Hand-built prod binaries.", "Untested hotfixes as culture."],
        related=["canarying-releases", "testing-for-reliability", "configuration-design"],
        urls=[
            ("Release Engineering", "https://sre.google/sre-book/release-engineering/"),
        ],
    ),
    skill(
        name="canarying-releases",
        description=(
            "Design and evaluate canaries: metrics, blast radius, abort criteria, and "
            "automation from the SRE Workbook. Use before risky prod changes and when "
            "building progressive delivery."
        ),
        domain="delivery",
        sources=["Workbook Ch16", "SRE Book 2e Ch14/17"],
        when=[
            "Shipping risky changes",
            "Building progressive delivery",
            "Post-incident 'we should have canaried'",
        ],
        principles=[
            "Canaries need success metrics tied to SLIs, not only 'process up'.",
            "Start small; raise traffic only on evidence.",
            "Automated abort beats hopeful watching.",
            "Canary the config and data changes too — not only code.",
        ],
        workflow=[
            "Define blast radius steps (1% → 10% → 50% → 100% or equivalent).",
            "Pick canary SLIs/signals and abort thresholds.",
            "Ensure enough traffic for statistical usefulness.",
            "Include bake time; watch burn rate and key business metrics.",
            "Document who can force-promote and when.",
        ],
        decisions=[
            "If traffic too low for stats → longer bake or synthetic + careful promotion.",
        ],
        output=dedent(
            """\
            # Canary plan
            - Change:
            - Stages:
            - Metrics / abort:
            - Owner during bake:
            - Rollback command:
            """
        ),
        anti=["Canary without metrics.", "10-second bake on critical path."],
        related=["release-engineering", "alerting-on-slos", "testing-for-reliability"],
        urls=[
            ("Canarying Releases", "https://sre.google/workbook/canarying-releases/"),
        ],
    ),
    skill(
        name="configuration-design",
        description=(
            "Design safe configuration systems: validation, separation of config/code "
            "risks, rollout of config, and avoiding dangerous defaults — from the SRE "
            "Workbook. Use for config platform design and config-caused outages."
        ),
        domain="delivery",
        sources=["Workbook Ch14–15"],
        when=[
            "Config-triggered outage",
            "Designing feature flags / config service",
            "Reviewing dangerous global config",
        ],
        principles=[
            "Config changes are production changes — canary and review them.",
            "Validate early; fail closed on invalid critical config when safe.",
            "Limit blast radius of global knobs.",
            "Make intent clear; avoid cryptic magical flags.",
        ],
        workflow=[
            "Inventory high-risk config (routing, auth, quotas, parsers).",
            "Add schema validation + dry-run.",
            "Require progressive rollout for global config.",
            "Add audit log + ownership.",
            "Create break-glass with expiry.",
        ],
        decisions=[
            "If one bad flag can brick all regions → split by failure domain.",
        ],
        output=dedent(
            """\
            # Config safety review
            - High-risk knobs:
            - Validation:
            - Rollout controls:
            - Blast radius limits:
            - Actions:
            """
        ),
        anti=["Push-all-globally config.", "Undocumented kill switches."],
        related=["canarying-releases", "simplicity", "incident-management"],
        urls=[
            ("Configuration Design", "https://sre.google/workbook/configuration-design/"),
            ("Configuration Specifics", "https://sre.google/workbook/configuration-specifics/"),
        ],
    ),
    skill(
        name="testing-for-reliability",
        description=(
            "Build a reliability testing strategy: unit→integration→canary→fault "
            "injection→DR, plus emergent agentic testing themes from SRE Book 2e. Use "
            "when improving test strategy for production confidence."
        ),
        domain="delivery",
        sources=["SRE Book 1e Ch17", "SRE Book 2e Ch14"],
        when=[
            "Strengthening release confidence",
            "Introducing chaos/fault injection",
            "Emergency rollout testing gaps",
        ],
        principles=[
            "Tests reduce uncertainty; they do not create certainty.",
            "Production-like environments and progressive delivery catch what labs miss.",
            "Fault injection finds cascade and degrade bugs traditional tests miss.",
            "Basics from real incidents before clever novel experiments.",
            "Test the emergency path (rollback, flag off) regularly.",
        ],
        workflow=[
            "Map riskiest failure modes → missing tests (include postmortem classes).",
            "Ensure critical CUJ integration coverage.",
            "Add canary metrics as production tests.",
            "For systemic resilience experiments, follow `chaos-engineering` (hypothesis, blast radius, abort).",
            "Pilot fault injection in nonprod then limited prod blast radius.",
            "Schedule DR / restore / failover tests.",
        ],
        decisions=[
            "If only unit tests gate prod → raise bar for critical services.",
            "If chaos is requested without SLO/steady-state → load `chaos-engineering` first.",
        ],
        output=dedent(
            """\
            # Reliability test plan
            - Critical risks:
            - Current coverage gaps:
            - New tests / fault drills:
            - Cadence:
            """
        ),
        anti=["Chaos without observability or abort.", "Never testing rollback."],
        related=[
            "canarying-releases",
            "disaster-planning",
            "designing-for-resilience",
            "chaos-engineering",
        ],
        urls=[
            ("Testing for Reliability", "https://sre.google/sre-book/testing-for-reliability/"),
        ],
    ),
    skill(
        name="software-engineering-in-sre",
        description=(
            "Balance software engineering and operations in SRE: project selection, "
            "production excellence software, and avoiding pure ticket hell — from Google "
            "SRE. Use when planning SRE roadmaps and engineering allocation."
        ),
        domain="delivery",
        sources=["SRE Book 1e Ch18", "SRE Book 2e Ch13"],
        when=[
            "SRE roadmap / OKRs",
            "Defending eng time vs interrupt load",
            "Choosing platform bets",
        ],
        principles=[
            "SRE is software engineering applied to ops problems.",
            "Track interrupt load; protect project time deliberately.",
            "Prefer internal platforms that remove whole classes of toil.",
            "Measure outcomes (toil↓, burn↓, MTTR↓), not LOC.",
        ],
        workflow=[
            "Measure time split: interrupts / toil / eng projects.",
            "Pick 1–3 projects that cut the largest toil or risk classes.",
            "Define success metrics and stakeholders.",
            "Ship iteratively; reassess quarterly with error-budget themes.",
        ],
        decisions=[
            "If interrupts > ~50% sustained → overload recovery before new projects.",
        ],
        output=dedent(
            """\
            # SRE engineering plan
            - Time split:
            - Candidate projects:
            - Chosen bets + metrics:
            - Capacity reserved:
            """
        ),
        anti=["SRE as ticket dump.", "Endless rewrites with no ops payoff."],
        related=["eliminating-toil", "automation-tooling", "operational-overload"],
        urls=[
            ("Software Engineering in SRE", "https://sre.google/sre-book/software-engineering-in-sre/"),
        ],
    ),
    skill(
        name="automation-tooling",
        description=(
            "Decide what to automate and how: levels of automation, incremental "
            "approach, pitfalls, and human factors from Google SRE. Use when building "
            "ops automation, Autopilot-style systems, or AI ops agents."
        ),
        domain="delivery",
        sources=["SRE Book 1e Ch7", "SRE Book 2e Ch13/21"],
        when=[
            "Automation design reviews",
            "Autopilot / auto-remediation proposals",
            "AI agent autonomy debates",
        ],
        principles=[
            "Automate to reduce toil and variance — not to remove understanding.",
            "Incremental automation with observability beats opaque mega-bots.",
            "Levels of autonomy require matching safety controls.",
            "UI, speed, and failure visibility are part of automation design.",
        ],
        workflow=[
            "State the toil/risk problem and success metric.",
            "Choose automation level (suggest → act with confirm → act within guardrails).",
            "Define guardrails, audit logs, and kill switch.",
            "Ship shadow mode; compare to human actions.",
            "Graduate autonomy only with evidence.",
        ],
        decisions=[
            "If blast radius high and confidence low → suggestion mode only.",
            "If AI-driven → require human authority for irreversible actions (see ai-supports-sre).",
        ],
        output=dedent(
            """\
            # Automation design
            - Problem / metric:
            - Autonomy level:
            - Guardrails:
            - Shadow results:
            - Rollout plan:
            """
        ),
        anti=["Fully autonomous prod changes without audit.", "Automating rare unclear tasks first."],
        related=["eliminating-toil", "ai-supports-sre", "software-engineering-in-sre"],
        urls=[
            ("Evolution of Automation", "https://sre.google/sre-book/automation-at-google/"),
        ],
    ),
    skill(
        name="reliable-launches",
        description=(
            "Run reliable product launches at scale using Google launch coordination "
            "practices: checklists, capacity, flags, and criteria. Use for big launches "
            "and production readiness style gates."
        ),
        domain="delivery",
        sources=["SRE Book 1e Ch27 + App E", "SRE Book 2e Ch7/20 themes"],
        when=[
            "Major feature/product launch",
            "Production readiness review",
            "Launch checklist design",
        ],
        principles=[
            "Launches fail from capacity, config, dependency, and ops unreadiness more than 'code bugs' alone.",
            "Checklist + named owners beat tribal hope.",
            "Feature flags and staged exposure are default.",
            "Abort criteria agreed before launch day.",
        ],
        workflow=[
            "Draft launch checklist from CUJs, deps, capacity, SLOs, runbooks, paging.",
            "Run PRR-style review; track gaps to owners.",
            "Dry-run monitoring/alerts and rollback.",
            "Launch with staged traffic; watch burn and business KPIs.",
            "Post-launch review within a week.",
        ],
        decisions=[
            "If SLO/alerting missing → no go for user-critical launches.",
        ],
        output=dedent(
            """\
            # Launch readiness
            - Checklist status:
            - Blockers:
            - Stage plan:
            - Abort criteria:
            - On-call coverage:
            """
        ),
        anti=["Launch without rollback.", "Pager setup on launch day."],
        related=["canarying-releases", "capacity-planning", "sli-slo-design"],
        urls=[
            ("Reliable Product Launches", "https://sre.google/sre-book/reliable-product-launches/"),
            ("Launch Checklist", "https://sre.google/sre-book/launch-checklist/"),
        ],
    ),
    skill(
        name="platform-engineering-sre",
        description=(
            "Apply platform engineering through an SRE lens: paved paths, guardrails, "
            "cognitive load, and shift-down — from SRE Book 2e. Use when building "
            "internal platforms and developer reliability paths."
        ),
        domain="delivery",
        sources=["SRE Book 2e Ch18"],
        when=[
            "Internal platform strategy",
            "Too many snowflake services",
            "Reducing cognitive load on app teams",
        ],
        principles=[
            "Platforms are curated gardens with paths and guardrails, not infinite choice.",
            "Shift down undifferentiated reliability work into the platform.",
            "Measure adoption and outcomes, not only platform feature count.",
            "Exceptions exist but must be costly and visible.",
        ],
        workflow=[
            "Identify top repeated reliability burdens across teams.",
            "Define golden path (deploy, observe, SLO, on-call basics).",
            "Add guardrails (policy, defaults, lint).",
            "Migrate 1–2 pilot services; measure time-to-reliable.",
            "Publish scorecard of platform outcomes carefully (avoid vanity).",
        ],
        decisions=[
            "If teams bypass platform → fix UX/incentives before mandating.",
        ],
        output=dedent(
            """\
            # Platform reliability plan
            - Burdens to absorb:
            - Golden path:
            - Guardrails:
            - Pilot results:
            - Next adoption wave:
            """
        ),
        anti=["Platform as ticket queue.", "Mandates without paved path."],
        related=["sre-engagement-model", "automation-tooling", "monitoring-observability"],
        urls=[
            ("SRE Book 2e", "https://sre.google/books/"),
        ],
    ),
    # --- Security ---
    skill(
        name="security-reliability-design",
        description=(
            "Design systems that are both secure and reliable using Building Secure & "
            "Reliable Systems: tradeoffs, least privilege, resilience to attack, and "
            "lifecycle integration. Use when security and reliability requirements collide."
        ),
        domain="security",
        sources=["Building Secure & Reliable Systems"],
        when=[
            "Security vs availability tradeoff debates",
            "Threat-aware design reviews",
            "Hardening critical systems",
        ],
        principles=[
            "A system is not truly reliable if insecure, nor secure if unreliable.",
            "Integrate security+reliability across design, code, and operations.",
            "Understand adversaries; design for compromise containment.",
            "Prefer safe proxies, least privilege, and recoverable controls.",
        ],
        workflow=[
            "Identify assets, adversaries, and reliability CUJs.",
            "Map tradeoffs (e.g. lockout vs availability).",
            "Design controls that fail safely for both properties.",
            "Require detection + recovery paths, not only prevention.",
            "Review with both SRE and security owners.",
        ],
        decisions=[
            "If break-glass exists → time-bound, audited, dual-control when needed.",
        ],
        output=dedent(
            """\
            # Secure+reliable design review
            - Assets / CUJs:
            - Threats:
            - Tradeoffs decided:
            - Controls + recovery:
            - Gaps:
            """
        ),
        anti=["Security bolted on after GA.", "Reliability that ignores abuse cases."],
        related=["security-incident-response", "designing-for-resilience", "disaster-planning"],
        urls=[
            ("Building Secure & Reliable Systems", "https://google.github.io/building-secure-and-reliable-systems/"),
            ("SRE books hub", "https://sre.google/books/"),
        ],
    ),
    skill(
        name="disaster-planning",
        description=(
            "Create pragmatic disaster plans: prestaging, DR tests, roles, and scenario "
            "playbooks from Building Secure & Reliable Systems. Use for DR programs and "
            "wide-scale outage preparedness."
        ),
        domain="security",
        sources=["Building Secure & Reliable Systems Ch16", "SRE Book 1e testing/DR themes"],
        when=[
            "DR program design",
            "Region failure planning",
            "Tabletop exercises",
        ],
        principles=[
            "You cannot plan every scenario — you can prestage people, access, and systems.",
            "Test restores and failovers; paper plans rot.",
            "Include communications and decision rights.",
            "Relate DR objectives to data RPO/RTO.",
        ],
        workflow=[
            "List plausible disasters by impact (region, identity, supply chain).",
            "For top scenarios: roles, dependencies, runbooks, data plan.",
            "Prestage access, artifacts, and out-of-band comms.",
            "Run tabletop + technical drill; log gaps.",
            "Fix gaps; schedule next drill.",
        ],
        decisions=[
            "If never tested failover → do not claim multi-region readiness.",
        ],
        output=dedent(
            """\
            # Disaster plan summary
            - Top scenarios:
            - Prestaged assets:
            - Last drill results:
            - Open gaps:
            """
        ),
        anti=["Binders nobody drills.", "DR only for compliance theater."],
        related=[
            "data-integrity",
            "crisis-management",
            "testing-for-reliability",
            "seasonal-peak-readiness",
            "chaos-engineering",
        ],
        urls=[
            ("Building Secure & Reliable Systems", "https://google.github.io/building-secure-and-reliable-systems/"),
        ],
    ),
    skill(
        name="security-incident-response",
        description=(
            "Respond to security crises with reliability in mind: contain, communicate, "
            "preserve evidence, eradicate, and recover — coordinated with SRE incident "
            "process. Use for suspected compromise and security+reliability incidents."
        ),
        domain="security",
        sources=["Building Secure & Reliable Systems Ch17–18", "SRE Book 2e Ch22 examples"],
        when=[
            "Suspected breach / account takeover",
            "Supply-chain security event",
            "Joint Sec+SRE response",
        ],
        principles=[
            "Do not tip off attackers prematurely; coordinate containment carefully.",
            "Preserve forensic evidence while protecting customers.",
            "Recovery sequencing: eject, mitigate immediate harm, long-term harden.",
            "Use incident roles; add security lead alongside IC.",
        ],
        workflow=[
            "Engage security; establish shared state doc with need-to-know.",
            "Scope compromise; contain credentials/access paths.",
            "Assess reliability impact; protect CUJs.",
            "Eradicate + rotate; recover services deliberately.",
            "Post-incident: blameless+forensic learning; track hardenings.",
        ],
        decisions=[
            "If unsure criminal/legal → involve legal early.",
        ],
        output=dedent(
            """\
            # Security incident worksheet
            - Suspected scope:
            - Containment actions:
            - Evidence preserved:
            - Customer/reliability impact:
            - Recovery / hardenings:
            """
        ),
        anti=["Public debug that educates attackers.", "Wiping systems before capture."],
        related=["crisis-management", "incident-management", "security-reliability-design"],
        urls=[
            ("Building Secure & Reliable Systems", "https://google.github.io/building-secure-and-reliable-systems/"),
        ],
    ),
    # --- AI & modern ---
    skill(
        name="ai-supports-sre",
        description=(
            "Use AI as an SRE force multiplier safely: triage assistance, telemetry "
            "interrogation, toil reduction, and bounded autonomy — from SRE Book 2e "
            "Ch21. Use when adopting AI ops tools or agentic incident helpers."
        ),
        domain="ai",
        sources=["SRE Book 2e Ch21", "SRE Book 2e Ch10 (AI in IR)"],
        when=[
            "Evaluating AIOps / AI on-call assistants",
            "Using AI during incidents or postmortems",
            "Designing autonomy levels for remediation agents",
        ],
        principles=[
            "AI changes fast — optimize for durable principles, not one vendor feature.",
            "Humans remain accountable for risky production actions.",
            "Hierarchy of production health still applies; AI assists each layer.",
            "Prefer AI for situational awareness, hypothesis generation, draft comms/postmortems — with verification.",
            "Path to autonomy requires guardrails, evals, and audit (AI Operator north star).",
        ],
        workflow=[
            "Pick a narrow use case (triage summary, log cluster, draft RCA).",
            "Define success metric (MTTA↓, toil hours↓) and failure mode (hallucination).",
            "Require citation of telemetry/evidence in AI outputs.",
            "Shadow mode vs human baseline.",
            "Allow write/remediation actions only behind policy + kill switch.",
            "Review weekly for wrong advice that almost shipped.",
        ],
        decisions=[
            "If AI suggests prod mutation → require human confirm unless explicitly allowlisted and reversible.",
            "If confidence without evidence → discard.",
        ],
        output=dedent(
            """\
            # AI-for-SRE adoption plan
            - Use case:
            - Autonomy level:
            - Guardrails / evals:
            - Success metric:
            - Kill switch:
            """
        ),
        anti=[
            "Autonomous remediations without audit.",
            "Trusting AI timelines without clock verification.",
            "Replacing on-call training with chatbot dependence.",
        ],
        related=["automation-tooling", "incident-management", "learning-from-incidents", "sre-supports-ai"],
        urls=[
            ("SRE Book 2e", "https://sre.google/books/"),
            ("2e blog — AI themes", "https://cloud.google.com/blog/products/devops-sre/sre-book-second-edition"),
        ],
        extras=dedent(
            """\
            ## Safe AI assist patterns

            | Pattern | OK? | Notes |
            |---------|-----|-------|
            | Summarize state doc | Yes | Verify entities |
            | Rank hypotheses from metrics | Yes | Demand chart/query cites |
            | Draft customer comms | Yes | Human approve |
            | Auto-rollback prod | Only with policy | Reversible + allowlisted |
            | Delete data / rotate all keys | No autonomous | Human + security |
            """
        ),
    ),
    skill(
        name="sre-supports-ai",
        description=(
            "Operate AI/ML systems reliably: AI SLOs, accelerator capacity, model "
            "qualification, observability of nondeterministic systems, and safety — "
            "from SRE Book 2e Ch20. Use when productionizing models/agents/GPU fleets."
        ),
        domain="ai",
        sources=["SRE Book 2e Ch20"],
        when=[
            "Launching AI features",
            "GPU/TPU fleet reliability",
            "Defining SLOs for model serving",
            "Qualifying new models/architectures",
        ],
        principles=[
            "AI reliability includes serving latency/availability AND quality/safety dimensions.",
            "Accelerators need SLO-eligibility thinking, fungibility, and utilization/loss frameworks.",
            "Qualify models and hardware continuously — not one-time.",
            "Observability must handle nondeterminism and pipeline data risks.",
            "Security/compliance threats differ for model weights, prompts, and training data.",
        ],
        workflow=[
            "Define CUJs: interactive serving, batch inference, training pipeline.",
            "Set SLIs: availability, latency, freshness of models, quality proxies, safety filters.",
            "Plan capacity: accelerators, power, scheduling, demand shaping.",
            "Add eval gates for model promotion (canary models).",
            "Instrument failure modes unique to AI (OOM, thermal, drift, tool errors).",
            "Document rollback to previous model/config.",
        ],
        decisions=[
            "If quality regresses but infra green → still a launch abort.",
            "If accelerators scarce → prioritize CUJs + efficiency work.",
        ],
        output=dedent(
            """\
            # AI reliability plan
            - CUJs:
            - SLIs/SLOs (infra + quality/safety):
            - Capacity / accelerator plan:
            - Qualification gates:
            - Rollback:
            """
        ),
        anti=["Only uptime SLOs for LLM features.", "One-shot model launch without eval canary."],
        related=["sli-slo-design", "capacity-planning", "canarying-releases", "ai-supports-sre"],
        urls=[
            ("SRE Book 2e", "https://sre.google/books/"),
            ("2e blog", "https://cloud.google.com/blog/products/devops-sre/sre-book-second-edition"),
        ],
    ),
    skill(
        name="cloud-reliability",
        description=(
            "Apply SRE in cloud and hybrid environments: shared responsibility, managed "
            "services, multi-cloud observability, and platform trends from Google SRE "
            "2e and sre.google/cloud. Use for cloud architecture and ops model design."
        ),
        domain="ai",
        sources=["SRE Book 2e Ch3/22", "https://sre.google/cloud/"],
        when=[
            "Cloud migration reliability design",
            "Shared responsibility debates",
            "Hybrid/multi-cloud observability",
        ],
        principles=[
            "Cloud shifts undifferentiated work but not accountability for user journeys.",
            "Managed services need explicit SLIs mapping provider SLAs ≠ your CUJ SLOs.",
            "OpenTelemetry and portable telemetry reduce lock-in of insight.",
            "Design for provider failure domains and control-plane outages.",
        ],
        workflow=[
            "Map CUJs to cloud components + shared responsibility.",
            "Translate provider SLAs into your error budget math carefully.",
            "Instrument app-level SLIs above infrastructure metrics.",
            "Plan for control-plane and identity failures.",
            "Test restore/failover across zones/regions you claim.",
        ],
        decisions=[
            "If relying on provider SLA alone → insufficient for customer SLO.",
        ],
        output=dedent(
            """\
            # Cloud reliability map
            - CUJ → components:
            - Shared responsibility notes:
            - App SLIs vs provider metrics:
            - Failure drills:
            """
        ),
        anti=["Assuming multi-AZ checkbox equals tested failover."],
        related=["monitoring-observability", "disaster-planning", "sli-slo-design"],
        urls=[
            ("SRE on Google Cloud", "https://sre.google/cloud/"),
            ("SRE Book 2e", "https://sre.google/books/"),
        ],
    ),
    skill(
        name="sre-in-diverse-environments",
        description=(
            "Adapt SRE practices for startups, solo SRE, hybrid/legacy, and constrained "
            "orgs — from SRE Book 2e Ch22. Use when classic Google-scale patterns do not "
            "fit and you need pragmatic reliability."
        ),
        domain="ai",
        sources=["SRE Book 2e Ch22", "Workbook Ch1/19–21"],
        when=[
            "First SRE in a startup",
            "Legacy/mainframe adjacent systems",
            "Severe staffing constraints",
        ],
        principles=[
            "Principles scale down; org charts may not.",
            "Start with SLOs on the few CUJs that pay the bills.",
            "Buy/borrow platform capabilities before building Google clones.",
            "Document constraints honestly; design around them.",
        ],
        workflow=[
            "List constraints (staff, access, change windows, legacy).",
            "Pick minimal viable SRE set: SLO, paging hygiene, postmortem, rollback.",
            "Automate the noisiest toil first.",
            "Expand engagement as trust grows.",
        ],
        decisions=[
            "If solo → ruthlessly limit scope; escalate org risk visibly.",
        ],
        output=dedent(
            """\
            # Pragmatic SRE plan
            - Constraints:
            - MVP practices:
            - 90-day roadmap:
            - Explicit non-goals:
            """
        ),
        anti=["Boiling the ocean with full Google clone on day one."],
        related=["sre-foundations", "sli-slo-design", "sre-engagement-model"],
        urls=[
            ("SRE Book 2e", "https://sre.google/books/"),
            ("How SRE Relates to DevOps", "https://sre.google/workbook/how-sre-relates/"),
        ],
    ),
    # --- Org ---
    skill(
        name="sre-culture",
        description=(
            "Build generative reliability culture: psychological safety, learning, "
            "Westrum typology, and DORA-aligned practices from SRE Book 2e. Use when "
            "culture blocks SRE adoption or blameless learning."
        ),
        domain="organization",
        sources=["SRE Book 2e Ch4", "Workbook Ch10/21"],
        when=[
            "Blame culture after outages",
            "SRE transformation stalled",
            "Leadership asks how to 'install SRE culture'",
        ],
        principles=[
            "Culture enables or kills SRE practices.",
            "Generative cultures learn from failure; pathological cultures hide it.",
            "Error budgets and blameless postmortems are cultural mechanisms, not paperwork.",
            "Training and confidence benchmarks sustain culture.",
        ],
        workflow=[
            "Assess current culture signals (postmortem honesty, freeze politics, hero worship).",
            "Install one ritual well (blameless PM or error budget meeting).",
            "Align incentives: do not punish reported near-misses.",
            "Show leaders trend data linking learning → fewer repeats.",
        ],
        decisions=[
            "If execs demand names for blame → escalate as transformation risk.",
        ],
        output=dedent(
            """\
            # Culture intervention
            - Current signals:
            - Ritual to install:
            - Incentive changes:
            - Success measure:
            """
        ),
        anti=["Postmortems as prosecution.", "Hero culture as staffing plan."],
        related=["learning-from-incidents", "organizational-change", "error-budget-policy"],
        urls=[
            ("SRE Book 2e", "https://sre.google/books/"),
            ("Postmortem Culture", "https://sre.google/sre-book/postmortem-culture/"),
        ],
    ),
    skill(
        name="sre-hiring-training",
        description=(
            "Hire and train SREs using Google-inspired attributes, antipatterns, and "
            "career paths from SRE Book 2e and classic onboarding chapters. Use for "
            "hiring loops, ramp plans, and career frameworks."
        ),
        domain="organization",
        sources=["SRE Book 2e Ch5", "SRE Book 1e Ch28"],
        when=[
            "Building SRE hiring loop",
            "New hire ramp to on-call",
            "Career ladder design",
        ],
        principles=[
            "Successful SREs combine systems thinking, coding, troubleshooting, and collaboration.",
            "Hiring antipatterns: pure ops clones, pure SWE with no prod curiosity, hero-only filters.",
            "Training is organized exposure to production with safety nets.",
            "IC career paths must reward reliability impact, not only features.",
        ],
        workflow=[
            "Define role attributes and interview signals.",
            "Build ramp: architecture → shadow on-call → primary with backup.",
            "Set milestones to on-call readiness.",
            "Pair learning plan with real project ownership.",
        ],
        decisions=[
            "If candidate strong SWE but weak prod debug → train deliberately or hire elsewhere.",
        ],
        output=dedent(
            """\
            # Hiring/training plan
            - Role attributes:
            - Loop / signals:
            - 30/60/90 ramp:
            - On-call readiness gate:
            """
        ),
        anti=["Throwing new hires primary on-call week one.", "No engineering interview for 'SRE'."],
        related=["on-call-excellence", "learning-path-sre", "sre-foundations"],
        urls=[
            ("Accelerating SREs to On-Call", "https://sre.google/sre-book/accelerating-sre-on-call/"),
            ("SRE Book 2e", "https://sre.google/books/"),
        ],
    ),
    skill(
        name="sre-org-structures",
        description=(
            "Choose SRE organizational structures: centralized, embedded, hybrid, and "
            "maturity models from SRE Book 2e. Use when designing or reorging SRE."
        ),
        domain="organization",
        sources=["SRE Book 2e Ch6", "Workbook Ch20"],
        when=[
            "Reorg / creating SRE org",
            "Choosing embedded vs central platform SRE",
            "Maturity assessment",
        ],
        principles=[
            "Structure follows engagement intent and scale.",
            "Hybrid models often win: platform core + embedded reliability partners.",
            "Maturity matrices help; vanity scorecards harm.",
            "On-call design must match structure.",
        ],
        workflow=[
            "Clarify goals: platform leverage vs product depth.",
            "Pick structure; define interfaces and ownership of paging.",
            "Pilot; measure outcomes (SLO health, toil, launch support).",
            "Avoid scorecard theater; use few outcome metrics.",
        ],
        decisions=[
            "If every team wants embedded SRE but staff is tiny → central platform first.",
        ],
        output=dedent(
            """\
            # Org design brief
            - Goals:
            - Structure choice:
            - Interfaces / ownership:
            - Metrics:
            """
        ),
        anti=["Reorg as substitute for SLOs.", "Scorecards without action."],
        related=["sre-engagement-model", "sre-culture", "platform-engineering-sre"],
        urls=[
            ("SRE Team Lifecycles", "https://sre.google/workbook/team-lifecycles/"),
            ("SRE Book 2e", "https://sre.google/books/"),
        ],
    ),
    skill(
        name="sre-engagement-model",
        description=(
            "Design SRE engagement models: PRR-style gates, tiered engagement, "
            "outcomes-focused partnerships, and exit criteria — from Workbook and Book "
            "2e. Use when taking on or offboarding services."
        ),
        domain="organization",
        sources=["Workbook Ch18", "SRE Book 2e Ch7", "SRE Book 1e Ch32"],
        when=[
            "Service wants SRE support",
            "Defining production readiness",
            "Ending or pivoting an engagement",
        ],
        principles=[
            "Engagements need shared objectives, roles, and success metrics.",
            "Intent / impact / value should be explicit.",
            "Models: kitchen-sink, embedded, infra, tools, consulting, blended.",
            "Engagements should pivot with outcomes — not become infinite tickets.",
        ],
        workflow=[
            "Scope service CUJs and current maturity.",
            "Choose engagement type and staffing.",
            "Set entry gates (SLO, paging, rollback, owners).",
            "Define quarterly outcomes and exit/pivot criteria.",
            "Review; renew or end deliberately.",
        ],
        decisions=[
            "If product refuses error budgets → do not fake engagement.",
        ],
        output=dedent(
            """\
            # Engagement brief
            - Service:
            - Model:
            - Entry gates:
            - Outcomes (90d):
            - Exit/pivot criteria:
            """
        ),
        anti=["Infinite SRE ownership without product accountability."],
        related=["reliable-launches", "sli-slo-design", "sre-org-structures"],
        urls=[
            ("SRE Engagement Model", "https://sre.google/workbook/engagement-model/"),
            ("Evolving Engagement Model", "https://sre.google/sre-book/evolving-sre-engagement-model/"),
        ],
    ),
    skill(
        name="operational-overload",
        description=(
            "Detect and recover from operational overload: interrupts, paging load, "
            "and embedding SRE to recover — from Google SRE. Use when a team is drowning."
        ),
        domain="organization",
        sources=["Workbook Ch17", "SRE Book 1e Ch29–30"],
        when=[
            "Team interrupt load unsustainable",
            "Toil and pages crush project work",
            "Rescue engagement requested",
        ],
        principles=[
            "Overload hides problems and creates more incidents.",
            "Measure interrupts; set explicit reclaim plan.",
            "Temporarily reduce scope / freeze features if needed to recover.",
            "Embedding help should transfer capability, not create dependency forever.",
        ],
        workflow=[
            "Quantify pages, tickets, after-hours, project time.",
            "Declare overload; agree recovery window with leadership.",
            "Cut noise; defer noncritical work; automate top toil.",
            "Staff recovery; set exit criteria for helpers.",
            "Reassess in 4–6 weeks with numbers.",
        ],
        decisions=[
            "If leadership refuses scope cut → document risk; escalate.",
        ],
        output=dedent(
            """\
            # Overload recovery plan
            - Metrics now:
            - Scope cuts:
            - Noise/toil actions:
            - Help embedded:
            - Exit criteria:
            """
        ),
        anti=["Heroics as strategy.", "Help that never leaves."],
        related=["alert-noise-reduction", "eliminating-toil", "on-call-excellence"],
        urls=[
            ("Recovering from Overload", "https://sre.google/workbook/recovering-from-overload/"),
            ("Dealing with Interrupts", "https://sre.google/sre-book/dealing-with-interrupts/"),
            ("Embedding SRE to Recover", "https://sre.google/sre-book/operational-overload/"),
        ],
    ),
    skill(
        name="sre-communication",
        description=(
            "Improve SRE communication and collaboration: production meetings, "
            "stakeholder updates, and cross-team clarity from Google SRE. Use for "
            "meeting design and stakeholder management."
        ),
        domain="organization",
        sources=["SRE Book 1e Ch31 + App F", "Workbook processes chapters"],
        when=[
            "Production meeting redesign",
            "Stakeholder trust issues",
            "Cross-team incident friction",
        ],
        principles=[
            "Regular production meetings with data beat status theater.",
            "Write for the audience; executives need impact and decisions.",
            "Shared vocabulary (SLO, budget, severity) reduces conflict.",
        ],
        workflow=[
            "Define meeting purpose, attendees, and artifacts.",
            "Standard agenda: SLO/budget, incidents, risks, decisions.",
            "Publish notes with owners/dates.",
            "Kill meetings that produce no decisions.",
        ],
        decisions=[
            "If meeting >30–45m without decisions → redesign.",
        ],
        output=dedent(
            """\
            # Comms / meeting design
            - Purpose:
            - Agenda:
            - Artifacts:
            - Decision log method:
            """
        ),
        anti=["Meetings as blame sessions.", "No written decisions."],
        related=["production-meetings", "incident-management", "sre-engagement-model"],
        urls=[
            ("Communication and Collaboration", "https://sre.google/sre-book/communication-and-collaboration-in-sre/"),
            ("Example Production Meeting", "https://sre.google/sre-book/production-meeting/"),
        ],
    ),
    skill(
        name="production-meetings",
        description=(
            "Run effective production meetings using Google SRE agendas: SLO health, "
            "incidents, risks, and actions. Use for weekly/biweekly prod reviews."
        ),
        domain="organization",
        sources=["SRE Book 1e App F", "SRE Book 1e Ch31"],
        when=[
            "Starting a prod meeting",
            "Meeting has become status spam",
        ],
        principles=[
            "Data first: budgets, burns, pages, launch risks.",
            "Decisions and owners required.",
            "Timebox; escalate blockers.",
        ],
        workflow=[
            "Prepare dashboards beforehand.",
            "Review SLO/budget exceptions.",
            "Review incidents and overdue actions.",
            "Surface upcoming risky changes.",
            "Record decisions; follow up next meeting.",
        ],
        decisions=[
            "If same risk repeats 3 meetings → convert to tracked project.",
        ],
        output=dedent(
            """\
            # Prod meeting notes
            - SLO/budget:
            - Incidents / actions:
            - Risks:
            - Decisions:
            """
        ),
        anti=["Reading tickets aloud without decisions."],
        related=["sre-communication", "error-budget-policy", "outage-tracking"],
        urls=[
            ("Example Production Meeting Minutes", "https://sre.google/sre-book/production-meeting/"),
        ],
    ),
    skill(
        name="organizational-change",
        description=(
            "Drive organizational change for SRE adoption: stakeholders, incremental "
            "change, and resistance handling from the SRE Workbook. Use for "
            "transformations and reliability programs."
        ),
        domain="organization",
        sources=["Workbook Ch21", "SRE Book 2e Ch4/6"],
        when=[
            "Company-wide SRE adoption",
            "Resistance to error budgets",
            "Changing on-call or launch process",
        ],
        principles=[
            "Change is a process with sponsors, early wins, and communication.",
            "Start where pain is acknowledged.",
            "Codify wins into policy/platform so they survive reorgs.",
        ],
        workflow=[
            "Map stakeholders and objections.",
            "Pick a pilot with visible pain and willing partners.",
            "Deliver measurable win (noise↓ or budget clarity).",
            "Broadcast; expand; institutionalize.",
        ],
        decisions=[
            "If no executive sponsor → limit ambition; build evidence first.",
        ],
        output=dedent(
            """\
            # Change plan
            - Sponsor:
            - Pilot:
            - Success metric:
            - Expand criteria:
            """
        ),
        anti=["Big-bang reorg without pilot.", "Policy without enablement."],
        related=["sre-culture", "sre-org-structures", "error-budget-policy"],
        urls=[
            ("Organizational Change Management", "https://sre.google/workbook/organizational-change/"),
        ],
    ),
    skill(
        name="learning-path-sre",
        description=(
            "Guide an SRE learning path from Google canonical books through practical "
            "skills in this pack: sequenced study + practice projects. Use when "
            "onboarding, self-study, or building a curriculum."
        ),
        domain="organization",
        sources=["SRE Book 1e", "Workbook", "SRE Book 2e", "BSRS"],
        when=[
            "New SRE onboarding curriculum",
            "Self-study plan",
            "'What should I read/do next?'",
        ],
        principles=[
            "Read principle then practice (Book ↔ Workbook pairs).",
            "Learn by shipping: SLO, alert, postmortem, canary, automation.",
            "Add 2e AI/cloud chapters once foundations are solid.",
            "Security+reliability is part of modern SRE literacy.",
        ],
        workflow=[
            "Assess level: aspiring / practitioner / leader.",
            "Assign path from docs/learning-paths/.",
            "Pair each reading with a hands-on skill exercise.",
            "Review artifacts (SLO doc, noise report, PM) with a mentor.",
            "Graduate to AI and platform skills.",
        ],
        decisions=[
            "If no production access → use historical incident reports + design exercises (NALSD).",
        ],
        output=dedent(
            """\
            # Personal SRE curriculum
            - Level:
            - 4-week plan (read + exercise):
            - Artifacts to produce:
            - Mentor checkpoints:
            """
        ),
        anti=["Only reading with no practice.", "Jumping to AIOps before SLOs."],
        related=["sre-foundations", "sli-slo-design", "incident-management", "ai-supports-sre"],
        urls=[
            ("SRE Book TOC", "https://sre.google/sre-book/table-of-contents/"),
            ("Workbook TOC", "https://sre.google/workbook/table-of-contents/"),
            ("SRE books hub", "https://sre.google/books/"),
            ("BSRS", "https://google.github.io/building-secure-and-reliable-systems/"),
        ],
        extras=dedent(
            """\
            ## Suggested 6-week practitioner path

            1. Foundations + risk + SLIs/SLOs → produce SLO doc
            2. Monitoring + burn alerts + noise reduction → alert PR
            3. On-call + incident + troubleshooting → tabletop
            4. Postmortem + error budget policy → policy draft
            5. Canary + config + overload → design review notes
            6. Automation + AI-assist principles → small toil bot (shadow)
            """
        ),
    ),
    skill(
        name="pager-hygiene",
        description=(
            "Establish pager hygiene standards: what deserves a page, runbook links, "
            "ownership, severity, and handoff quality. Use as a lightweight companion "
            "to alert-noise-reduction and on-call-excellence."
        ),
        domain="operations",
        sources=["SRE Book 1e Ch10–11", "Workbook Ch5/8"],
        when=[
            "Creating a new alert",
            "Alert review councils",
            "On-call quality regressions",
        ],
        principles=[
            "Page only for urgent, user-impacting, actionable problems.",
            "Every page has a runbook and an owner team.",
            "Severity vocabulary is shared org-wide.",
            "Silent pages (no runbook) are bugs.",
        ],
        workflow=[
            "For each new page: assert user impact, urgency, action.",
            "Attach runbook with diagnose → mitigate → escalate.",
            "Set urgency and routing; avoid dual primary pages.",
            "Review pages quarterly; delete/demote ruthlessly.",
        ],
        decisions=[
            "If 'FYI' → never page; ticket/Slack.",
        ],
        output=dedent(
            """\
            # Alert quality checklist
            - User impact?:
            - Action?:
            - Runbook URL:
            - Owner:
            - Page vs ticket:
            """
        ),
        anti=["Informational pages.", "Orphan alerts."],
        related=["alert-noise-reduction", "alerting-on-slos", "on-call-excellence"],
        urls=[
            ("Practical Alerting", "https://sre.google/sre-book/practical-alerting/"),
            ("Alerting on SLOs", "https://sre.google/workbook/alerting-on-slos/"),
        ],
    ),
    skill(
        name="availability-math",
        description=(
            "Use availability math tactically: nines tables, downtime budgets, and "
            "error-budget arithmetic for planning and communication. Use when converting "
            "SLOs to allowed downtime/failure counts."
        ),
        domain="foundations",
        sources=["SRE Book 1e App A", "Workbook Ch2"],
        when=[
            "Explaining what 99.9% means in minutes",
            "Computing allowed errors from traffic",
            "Comparing SLO options",
        ],
        principles=[
            "Nines map to concrete downtime; use tables, do not guess.",
            "Budget in events is often clearer than abstract percentages.",
            "Window choice (28d/30d/quarter) changes operational behavior.",
        ],
        workflow=[
            "Pick SLO % and window.",
            "Convert to allowed downtime and/or bad events given traffic.",
            "Show what a single incident consumes as % of budget.",
            "Use in policy and alert design conversations.",
        ],
        decisions=[
            "If stakeholders argue nines without minutes → show the table.",
        ],
        output=dedent(
            """\
            # Budget arithmetic
            - SLO / window:
            - Allowed downtime:
            - Expected events:
            - Allowed bad events:
            - Example incident cost:
            """
        ),
        anti=["Marketing five-nines without budget math."],
        related=["sli-slo-design", "error-budget-policy", "alerting-on-slos"],
        urls=[
            ("Availability Table", "https://sre.google/sre-book/availability-table/"),
            ("Implementing SLOs", "https://sre.google/workbook/implementing-slos/"),
        ],
        extras=dedent(
            """\
            ## Quick reference (approx downtime / month)

            | Availability | Downtime / month |
            |--------------|------------------|
            | 99% | ~7.3 h |
            | 99.9% | ~43.8 m |
            | 99.99% | ~4.4 m |
            | 99.999% | ~26 s |
            """
        ),
    ),
    skill(
        name="chaos-engineering",
        description=(
            "Design and run chaos / resilience experiments the Google Cloud + Principles "
            "of Chaos way: CUJ steady-state, hypotheses, blast radius, basics-before-"
            "cleverness, dry/isolated first, evidence ladders, and remediations. Use for "
            "chaos planning, fault injection, game days, or blast-radius reviews."
        ),
        domain="resilience",
        sources=[
            "SRE Book 1e Ch17 (testing themes)",
            "SRE Book 2e Ch14/17",
            "Google Cloud chaos engineering guidance",
            "Principles of Chaos Engineering",
        ],
        when=[
            "Planning chaos experiments or game days",
            "Fault injection / resilience rehearsal",
            "Validating degrade modes and abort criteria",
            "Turning postmortems into executable failure hypotheses",
        ],
        principles=[
            "Unit of value is a verified engineering decision for a customer journey — not scenario count.",
            "Build a hypothesis around measurable steady state (SLI/SLO proxies), then try to disprove it.",
            "Basics before cleverness: cover proven incident classes before novel multi-fault art.",
            "Blast chains matter more than isolated component kills; model shared deps and amplifiers.",
            "Minimize blast radius; dry/isolated and nonprod first; production only with written RoE.",
            "Silence is failure: if detection would not page, the experiment found an observability gap.",
            "Label evidence: observed config → hypothesized → reproduced behavior; unknown ≠ pass.",
        ],
        workflow=[
            "Confirm CUJs and steady-state metrics (`sli-slo-design`); ask 'Don't I need an SLO?' if missing.",
            "Write RoE: scope, mode (dry / isolated / selective prod), abort criteria, approver, comms.",
            "Inventory proven failure classes from postmortems for this stack; schedule those first.",
            "Map topology neighborhood: callers, deps, shared pools, autoscalers, healthchecks.",
            "Optional: run a light STPA pass (`safety-engineering-stpa-cast`) for control-loop hazards.",
            "Design experiments: real-world variables, expected CUJ impact, affected vs not-affected.",
            "Execute with observability on; stop on abort; capture timelines and customer-visible signals.",
            "Score findings; rank remediations by blast radius × likelihood × detectability gap.",
            "Close with owners, verification tests, and whether the basic-bar cell is now covered.",
        ],
        decisions=[
            "If no steady-state / SLO → do readiness discovery; mark provisional; do not claim pass/fail.",
            "If only unit/integration tests exist → still useful, but do not call it chaos until deps + CUJ metrics are in play.",
            "If HC stays green while CUJ fails → treat as must-fix detection gap.",
            "If max replicas equals partition count → backlog soak is impossible; experiment must include that constraint.",
            "Combinations only after the basic bar for that stack is green or explicitly blocked with a plan.",
        ],
        output=dedent(
            """\
            # Chaos engagement brief
            - CUJs + steady state:
            - RoE / mode / abort:
            - Proven classes covered first:
            - Hypotheses (variable → expected CUJ effect):
            - Blast chain (affected / not-affected):
            - Evidence ladder per finding:
            - Remediations (ranked) + owners:
            - Detection gaps:
            - Follow-ups / basic-bar status:
            """
        ),
        anti=[
            "Breaking prod without RoE, abort, or steady-state metrics.",
            "Catalog of failure modes counted as coverage without execution.",
            "Scenario bingo disconnected from CUJs and remediations.",
            "Retry folklore without code/config evidence.",
            "Calling a green scorecard when sensors cannot see the CUJ.",
        ],
        related=[
            "testing-for-reliability",
            "designing-for-resilience",
            "cascading-failures",
            "safety-engineering-stpa-cast",
            "sli-slo-design",
            "disaster-planning",
            "seasonal-peak-readiness",
        ],
        urls=[
            ("Getting started with chaos engineering", "https://cloud.google.com/blog/products/devops-sre/getting-started-with-chaos-engineering"),
            ("Principles of Chaos Engineering", "https://principlesofchaos.org/"),
            ("Testing for Reliability", "https://sre.google/sre-book/testing-for-reliability/"),
        ],
        extras=dedent(
            """\
            ## Steady-state hypothesis template

            > While `<CUJ>` runs at `<load>`, `<SLI>` stays within `<bound>` for `<window>`
            > even if `<failure variable>` occurs. Abort if `<customer-visible abort>`.

            ## Experiment quality bar

            | Bar | Meaning |
            |-----|---------|
            | Journey-linked | Ties to a named CUJ / SLO |
            | Realistic | Failure happens in your stack (timeouts, drains, disk, deps) |
            | Observable | Would pages/alerts fire before customers complain? |
            | Contained | Blast radius + abort documented |
            | Actionable | Finding becomes a ranked fix or explicit risk accept |

            ## Basics-before-cleverness checklist

            - Deploy / config half-release and shallow health
            - Process death while HC green
            - Missing client timeouts vs LB idle
            - Dependency outage / stall with retry amplification
            - Queue/consumer scale ceilings (HPA/KEDA vs partitions)
            - Shared datastore writer cliffs and hot keys
            - Disk / connection / quota ceilings on stateful deps

            Novel multi-fault experiments come **after** these are executed or blocked with owners.
            """
        ),
    ),
    skill(
        name="seasonal-peak-readiness",
        description=(
            "Prepare for holidays, seasonality, and campaign peaks: dependency scorecards, "
            "proven-vs-forecast volume, freeze/war-room discipline, staggered scale, and "
            "GO/NO-GO abort criteria. Use for Black Friday/Cyber Monday, year-end, or any "
            "correlated traffic surge readiness review."
        ),
        domain="resilience",
        sources=[
            "SRE Book 2e Ch15 (capacity)",
            "SRE Book 1e Ch21–22 (overload/cascades)",
            "SRE Book 2e Ch17 (resilience design)",
            "Building Secure & Reliable Systems (disaster prestaging themes)",
        ],
        when=[
            "Holiday / BFCM / year-end readiness",
            "Seasonal or campaign traffic spikes",
            "Simultaneous HPA/floor raises across many services",
            "War-room GO/NO-GO before a peak window",
        ],
        principles=[
            "Last year's cleared volume is proof only if the same deps are healthy — not if every min replica was raised.",
            "Fragility + shared dependencies usually beat 'broker CPU looks fine'.",
            "Scale callers only after dependency cliffs are green; staggered beats simultaneous.",
            "Pre-scale without freeze + abort criteria increases Sev risk.",
            "Track sustain targets customers feel (lag, throttle≈0, CUJ SLOs), not only infra utilization.",
            "Unproven new paths in the peak window are first-class risks.",
        ],
        workflow=[
            "Define the peak window, CUJs, and success metrics (tie to `sli-slo-design` / SLOs).",
            "Build a demand table: current baseline vs last proven peak vs stress (+X%).",
            "Build a dependency scorecard: config/limit, live peak, headroom, simultaneous-scale risk (GO/NO-GO).",
            "List collision math: which callers share RDS, Dynamo, MSK connections, thrift pools, partition ceilings.",
            "Sequence work: fix blockers → freeze risky change → stagger floor raises → soft-ramp unproven paths.",
            "Prestaged ops: war room roster, dashboards, abort thresholds, comms, rollback owners (`disaster-planning`).",
            "Optional: chaos/game-day the top cliffs in dry/isolated mode (`chaos-engineering`).",
            "Publish GO / CONDITIONAL / NO-GO with explicit sustain targets and open gaps.",
        ],
        decisions=[
            "Dep blockers open + all mins raised together → NO-GO.",
            "Deps green + freeze on + staggered scale → GO for proven-peak class volume.",
            "Want +X% beyond proven → CONDITIONAL; abort on first cliff (lag, throttles, conn, disk).",
            "If enrich/consumer maxReplicas == partitions → do not treat 'more pods' as the recovery plan.",
        ],
        output=dedent(
            """\
            # Seasonal peak readiness
            - Window / CUJs / success metrics:
            - Demand: now vs proven peak vs stress:
            - Dependency scorecard (GO/NO-GO):
            - Collision / shared-fate notes:
            - Sequence (deps → freeze → stagger):
            - War room / abort thresholds:
            - Decision: GO | CONDITIONAL | NO-GO
            - Open gaps (do not pretend closed):
            """
        ),
        anti=[
            "Raising every Confluence/HPA floor at once into known throttling deps.",
            "Treating last year as automatic proof without a live scorecard.",
            "No freeze / no abort / no war-room owner.",
            "Planning catch-up with horizontal scale that physically cannot exist.",
        ],
        related=[
            "capacity-planning",
            "handling-overload",
            "cascading-failures",
            "disaster-planning",
            "chaos-engineering",
            "sli-slo-design",
            "reliable-launches",
        ],
        urls=[
            ("SRE Book 2e", "https://sre.google/books/"),
            ("Addressing Cascading Failures", "https://sre.google/sre-book/addressing-cascading-failures/"),
            ("Handling Overload", "https://sre.google/sre-book/handling-overload/"),
            ("Building Secure & Reliable Systems", "https://google.github.io/building-secure-and-reliable-systems/"),
        ],
        extras=dedent(
            """\
            ## Dependency scorecard columns

            | Layer | Config / limit | Live peak | Headroom | Simultaneous scale? |
            |-------|----------------|-----------|----------|---------------------|
            | (fill per critical dep) | | | | GO / NO-GO / BLOCKER |

            ## Sustain targets (examples — adapt to CUJs)

            - Journey lag / freshness within agreed bound at peak
            - Critical store throttles ≈ 0 sustained
            - Shared DB CPU under agreed ceiling
            - Broker disk / connection count under cliff with alarm lead time
            - No deploys outside freeze except break-glass

            ## Agent interview (ask before drafting GO)

            1. What is the peak window and which CUJs must hold?
            2. What volume did we **prove** last peak vs what are we forecasting?
            3. Which shared deps do many callers hit if floors rise together?
            4. Where is horizontal scale impossible (partition / connection / quota ceilings)?
            5. What is frozen, who runs the room, and what aborts a scale-up?
            """
        ),
    ),
]
