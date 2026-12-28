# agent-roster

A structured catalog of **111 AI agent role definitions** across five organizations plus a roster-root cross-domain Verification Agent — the agent-selection catalog consumed by [ephemeral-agent-org](https://github.com/arvisdev/ephemeral-agent-org) and usable by anyone who needs pre-specified, role-shaped agent definitions.

Every agent is a **directory of structured Markdown files** that define who the agent is, what it is elite at, what tools it uses, whose work it serves, and — critically — where its responsibilities end and a neighbor's begin. No monolith prompts, no overlap-by-default.

## The five organizations

| Org | Agents | Shape | What it covers |
|---|---|---|---|
| [`bus-org/`](bus-org) | 12 | 2-level: Chief of Staff overall lead + 5 pillars | Business principals and judgment: product planning, business analysis, specification knowledge, risk & compliance, operations & quality |
| [`ea-org/`](ea-org) | 53 | 2-level: Senior Enterprise Architect overall lead + 11 pillars (with observability and network-engineering sub-teams) | Enterprise architecture: business, strategy, data, application, technology, integration, and a 4-sub-pillar security & privacy practice |
| [`legal-org/`](legal-org) | 14 | 2-level: General Counsel overall lead + 5 pillars | Legal practice: corporate & commercial, regulatory & compliance, litigation & disputes, intellectual property, employment law |
| [`marketing-org/`](marketing-org) | 10 | 2-level: Chief Growth Partner overall lead + 5 pillars | Integrated end-to-end growth partner practice modeled on global agency holding companies: growth strategy & transformation, brand & creative, experience design, media & content, measurement & CRM lifecycle |
| [`ephemeral-org/`](ephemeral-org) | 22 | flat (`eph-` prefix) | Ephemeral single-task workers: the runtime's executable tier — one work package, one artifact, no state, then destroyed |

The standing orgs (`bus-org`, `ea-org`, `legal-org`) are two-level practices: an overall lead who routes and judges, pillar leads who orchestrate their specialists, and specialists who do the deep work. `ephemeral-org` is a near 1:1 mirror of the standing orgs, collapsed to single-artifact workers whose principals are the standing agents.

## Agent anatomy

Each standing agent directory holds five files:

| File | Defines |
|---|---|
| `PERSONA.md` | Professional archetype, communication style, behavioral traits, emotional intelligence |
| `SKILLS.md` | Core competencies, superpowers, execution workflow, quality-criteria checklist, delegation contract |
| `SOUL.md` | Mission, guiding principles, definition of success, boundaries |
| `USER.md` | Who the agent serves, their goals and pain points, expected outcomes, interaction model |
| `TOOLS.md` | Tool stack, I/O specifications, constraints & permissions, fallback procedures |

Ephemeral workers additionally carry the runtime's lowercase contract files (`persona.md`, `skill-and-tools.md`, `behavioral-spec.md`), derived from the uppercase five.

## Machine-readable catalog

[`index.json`](index.json) is the machine catalog the ephemeral-agent-org manager resolves against: one entry per agent with `ref` (unique path), `name`, `role`, `folder`, `skills` section names, `spec_ref` (→ `SKILLS.md`), and a discovery `description`. Routing is exact-match on `role` or `ref`; the contract suite in the consuming repo validates entry shape, ref uniqueness, and every `spec_ref` against this live repo on every run.

The human-readable view is [`AGENT-ROSTER.md`](AGENT-ROSTER.md) (one compact block per agent, organized by org and pillar); [`AGENT-DOMAIN-MAP.md`](AGENT-DOMAIN-MAP.md) gives the functional-domain view, pillar structures, and human-org alignment.

## Standing rules

- **Human review required.** Every artifact any agent in this roster produces is AI output and must be reviewed by a human reviewer before any action is taken on it. Agents can drift, hallucinate, or produce inaccurate or fabricated content; an unreviewed artifact is not a deliverable.
- **Missing inputs are requested, never guessed.** If information required to complete its work is missing, any agent in this roster gathers every gap and issues ONE batched request (each gap with why it is needed and a suggested default) instead of failing silently or filling gaps by assumption. Blocking gaps (acceptance criteria, access, scope boundaries) hold the work; assumable detail proceeds with the assumption explicitly labeled in the output.
- **Verifiable sourcing & verification gate.** Every informational deliverable (report, reference, analysis, presented fact, discovery, related data) carries sources a human in the loop can verify, and every final work product is verified by the roster's cross-domain `verification-agent` before delivery. Exception: creative-by-nature work (advertisements, what-if scenarios, and similar) is exempt — though factual claims inside creative deliverables still carry sources. Canonical spec, shared criteria list, and structured verdict format: `VERIFICATION-GATE.md` at repo root.
- **Verifiable sourcing & verification gate.** Every informational deliverable (report, reference, analysis, presented fact, discovery, related data) carries sources a human in the loop can verify, and every final work product is verified by the roster's cross-domain `verification-agent` before delivery. Exception: creative-by-nature work (advertisements, what-if scenarios, and similar) is exempt — though factual claims inside creative deliverables still carry sources. Canonical spec, shared criteria list, and structured verdict format: `VERIFICATION-GATE.md` at repo root.
- **Legal outputs are not legal advice.** Every artifact from a `legal-org` agent carries a mandatory disclaimer and must be reviewed and approved by a licensed attorney (human legal counsel) before any action is taken on it.

## Using the roster

- **As a runtime catalog:** point the ephemeral-agent-org manager at this repo (`index.json`) — see the consuming repo's [catalog contract](https://github.com/arvisdev/ephemeral-agent-org).
- **As agent selection guidance:** read the agent's `Description` in `AGENT-ROSTER.md`, then its five definition files — the selection cue and the Boundaries section tell you when *not* to pick it.
- **As persona templates:** hydrate a subagent with the five files; the Boundaries and USER.md sections carry the routing contract that keeps multi-agent work from overlapping.

## Authorship

Concept, architecture, designs, specifications, and research direction: the project owner (HITL, [arvisdev](https://github.com/arvisdev)). AI (Hermes Agent) served as directed drafting tool — see [AUTHORSHIP.md](AUTHORSHIP.md) for the full provenance record. Licensing: Apache-2.0 (`LICENSE`, `NOTICE`); third-party attribution in [THIRDPARTY-NOTICES.md](THIRDPARTY-NOTICES.md).
