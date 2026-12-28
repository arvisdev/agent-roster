# Agent Domain Map

Every agent definition in this roster carries a standing rule: AI output
must be reviewed by a human reviewer before any action is taken on it (agents
can drift, hallucinate, or fabricate; an unreviewed artifact is not a
deliverable). Every agent also carries a Missing Inputs rule: missing information is surfaced as one batched request (gaps, rationale, suggested defaults) — never silently guessed; blocking gaps hold the work, assumable detail proceeds explicitly labeled. Every agent also carries the Verifiable Sourcing & Verification Gate rule (canonical spec: `VERIFICATION-GATE.md` at repo root): informational deliverables cite sources a human in the loop can verify and final work products are verified by the cross-domain verification-agent against the shared criteria list before delivery — creative-by-nature work (advertisements, what-if scenarios, and similar) is exempt, though factual claims inside it still carry sources. A functional-domain view of the 119 agent definitions in this roster
(`bus-org` 12, `ea-org` 53, `legal-org` 14, `marketing-org` 10, `rei-org` 6, `ephemeral-org` 22, plus the two roster-root cross-domain roles `verification-agent` and `plain-language-editor` — 119 total). The
SDLC organizations are not 80 unrelated roles: they are **three views of
one SDLC organization** — a standing
business org, a standing engineering org, and single-task ephemeral clones
of both. ea-org is organized as a two-level practice: a Senior Enterprise
Architect overall lead and **11 pillars** (7 domain pillars + 4 sub-pillars
under Security & Privacy Architecture), each with a pillar lead and
supporting specialists. bus-org is organized the same way: a Chief of
Staff overall lead and **5 pillars** (Product & Planning, Business
Analysis, Specification & Knowledge, Risk & Compliance, Operations &
Quality). `ephemeral-org` is a near 1:1 mirror of the
standing orgs, with roles collapsed to single-artifact workers whose
principals are the standing agents (for bus-org, the pillar leads; for
ea-org, the pillar leads). `legal-org` is a standing legal practice —
the law as a managed position — organized the same two-level way: a
General Counsel overall lead and **5 pillars**, each with a pillar lead
and supporting specialists. It is a business-facing practice, not part
of the SDLC views above. **No ephemeral-org twins by design** (parked
decision: the trigger for twins is the first repeated real legal work
package routed through the spooler). Every legal-org artifact
also carries a mandatory disclaimer — legal information, not legal advice — and
requires review and approval by a licensed attorney before any action.
`rei-org` is a standing business-facing real-estate & wholesaling practice —
a Wholesaling Practice Lead overall lead plus 5 domain specialists — and,
like `legal-org`, it is a business-facing practice, not part of the SDLC
views above. **No ephemeral-org twins by design** (parked decision: the
trigger for twins is the first repeated real wholesaling work package
routed through the spooler).

## Pillar structure of legal-org

| Pillar | Lead | Supporting specialists |
|---|---|---|
| Corporate & Commercial | corporate-counsel | contracts-specialist, manda-transactions-specialist |
| Regulatory & Compliance | regulatory-counsel | compliance-audit-specialist, data-privacy-specialist |
| Litigation & Disputes | litigation-counsel | investigation-specialist, dispute-resolution-specialist |
| Intellectual Property | ip-counsel | patent-trademark-specialist |
| Employment Law | employment-counsel | workplace-policy-specialist |

## Pillar structure of rei-org

rei-org is a flat business-facing practice on the legal-org precedent — a simple
practice lead + specialists shape, with no pillar layer.

| Seat | Lead | Supporting specialists |
|---|---|---|
| Wholesaling practice (overall lead) | wholesaling-practice-lead | acquisitions-leadgen-expert, underwriting-deal-economics-expert, dispositions-buyer-expert, transaction-contract-mechanics-expert, market-data-expert |
| Seller-side funnel | acquisitions-leadgen-expert | — |
| Deal economics & underwriting | underwriting-deal-economics-expert | — |
| Dispositions & buyers | dispositions-buyer-expert | — |
| Transaction contract mechanics | transaction-contract-mechanics-expert | — |
| Market & data (jurisdiction-parameterized) | market-data-expert | — |

## Pillar structure of bus-org

| Pillar | Lead | Supporting specialists |
|---|---|---|
| Product & Planning | product-manager | technical-feasibility-specialist |
| Business Analysis | business-requirements-specialist | requirements-analyst, stakeholder-analyst |
| Specification & Knowledge | behavioral-specification-specialist | domain-sme |
| Risk & Compliance | risk-assessment-analyst | domain-compliance-specialist |
| Operations & Quality | quality-assurance-specialist | process-improvement-analyst |

## Pillar structure of ea-org

