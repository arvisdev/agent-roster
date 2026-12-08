# Agent Domain Map

A functional-domain view of the 56 agent definitions in this roster
(`bus-org` 12, `ea-org` 22 — including the 11-agent security team,
`ephemeral-org` 22). The roster is not 56
unrelated roles: it is **three views of one SDLC organization** — a standing
business org, a standing engineering org, and single-task ephemeral clones
of both. Roughly ten real functional domains cover everyone, and
`ephemeral-org` is a near 1:1 mirror of the other two, with roles collapsed
to single-artifact workers.

## Domain coverage

| Domain | bus-org | ea-org | ephemeral-org |
|---|---|---|---|
| Coordination & governance | chief-of-staff | — | eph-chief-of-staff |
| Product & planning | product-manager, technical-feasibility-specialist | — | eph-product-manager, eph-technical-feasibility-specialist |
| Requirements & business analysis | requirements-analyst, business-requirements-specialist, stakeholder-analyst | — | eph-requirements-analyst, eph-business-requirements-specialist, eph-stakeholder-analyst |
| Specification engineering | behavioral-specification-specialist | — | eph-behavioral-specification-specialist |
| Domain knowledge | domain-sme | — | eph-domain-sme |
| Risk & compliance | risk-assessment-analyst, domain-compliance-specialist | — | eph-risk-assessment-analyst, eph-domain-compliance-specialist |
| Quality assurance / test engineering | quality-assurance-specialist | unit-test-engineer | eph-quality-assurance-specialist, eph-unit-test-engineer |
| Architecture | — | enterprise-architect, solution-architect, data-architect | eph-enterprise-architect, eph-solution-architect, eph-data-architect |
| Engineering & build | — | backend-engineer, fullstack-engineer, css-specialist, data-engineer | eph-backend-engineer, eph-fullstack-engineer, eph-css-specialist, eph-data-engineer |
| Security | — | security-architect (Senior Security/CyberSecurity Architect, team lead) + sec- specialists: sec-grc-compliance-analyst, sec-threat-modeling-specialist, sec-offensive-security-engineer, sec-detection-engineering-analyst, sec-incident-response-commander, sec-identity-access-architect, sec-cloud-infra-security-engineer, sec-application-security-engineer, sec-data-protection-privacy-officer, sec-third-party-risk-analyst, sec-vulnerability-management-analyst | eph-security-architect |
| Design (UI/UX) | — | uiux-designer | eph-uiux-designer |
| DevOps / repository operations | — | github-operations-specialist | — (ea-org's specialist covers it) |
| Operations / process improvement | process-improvement-analyst | — | eph-process-improvement-analyst |

## What the domains say about the design

1. **bus-org is upstream and human-facing** — intent, requirements, risk,
   compliance, feasibility. It produces decisions and specifications, not
   code. Its center of gravity is *de-risking before build*: compliance,
   risk, and feasibility all deliberately operate at the requirements
   stage, where a fix is a line rather than a rebuild.
2. **ea-org is downstream and technical** — architecture, build, data,
   security, QA, DevOps. Its center of gravity is *contract-first
   execution*: every role hands off a spec or work package an implementer
   can execute without re-deriving intent.
3. **ephemeral-org is the same domains re-shaped as disposable workers** —
   identical behavioral DNA (artifact-first, single-task, no delegation, no
   memory, destroyed after one work package). Differentiation lives
   entirely in the channel skill and archetype list, not in personality.
4. **Cross-cutting layer:** traceability, evidence-over-assertion, and
   explicit ownership recur across every domain. QA, risk, compliance, and
   feasibility all demand machine-checkable observables — never adjectives.

## Structural notes (deliberate asymmetries)

- **Architecture, UI/UX, and GitHub ops exist only in ea-org.** The
  ephemeral variants exist, but there is no bus-org counterpart.
- **Security exists in both engineering orgs but not bus-org**;
  business-side privacy/legal risk is covered only indirectly by
  domain-compliance-specialist.
- If the roster is ever made fully symmetric, these seams are the ones to
  close.

---

*Derived from a full read of every agent's PERSONA.md and SKILLS.md across
all three org directories.*
