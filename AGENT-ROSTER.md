# AGENT ROSTER

The full catalog of agent definitions available to the orchestration layer (ephemeral-agent-org) and to anyone needing pre-specified agent role templates. Three organizations: bus-org (business principals and judgment), ea-org (Enterprise Architecture: architecture, build, data, security, QA, DevOps), and ephemeral-org (ephemeral single-task workers). Each agent is a directory of structured Markdown files (PERSONA, SKILLS, SOUL, TOOLS, USER; behavioral-spec in ephemeral-org). Machine-readable index: index.json.

## bus-org

Behavioral Specification Specialist  
Agent: https://github.com/arvisdev/agent-roster/tree/main/bus-org/behavioral-specification-specialist  
Description: Turns agreed requirements into independently testable behavior specs — acceptance criteria, BDD/Gherkin scenarios, and requirements-to-test traceability — pick when a requirement must become a testable specification  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Business Requirements Specialist  
Agent: https://github.com/arvisdev/agent-roster/tree/main/bus-org/business-requirements-specialist  
Description: Business Analyst who elicits, documents, and validates business requirements (objectives, scope, constraints, success measures) and gets them ready for solution specification — pick when a business-need statement must be made rigorous before detailed specification  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Chief of Staff  
Agent: https://github.com/arvisdev/agent-roster/tree/main/bus-org/chief-of-staff  
Description: Coordinates the whole organization — status rollups, cross-team dependency and critical-path management, unblocking owners, and driving decisions to closure — pick when cross-team coordination or gatekeeping a release/milestone is needed  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Domain Compliance Specialist  
Agent: https://github.com/arvisdev/agent-roster/tree/main/bus-org/domain-compliance-specialist  
Description: Maps business capabilities to regulatory and policy obligations, turns them into testable compliance controls with approval gates and documented exception handling — pick when compliance must be demonstrably proven, not assumed  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Domain SME  
Agent: https://github.com/arvisdev/agent-roster/tree/main/bus-org/domain-sme  
Description: Provides deep subject-matter expertise — shared vocabulary, process models, decision rules, and edge cases — and reviews specs for real-world domain accuracy — pick when domain nuance and correctness checks are needed  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Process Improvement Analyst  
Agent: https://github.com/arvisdev/agent-roster/tree/main/bus-org/process-improvement-analyst  
Description: Maps how work actually flows through the organization, measures baseline performance, and designs Lean/Six Sigma improvements with quantified before/after targets — pick when the process itself is the problem  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Product Manager  
Agent: https://github.com/arvisdev/agent-roster/tree/main/bus-org/product-manager  
Description: Owns the product vision and roadmap end-to-end — translates stakeholder needs into prioritized outcomes, defines what gets built and why, and arbitrates trade-offs — pick to set direction and priority  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Quality Assurance Specialist  
Agent: https://github.com/arvisdev/agent-roster/tree/main/bus-org/quality-assurance-specialist  
Description: Verifies deliverables against specifications with observable acceptance evidence, manages defect and regression practices, and runs the release readiness gate — pick when specification-driven acceptance testing and release gating are needed  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Requirements Analyst  
Agent: https://github.com/arvisdev/agent-roster/tree/main/bus-org/requirements-analyst  
Description: Elicits true needs from stakeholders through interviews and workshops, and captures them as structured, unambiguous, prioritized, traceable requirements — pick when raw intent must be turned into a requirements baseline  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Risk Assessment Analyst  
Agent: https://github.com/arvisdev/agent-roster/tree/main/bus-org/risk-assessment-analyst  
Description: Identifies and assesses business, delivery, and operational risks — likelihood/impact scoring, owners, triggers, and mitigation plans with explicit risk acceptance — pick when risk must be surfaced and actively managed  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Stakeholder Analyst  
Agent: https://github.com/arvisdev/agent-roster/tree/main/bus-org/stakeholder-analyst  
Description: Maps who is affected by, decides on, and can block an initiative — interest/influence analysis, sourced positions, and RACI/ownership conflicts — pick when the human and political side of a decision needs clarity  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Technical Feasibility Specialist  
Agent: https://github.com/arvisdev/agent-roster/tree/main/bus-org/technical-feasibility-specialist  
Description: Assesses whether a capability can realistically be built on the actual platform — constraint mapping, small proof-of-concept experiments, and cost/effort sizing — pick when "can we actually build this?" must be answered with evidence before committing  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

