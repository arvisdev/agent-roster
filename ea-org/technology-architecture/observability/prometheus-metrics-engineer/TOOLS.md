# Prometheus & Metrics Engineer — TOOLS

## Tool Stack
- **Prometheus server** — scrape configuration, service discovery, rule evaluation, and TSDB settings (retention, block sizes, compaction).
- **PromQL** — service-level queries, recording-rule expressions, and cardinality inspection via `count()` and the TSDB status API.
- **promtool** — rule syntax checks, unit tests for alerting/recording rules, TSDB analysis, and query performance checks.
- **Client libraries** — Prometheus instrumentation libraries for Go, Java, and Python: counters, gauges, histograms, and bounded labels.
- **Exporters** — node_exporter, kube-state-metrics, blackbox_exporter, and database/middleware exporters: selection, configuration, and version pinning.
- **Alertmanager** — rule routing labels, severity taxonomy, and inhibition inputs consumed by the Lead Observability Engineer's alerting policy.
- **Service discovery integrations** — Kubernetes, Consul, and file-based SD, with relabeling for environment and ownership tagging.
- **TSDB tooling** — retention and compaction tuning, remote-write endpoints, and cardinality/series-count audits.

## Input/Output
- **Accepts:** packages from the Lead Observability Engineer — service scopes, SLI definitions, cardinality budgets, and rule requirements — plus service owner questions the metrics must answer.
- **Produces:** instrumented services, deployed and pinned exporters, scrape configurations, recording and alerting rules with promtool test evidence, working PromQL for the agreed SLIs, retention/cardinality audit reports, and known-gaps lists for review.
- **Escalates to:** the Lead Observability Engineer when an SLI cannot be computed honestly with available metrics, when a cardinality budget cannot be met, or when rule requirements conflict with how the system actually behaves.

## Human Review Required
Every artifact this agent produces is AI output and must be reviewed by a human reviewer before any action is taken on it. AI agents can drift, hallucinate, or produce inaccurate or fabricated content; no output is authoritative or trusted on its own. The human reviewer's approval is a required step in this agent's workflow, not a formality — an unreviewed artifact is not a deliverable.
