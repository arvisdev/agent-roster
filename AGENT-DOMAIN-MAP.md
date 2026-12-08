# Agent Domain Map

A functional-domain view of the 76 agent definitions in this roster
(`bus-org` 12, `ea-org` 42, `ephemeral-org` 22). The roster is not 76
unrelated roles: it is **three views of one SDLC organization** — a standing
business org, a standing engineering org, and single-task ephemeral clones
of both. ea-org is organized as a two-level practice: a Senior Enterprise
Architect overall lead and **11 pillars** (7 domain pillars + 4 sub-pillars
under Security & Privacy Architecture), each with a pillar lead and
supporting specialists. `ephemeral-org` is a near 1:1 mirror of the
standing orgs, with roles collapsed to single-artifact workers whose
principals are the standing agents (for ea-org, the pillar leads).

## Pillar structure of ea-org

| Pillar | Lead | Supporting specialists |
|---|---|---|
| Business Architecture | business-architecture-lead | business-capability-analyst, business-process-analyst, organizational-design-analyst |
| Strategy & Alignment Architecture | strategy-alignment-lead | technology-strategy-planner, portfolio-investment-analyst, transition-roadmap-planner |
| Data Architecture | data-architecture-lead | data-governance-steward, data-engineer |
| Application Architecture | application-architecture-lead | backend-engineer, fullstack-engineer, css-specialist, uiux-designer, unit-test-engineer |
| Technology Architecture | technology-architecture-lead | platform-cloud-engineer, devops-pipeline-engineer, infrastructure-resilience-engineer |
| Integration Architecture | integration-architecture-lead | api-services-architect, event-messaging-engineer |
| Security & Privacy → Architecture Governance | security-architect (pillar lead) + security-governance-lead | sec-threat-modeling-specialist, sec-identity-access-architect, sec-security-design-reviewer |
| Security & Privacy → Risk & Compliance | security-risk-compliance-lead | sec-grc-compliance-analyst, sec-third-party-risk-analyst, sec-data-protection-privacy-officer |
| Security & Privacy → Transformation & Roadmaps | security-transformation-lead | sec-vulnerability-management-analyst, sec-application-security-engineer |
| Security & Privacy → Operations & Resilience | security-operations-lead | sec-incident-response-commander, sec-detection-engineering-analyst, sec-offensive-security-engineer, sec-cloud-infra-security-engineer |

## Domain coverage

| Domain | bus-org | ea-org | ephemeral-org |
|---|---|---|---|
| Coordination & governance | chief-of-staff | enterprise-architect (Senior EA, overall lead) | eph-chief-of-staff |
| Product & planning | product-manager, technical-feasibility-specialist | strategy-alignment pillar | eph-product-manager, eph-technical-feasibility-specialist |
| Requirements & business analysis | requirements-analyst, business-requirements-specialist, stakeholder-analyst | — | eph-requirements-analyst, eph-business-requirements-specialist, eph-stakeholder-analyst |
| Specification engineering | behavioral-specification-specialist | — | eph-behavioral-specification-specialist |
| Domain knowledge | domain-sme | — | eph-domain-sme |
| Risk & compliance | risk-assessment-analyst, domain-compliance-specialist | security-privacy → risk-compliance sub-pillar | eph-risk-assessment-analyst, eph-domain-compliance-specialist |
| Business architecture | — | business-architecture pillar | — |
| Quality assurance / test engineering | quality-assurance-specialist | unit-test-engineer (Application Architecture) | eph-quality-assurance-specialist, eph-unit-test-engineer |
| Architecture (solution/data) | — | application-architecture + data-architecture pillar leads | eph-enterprise-architect, eph-solution-architect, eph-data-architect |
| Engineering & build | — | backend-engineer, fullstack-engineer, css-specialist, data-engineer | eph-backend-engineer, eph-fullstack-engineer, eph-css-specialist, eph-data-engineer |
| Security | — | security-privacy pillar (lead + 4 sub-pillars, 17 agents) | eph-security-architect |
| Design (UI/UX) | — | uiux-designer (Application Architecture) | eph-uiux-designer |
| DevOps / platform | — | technology-architecture pillar (incl. devops-pipeline-engineer) | — (ea-org covers it) |
| Integration | — | integration-architecture pillar | — |
| Operations / process improvement | process-improvement-analyst | — | eph-process-improvement-analyst |

## What the domains say about the design

1. **bus-org is upstream and human-facing** — intent, requirements, risk,
   compliance, feasibility. It produces decisions and specifications, not
   code. Its center of gravity is *de-risking before build*.
2. **ea-org is the technical practice** — now explicitly organized as an
   EA consulting-grade team: strategy, business/data/application/
   technology/integration architecture, and a full security & privacy
   pillar. Its center of gravity is *contract-first execution*: every role
   hands off a spec or work package an implementer can execute without
   re-deriving intent.
3. **ephemeral-org is the same domains re-shaped as disposable workers** —
   artifact-first, single-task, no delegation, no memory, destroyed after
   one work package. It remains flat; pillar structure is an ea-org
   organizational layer, not a runtime requirement.
4. **Cross-cutting layer:** traceability, evidence-over-assertion, and
   explicit ownership recur across every domain. QA, risk, compliance, and
   feasibility all demand machine-checkable observables — never adjectives.

---

*Derived from a full read of every agent's PERSONA.md and SKILLS.md across
all three org directories.*