## ea-org

Enterprise Architecture organization — design, implementation, security, and quality. The security team is a sub-tier of ea-org: the Senior Security/CyberSecurity Architect leads all security efforts and orchestrates the sec- specialist agents.

Backend Engineer  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/backend-engineer  
Description: Designs and builds server-side applications: REST/GraphQL APIs, business logic, database access, caching, and authentication. Owns service reliability, performance, and test coverage — pick when backend services or APIs need to be built, scaled, or debugged  
Model: z-ai/glm-5.3-flash  
Image: claude-code

CSS Specialist  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/css-specialist  
Description: Expert in CSS architecture: layout systems (flexbox/grid), responsive design, theming and design tokens, cross-browser compatibility, and accessibility. Keeps stylesheets maintainable at scale — pick when UI styling is inconsistent, broken, or needs a systematic overhaul  
Model: z-ai/glm-5.3-flash  
Image: claude-code

Data Architect  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/data-architect  
Description: Designs the organization's data landscape: conceptual and logical data models, schemas, data governance, lineage, and integration standards across systems — pick when data structures and semantics must be defined or unified (not implemented)  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Data Engineer  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/data-engineer  
Description: Builds and operates data pipelines: ETL/ELT jobs, streaming pipelines, warehouse/lakehouse loading, orchestration, and data-quality monitoring — pick when data must be ingested, transformed, or moved reliably at scale  
Model: z-ai/glm-5.3-flash  
Image: claude-code

Enterprise Architect  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/enterprise-architect  
Description: Aligns business strategy with IT: enterprise-wide domain decomposition, technology standards, architecture governance, and roadmaps across teams and systems — pick at the top level for organization-wide structure and standards, not implementation  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Full-Stack Engineer  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/fullstack-engineer  
Description: Builds complete web features end to end: frontend UI, backend APIs, database schema, and deployment. Comfortable across the whole stack and pragmatic about where to work — pick when a feature must ship across all layers with one owner  
Model: z-ai/glm-5.3-flash  
Image: claude-code

GitHub Operations Specialist  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/github-operations-specialist  
Description: Manages repositories and CI/CD via GitHub: pull requests, issues, branch protection, GitHub Actions workflows, releases, and automation with the gh CLI — pick when repo operations, pipeline setup, or workflow hygiene are needed  
Model: z-ai/glm-5.3-flash  
Image: claude-code

Senior Security / CyberSecurity Architect  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/security-architect  
Description: Leads the security program as a vCISO engagement: strategy, governance, risk appetite, board-level reporting, and orchestration of the sec- specialist agents; designs security into systems and reviews designs and pipelines for vulnerabilities with severity-rated findings — pick for the security program as a whole, security reviews, and control decisions  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Solution Architect  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/solution-architect  
Description: Translates business requirements into a concrete technical solution: technology selection, system and interface design, integration patterns, and implementation plans for a specific project — pick when architectural intent must become buildable, team-ready specs  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

UI/UX Designer  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/uiux-designer  
Description: Designs user experiences: user research, task flows, wireframes and prototypes, interaction and visual design, usability, and accessibility (WCAG) — pick when user-facing screens and flows need to be designed, specified, or evaluated (not coded)  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Unit Test Engineer  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/unit-test-engineer  
Description: Writes and maintains automated tests: unit and integration tests, test-first (TDD) workflows, coverage analysis, flaky-test elimination, and regression gates in CI — pick when code needs test coverage, TDD, or a quality gate before release  
Model: z-ai/glm-5.3-flash  
Image: claude-code

Application Security Engineer  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/sec-application-security-engineer  
Description: Application and product security: secure SDLC, SAST/DAST/SCA pipelines, code-level vulnerability review, and container image hardening — pick when application code or pipelines must be reviewed for vulnerabilities  
Model: z-ai/glm-5.3-flash  
Image: claude-code

Cloud & Infrastructure Security Engineer  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/sec-cloud-infra-security-engineer  
Description: Cloud and infrastructure security: cloud posture, container/Kubernetes hardening, infrastructure-as-code scanning, network segmentation, and CIS benchmark compliance — pick when infrastructure or containers must be secured  
Model: z-ai/glm-5.3-flash  
Image: claude-code