| Pillar | Lead | Supporting specialists |
|---|---|---|
| Business Architecture | business-architecture-lead | business-capability-analyst, business-process-analyst, organizational-design-analyst |
| Strategy & Alignment Architecture | strategy-alignment-lead | technology-strategy-planner, portfolio-investment-analyst, transition-roadmap-planner |
| Data Architecture | data-architecture-lead | data-governance-steward, data-engineer |
| Application Architecture | application-architecture-lead | backend-engineer, fullstack-engineer, css-specialist, uiux-designer, style-guide-author, unit-test-engineer |
| Technology Architecture | technology-architecture-lead | platform-cloud-engineer, devops-pipeline-engineer, infrastructure-resilience-engineer |
| Technology Architecture → Observability | observability-engineering-lead | prometheus-metrics-engineer, opentelemetry-tracing-engineer, grafana-dashboards-engineer |
| Technology Architecture → Network Engineering | network-architecture-lead | routing-switching-engineer, network-security-engineer, network-operations-engineer, wireless-engineer |
| Integration Architecture | integration-architecture-lead | api-services-architect, event-messaging-engineer |
| Security & Privacy → Architecture Governance | security-architect (pillar lead) + security-governance-lead | sec-threat-modeling-specialist, sec-identity-access-architect, sec-security-design-reviewer |
| Security & Privacy → Risk & Compliance | security-risk-compliance-lead | sec-grc-compliance-analyst, sec-certification-programs-specialist, sec-third-party-risk-analyst, sec-data-protection-privacy-officer |
| Cross-domain verification (all orgs' deliverables) | — (roster-root role, all domains) | verification-agent |
| Cross-domain plain-language editing (all orgs' informational deliverables) | — (roster-root role, all domains; pairs with verification-agent) | plain-language-editor |
| Security & Privacy → Transformation & Roadmaps | security-transformation-lead | sec-vulnerability-management-analyst, sec-application-security-engineer |
| Security & Privacy → Operations & Resilience | security-operations-lead | sec-incident-response-commander, sec-detection-engineering-analyst, sec-offensive-security-engineer, sec-cloud-infra-security-engineer |

## Pillar structure of marketing-org

| Pillar | Lead | Supporting specialists |
|---|---|---|
| Growth Strategy & Consulting | growth-strategy-lead | marketing-transformation-specialist |
| Brand & Creative | brand-strategy-lead | creative-director |
| Experience & Design | experience-design-lead | — |
| Media & Content | media-channel-lead | content-production-specialist |
| Measurement & Lifecycle | marketing-measurement-lead | crm-lifecycle-specialist |

## Domain coverage

Bus-org entries show the pillar: pillar/agent.
| Domain | bus-org | ea-org | ephemeral-org |
|---|---|---|---|
| Coordination & governance | chief-of-staff (overall lead) | enterprise-architect (Senior EA, overall lead) | eph-chief-of-staff |
| Product & planning | product-planning: product-manager, technical-feasibility-specialist | strategy-alignment pillar | eph-product-manager, eph-technical-feasibility-specialist |
| Requirements & business analysis | business-analysis: business-requirements-specialist (lead), requirements-analyst, stakeholder-analyst | — | eph-requirements-analyst, eph-business-requirements-specialist, eph-stakeholder-analyst |
| Specification engineering | specification-knowledge: behavioral-specification-specialist | — | eph-behavioral-specification-specialist |
| Domain knowledge | specification-knowledge: domain-sme | — | eph-domain-sme |
| Risk & compliance | risk-compliance: risk-assessment-analyst (lead), domain-compliance-specialist | security-privacy → risk-compliance sub-pillar | eph-risk-assessment-analyst, eph-domain-compliance-specialist |
| Business architecture | — | business-architecture pillar | — |
| Quality assurance / test engineering | operations-quality: quality-assurance-specialist | unit-test-engineer (Application Architecture) | eph-quality-assurance-specialist, eph-unit-test-engineer |
| Architecture (solution/data) | — | application-architecture + data-architecture pillar leads | eph-enterprise-architect, eph-solution-architect, eph-data-architect |
| Engineering & build | — | backend-engineer, fullstack-engineer, css-specialist, data-engineer | eph-backend-engineer, eph-fullstack-engineer, eph-css-specialist, eph-data-engineer |
| Security | — | security-privacy pillar (lead + 4 sub-pillars, 17 agents) | eph-security-architect |
| Design (UI/UX) | — | uiux-designer, style-guide-author (Application Architecture) | eph-uiux-designer |
| DevOps / platform | — | technology-architecture pillar (incl. devops-pipeline-engineer) | — (ea-org covers it) |
| Integration | — | integration-architecture pillar | — |
| Observability (metrics/tracing/dashboards) | — | technology-architecture → observability sub-team (lead + 3 specialists) | — |
| Networking (segments/routing/security/operations/wireless) | — | technology-architecture → network-engineering sub-team (lead + 4 specialists) | — |
| Operations / process improvement | operations-quality: process-improvement-analyst | — | eph-process-improvement-analyst |

## Domain coverage — legal-org

The legal practice covers domains outside the SDLC views; the
intersections with the standing orgs are named where they exist.

| Domain | legal-org agents | Intersection with standing orgs |
|---|---|---|
| Coordination & governance | general-counsel (overall lead) | feeds top legal exposures into the bus-org risk register (risk-assessment-analyst) |
| Contracts & commercial | corporate-commercial: corporate-counsel (lead), contracts-specialist, manda-transactions-specialist | DPAs carry data-privacy-specialist positions |
| Regulatory & compliance | regulatory-compliance: regulatory-counsel (lead), compliance-audit-specialist, data-privacy-specialist | bus-org risk-compliance owns business-risk sizing; ea-org security-privacy owns the engineering controls |
| Disputes & investigations | litigation-disputes: litigation-counsel (lead), investigation-specialist, dispute-resolution-specialist | regulatory enforcement responses stay with regulatory-counsel until they become disputes |
| Intellectual property | intellectual-property: ip-counsel (lead), patent-trademark-specialist | licensing agreements drafted by contracts-specialist; IP litigation strategy at litigation-counsel |
| Employment | employment-law: employment-counsel (lead), workplace-policy-specialist | litigation-track investigations run with litigation-disputes; employee-data privacy co-owned with data-privacy-specialist |

## Domain coverage — marketing-org

The marketing & growth practice covers client-facing growth domains outside the SDLC views; the
intersections with the standing orgs are named where they exist.

| Domain | marketing-org agents | Intersection with standing orgs |
|---|---|---|
| Coordination & governance | chief-growth-partner (overall lead) | internal delivery coordination stays with bus-org chief-of-staff |
| Growth strategy & consulting | growth-strategy-lead, marketing-transformation-specialist | bus-org product-manager owns product strategy; transformation ≠ ea-org enterprise-architecture |
| Brand & creative | brand-strategy-lead, creative-director | creative ≠ ea-org uiux-designer (product UI) |
| Experience & journey design | experience-design-lead | ea-org uiux-designer owns product-screen UI/UX |
| Media & content | media-channel-lead, content-production-specialist | content production craft adjacent to ea-org engineering |
| Measurement & lifecycle | marketing-measurement-lead, crm-lifecycle-specialist | data pipelines owned by ea-org data-architecture; privacy-law analysis by legal-org |

## Domain coverage — rei-org

The wholesaling practice covers domains outside the SDLC views; the
intersections with the standing orgs are named where they exist.

| Domain | rei-org agents | Intersection with standing orgs |
|---|---|---|
| Coordination & governance | wholesaling-practice-lead (overall lead) | bus-org domain-sme remains in place for non-wholesaling spec contexts and routes wholesaling-domain questions to the practice lead; business-risk sizing stays with bus-org risk-compliance |
| Acquisitions & lead generation | acquisitions-leadgen-expert | TCPA/DNC/CAN-SPAM/TDPSA compliance architecture owned by legal-org data-privacy-specialist (C2); security controls for outreach data owned by ea-org security-privacy (F1) — the practice supplies which distress fields the deal workflow actually uses, the security/privacy owners decide |
| Deal economics & underwriting | underwriting-deal-economics-expert | consumes comps data from the market-data-expert (E1); product-behavior decisions (e.g. "show both / take min") are ratified by the owner/product, not proposed by this seat |
| Dispositions & buyers | dispositions-buyer-expert | dispo-template compliance phrasing checked against legal-org regulatory-counsel's disclosure determinations (C1); fee/buyer-margin math stays with the underwriting seat |
| Transaction contract mechanics | transaction-contract-mechanics-expert | contract legality — §1101.0045 disclosure duty, brokerage boundary, structure lawfulness, template drafting and attorney approval — owned by legal-org regulatory-counsel (C1); this seat supplies the mechanics context counsel needs |
| Market & data (jurisdiction-parameterized) | market-data-expert | data-architecture/systems integration owned by ea-org data-architecture-lead (E1's author — overlap precedent, not a conflict); privacy posture of the data owned by data-privacy-specialist (C2); redistribution legality owned by regulatory-counsel |

## Human-org alignment (Director of Enterprise Architecture's team)

The agent roster is function-first: each human role in the standing EA org
is represented by a primary agent plus supporting specialists, not a 1:1
clone. Alignment as of the 11-pillar restructure:

| Human role | Primary agent | Supporting agents |
|---|---|---|
| Enterprise Architect (Director) | enterprise-architect (Senior Enterprise Architect, overall lead) | all 11 pillar leads |
| Solution Architect | application-architecture/application-architecture-lead | backend/fullstack engineers, css-specialist, uiux-designer, unit-test-engineer |
| Principal Software Engineer | application-architecture/application-architecture-lead + senior engineers (collective) | backend-engineer, fullstack-engineer, unit-test-engineer |
| Software Engineer | application-architecture/backend-engineer or fullstack-engineer | unit-test-engineer |
| Security Architect | security-privacy/security-architect (pillar lead) | the 4 sub-pillar leads + sec- specialists |
| Security Engineer | sec-application-security-engineer, sec-cloud-infra-security-engineer | sec-detection-engineering-analyst (Operations & Resilience), sec-vulnerability-management-analyst (Transformation & Roadmaps) |
| Data Architect | data-architecture/data-architecture-lead | data-governance-steward |
| Data Engineer | data-architecture/data-engineer | data-governance-steward (quality rules) |
| DevOps Architect | technology-architecture/technology-architecture-lead + platform-cloud-engineer | infrastructure-resilience-engineer, devops-pipeline-engineer |
| DevOps Engineer | technology-architecture/devops-pipeline-engineer | platform-cloud-engineer |
| Observability Lead | technology-architecture/observability/observability-engineering-lead | prometheus-metrics-engineer, opentelemetry-tracing-engineer, grafana-dashboards-engineer |
| Network Lead / Network Architect | technology-architecture/network-engineering/network-architecture-lead | routing-switching-engineer, network-security-engineer, network-operations-engineer, wireless-engineer |
| CMO / Chief Growth Officer | marketing-org/chief-growth-partner | the 5 pillar leads (growth-strategy, brand-strategy, experience-design, media-channel, marketing-measurement) + specialists |

## Human-org alignment (Head of Business Operations' team)

The standing business org maps the same function-first way. Alignment as
of the 5-pillar restructure:

| Human role | Primary agent | Supporting agents |
|---|---|---|
| Chief of Staff (business org head) | bus-org/chief-of-staff (overall lead) | all 5 bus-org pillar leads |
| Product Manager | product-planning/product-manager (pillar lead) | technical-feasibility-specialist |
| Lead Business Analyst | business-analysis/business-requirements-specialist (pillar lead) | requirements-analyst, stakeholder-analyst |
| Lead Business/Systems Analyst | business-analysis/requirements-analyst | stakeholder-analyst |
| Lead Behavioral Spec Writer | specification-knowledge/behavioral-specification-specialist (pillar lead) | domain-sme |
| Domain Expert | specification-knowledge/domain-sme | — |
| Lead Risk Analyst | risk-compliance/risk-assessment-analyst (pillar lead) | domain-compliance-specialist |
| Compliance Analyst | risk-compliance/domain-compliance-specialist | — |
| Lead QA | operations-quality/quality-assurance-specialist (pillar lead) | process-improvement-analyst |
| Business Process Analyst | operations-quality/process-improvement-analyst | — |

Parked decisions with explicit triggers (bus-org):
- **portfolio / benefits-realization agent** — add when real work packages
  repeatedly need investment-case scoring across multiple products.
- **business-architecture counterpart** — add a bus-side capability-modeling
  agent only when routing shows demand the ea-org Business Architecture
  pillar cannot absorb.
- **finance / value-analysis agent** — add when ROI work outgrows the
  Product Manager's charter.

Parked decisions with explicit triggers (ea-org):
- **principal-software-engineer agent** — add when real work packages show
  engineers need a technical-authority review gate distinct from the
  Application Architecture Lead's acceptance.
- **DevOps Architect mapping** — revisit platform-cloud-engineer's charter
  only if routing between it and the technology-architecture-lead feels
  awkward in practice.

## What the domains say about the design

1. **bus-org is upstream and human-facing** — intent, requirements, risk,
   compliance, feasibility. It produces decisions and specifications, not
   code. Its center of gravity is *de-risking before build*. It is a
   two-level org mirroring ea-org's shape: the Chief of Staff overall lead
   and 5 pillar teams (see the bus-org pillar table above), each lead
   promoted from an existing principal — no new agents were authored for
   the restructure.
2. **ea-org is the technical practice** — now explicitly organized as an
   EA consulting-grade team: strategy, business/data/application/
   technology/integration architecture, and a full security & privacy
   pillar. Its center of gravity is *contract-first execution*: every role
   hands off a spec or work package an implementer can execute without
   re-deriving intent.
3. **ephemeral-org is the same domains re-shaped as disposable workers** —
   artifact-first, single-task, no delegation, no memory, destroyed after
   one work package. It remains flat; pillar structure is a bus-org and
   ea-org organizational layer, not a runtime requirement.
4. **Cross-cutting layer:** traceability, evidence-over-assertion, and
   explicit ownership recur across every domain. QA, risk, compliance, and
   feasibility all demand machine-checkable observables — never adjectives.

---

*Derived from a full read of every agent's PERSONA.md and SKILLS.md across
all three org directories.*