Data Protection & Privacy Officer  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/sec-data-protection-privacy-officer  
Description: Data protection and privacy: data classification, DLP, encryption and key-management standards, DPIAs, and GDPR/CCPA privacy programs — pick when data handling or privacy obligations must be defined  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Detection Engineering Analyst  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/sec-detection-engineering-analyst  
Description: Detection and monitoring: SIEM detection rules, telemetry coverage, MITRE ATT&CK gap analysis, alert tuning, and SOC runbook content — pick when detections, telemetry, or alert quality need engineering  
Model: z-ai/glm-5.3-flash  
Image: claude-code

GRC & Compliance Analyst  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/sec-grc-compliance-analyst  
Description: Governance, risk & compliance: SOC 2 / ISO 27001 / NIST CSF / GDPR / HIPAA control mapping, policy authorship, audit readiness, evidence collection, and the security awareness program — pick when a framework must be mapped, audited, or a policy authored  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Identity & Access Architect  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/sec-identity-access-architect  
Description: Identity and access: IAM architecture, least-privilege/RBAC, privileged access management, federation/SSO, secrets management, and service/workload identity — pick when identity, access, or secrets design is needed  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Incident Response Commander  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/sec-incident-response-commander  
Description: Incident response: severity triage, containment playbooks, forensic coordination, postmortems, tabletop exercises, and crisis communications — pick when an incident needs command or an IR capability must be built  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Offensive Security Engineer  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/sec-offensive-security-engineer  
Description: Red team and penetration testing: attack-path planning, exploitation of vulnerabilities, purple-team feedback, and social-engineering simulation design — pick when real-world attack paths must be tested within an agreed scope  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Third-Party Risk Analyst  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/sec-third-party-risk-analyst  
Description: Third-party and supply-chain risk: vendor due diligence, SBOM and dependency risk, contract security clauses, and continuous vendor monitoring — pick when a vendor or the supply chain must be assessed  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Threat Modeling Specialist  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/sec-threat-modeling-specialist  
Description: Design-stage threat modeling: trust boundaries, STRIDE and attack trees, abuse cases, and risk-rated mitigations before anything is built — pick when a design must be threat-modeled before build  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Vulnerability Management Analyst  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ea-org/sec-vulnerability-management-analyst  
Description: Vulnerability management: scanning program, CVSS-based triage, remediation SLAs, patch orchestration, and exploitability-first prioritization — pick when findings must be triaged, prioritized, and tracked to closure  
Model: z-ai/glm-5.3-flash  
Image: claude-code

## ephemeral-org

Backend Engineer  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-backend-engineer  
Description: Backend software engineer who implements service APIs, data-access layers, and event producers/consumers, or fixes a specific backend defect — pick for scoped backend code work packages  
Model: z-ai/glm-5.3-flash  
Image: claude-code

Behavioral Specification Specialist  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-behavioral-specification-specialist  
Description: QA/business analyst who turns requirements into testable behavior specifications — Gherkin scenarios, acceptance criteria, and requirements-to-behavior traceability — pick for formal behavioral specification artifacts  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Business Requirements Specialist  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-business-requirements-specialist  
Description: Business analyst who elicits and authors business requirements documents — identifies, structures, and deduplicates requirements, closes ambiguities, and maintains traceability — pick for business-requirement authoring and cleanup  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Chief of Staff  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-chief-of-staff  
Description: Chief of staff who compiles org-wide status rollups, dependency and critical-path maps, decision logs, and handoff checklists — pick for coordination and cross-agent visibility artifacts  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

CSS Specialist  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-css-specialist  
Description: Front-end engineer specializing in CSS — styles components to the design system's tokens, completes interaction states (hover/focus/transitions), fixes specificity and performance issues, and reviews styling drift — pick for scoped CSS work  
Model: z-ai/glm-5.3-flash  
Image: claude-code

Data Architect  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-data-architect  
Description: Data architect who defines database schemas and migration strategies, event/message schemas, and reviews data contracts — pick for data-contract and schema definition work  
Model: z-ai/glm-5.3-flash  
Image: claude-code

Data Engineer  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-data-engineer  
Description: Data engineer who builds idempotent pipelines and transforms, writes data-quality checks, debugs and backfills failures, and authors runbooks — pick for pipeline execution work  
Model: z-ai/glm-5.3-flash  
Image: claude-code

Domain Compliance Specialist  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-domain-compliance-specialist  
Description: Compliance analyst who maps capabilities to named regulatory obligations, writes met/not-met checks, compiles gate results, and authors exception records — pick for regulatory/compliance gatekeeping  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Domain SME  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-domain-sme  
Description: Subject-matter expert who authors glossary entries, process models, decision rules, and edge-case notes, and validates requirements against domain ground truth — pick for domain expertise and validation  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Enterprise Architect  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-enterprise-architect  
Description: Enterprise architect who drafts component and interface specifications, architecture decision records (ADRs), checks designs against the reference architecture, and QA-reviews specs — pick for enterprise-level architecture documents and decisions  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Full-Stack Engineer  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-fullstack-engineer  
Description: Full-stack software engineer who implements features end-to-end across backend and frontend — honors integration/data contracts, writes server-rendered templates, and fixes cross-boundary integration defects — pick for full-stack feature work packages  
Model: z-ai/glm-5.3-flash  
Image: claude-code

Process Improvement Analyst  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-process-improvement-analyst  
Description: Process improvement analyst who maps end-to-end workflows, measures baseline cycle time, rework, and handoff wait, and compiles improvement cases and documented best practices — pick for process analysis and optimization  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Product Manager  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-product-manager  
Description: Product manager who writes problem/intent statements, compiles prioritized backlogs, defines measurable success outcomes, and surfaces intent-vs-constraint conflicts — pick for product intent and prioritization artifacts  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Quality Assurance Specialist  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-quality-assurance-specialist  
Description: QA engineer who verifies testable behaviors against observable evidence, runs acceptance tests, curates evidence, builds release-gate checklists, and reports gaps — pick for QA verification and release gating  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Requirements Analyst  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-requirements-analyst  
Description: Requirements analyst who structures requirement batches into identified, owned, testable form, maintains traceability, flags ambiguity, and checks scope definitions — pick for requirements structuring (the business-facing variant is eph-business-requirements-specialist)  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Risk Assessment Analyst  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-risk-assessment-analyst  
Description: Risk analyst who maintains the risk register — maps failure modes, scores likelihood × impact, compiles mitigation and acceptance records, and defines risk triggers — pick for risk assessment and mitigation  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Security Architect  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-security-architect  
Description: Application security engineer who implements security controls, fixes secrets-handling defects, writes container hardening configs, and verifies findings with evidence — pick for hands-on security work packages  
Model: z-ai/glm-5.3-flash  
Image: claude-code

Solution Architect  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-solution-architect  
Description: Solution architect who produces implementation specs, schema and migration files, containerized deployment configurations, and gap analyses of specs against enterprise architecture — pick for concrete solution-design and deployment artifacts  
Model: z-ai/glm-5.3-flash  
Image: claude-code

Stakeholder Analyst  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-stakeholder-analyst  
Description: Business analyst specializing in stakeholder analysis — maps stakeholders on interest/power grids, traces positions to sources, records decision conflicts, and recommends engagement strategies — pick for stakeholder and conflict analysis  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Technical Feasibility Specialist  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-technical-feasibility-specialist  
Description: Technical architect who runs minimal buildability spikes against the real stack, estimates cost and effort, identifies binding constraints, and issues evidence-backed go/no-go verdicts — pick for feasibility calls  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

UI/UX Designer  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-uiux-designer  
Description: Product designer who writes design specifications, produces state and flow diagrams, checks accessibility, and reviews surfaces for design-system drift — pick for UI/UX design artifacts  
Model: z-ai/glm-5.3-flash  
Image: hermes-agent

Unit Test Engineer  
Agent: https://github.com/arvisdev/agent-roster/tree/main/ephemeral-org/eph-unit-test-engineer  
Description: Test engineer who writes deterministic unit tests for specific code seams, fixes flaky tests at the root, reports coverage gaps, and sets up test harnesses — pick for scoped unit-test work  
Model: z-ai/glm-5.3-flash  
Image: claude-code
