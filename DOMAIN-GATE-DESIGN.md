# DOMAIN-GATE-DESIGN — human approval gates at domain boundaries

**Status:** DRAFT (2026-12-12) — designed, reviewed in conversation, not yet
owner-accepted. Nothing here is implemented; this document is the reviewable
artifact. Acceptance by the owner promotes it to standing design; rejection
or amendment is recorded in this file's status line.

## 1. The rule

Agents proceed through domains in manageable segments. At every top-level
domain boundary, the segment's group of work stops and is reviewed by a
human **authorized to approve that domain's work** before agents advance.
Approvals never cascade: one domain's approval authorizes only its own
segment's output, never the next domain's work. The approver is authorized
in the **reviewing or receiving** domain.

Canonical handoffs (owner examples, 2026-12-12):

- **business → legal → business.** When the business domain needs legal
  review, the set of legal agents' work is delivered to an appropriate legal
  reviewer; the legal domain's approval gates the return path. Business
  cannot bypass or absorb the legal sign-off.
- **business → ea-org (sub-domain–segmented).** When business approves
  delivery of work into ea-org, each ea-org top-level domain receiving work
  (architecture, security, software engineering, data, …) treats the
  deliverable as its own segment: an approver within that top-level domain
  approves it **before** that domain's agents continue.

## 2. Approval is unbundled from expertise

The solo operator is not a multi-domain expert, and the design does not
require them to be. Two separate things must hold at a gate:

- **Approval authority** — a human owns the decision. Non-delegable.
- **Review competence** — supplied by the roster's own judgment layer. The
  segment's responsible agent (pillar lead / QA / risk analyst, whichever
  the domain designates as *gate reviewer*) produces a **reviewer's brief**:
  what the segment produced, what changed, open risks, what a reviewer
  should check, a one-line plain-language verdict. The human approves *with
  counsel*, not as the expert.

The evidence trail records this honestly: *approved by the operator on the
review of `<agent>`; reviewed content attached (hash-pinned)*. The human
never has to be the expert; the human always has to own the decision.

## 3. Gate tiers

Not every boundary carries the same ceremony. Each domain boundary declares
a **gate tier** and a **responsible reviewer agent** (recorded per-domain;
configuration-topic candidate for the project manifest):

| Tier | Class | Mechanic |
|---|---|---|
| T1 | Routine / reversible segments | Reviewer brief + one-click approve; **standing approval** allowed with explicit scope and expiry (e.g. "all business→analysis handoffs, this project, 30 days") |
| T2 | Consequential (e.g. business approval releasing work into ea-org) | Full reviewer brief; deliberate approve with logged rationale; no standing approval |
| T3 | Irreversible / regulated (legal output, security posture change, production estate, spend caps) | **Named human** with domain authority; agent counsel alone cannot close the gate |

## 4. The git-based approval inbox

Approvals are **git deliverables** — the approval chain is auditable
history, not conversation memory (consistent with the one-project-one-repo
source-of-truth rule).

### 4.1 Layout and state machine

```
approvals/<boundary>/<segment>/REQUEST-<id>.md     status: pending
approvals/<boundary>/<segment>/APPROVAL-<id>.md    status: approved|rejected
```

- A request carries: boundary, segment description, the reviewer's brief,
  pointers to the delivered work, and the **hash of the exact delivered
  content**. Written **only by the requesting (sending) agent's instance**.
- An approval carries: verdict (`approved` | `rejected`), the hash of the
  content actually reviewed, approver identity, approver authorization
  (domain + tier), rejection reason and instruction scope when rejected.
  Written **only by the approver's own instance** (§4.2).
- Status markers are plain file state: `pending → in_review → approved |
  rejected`. No machine state is added to the task pipeline; this is a
  workflow-level control. (A future `pending_approval` task state in the
  runtime is a separate decision and is explicitly out of scope here.)

### 4.2 The guardrail — requester never writes the approval

The requesting agent reads the approval from git, so nothing in git may let
it fabricate one. **The approval is written by the actor who owns it, with
credentials the requester does not hold** — the approver's own instance,
running on the approver's own desktop. A compromised or drifted requester
(write-path it holds: its own request files only) cannot mint an approval.
Hash-pinning is inherited from the approval-hash control already proven in
the runtime (tamper-evidence + mismatch-reject).

### 4.3 Stale requests expire

The approval pins the hash of the content it reviewed. On resume, the
requester verifies that hash against the *current* work state; a mismatch
means the approval attaches to dead content — the request re-issues, the
old approval does not carry.

### 4.4 Rejection is a defined path

A rejection carries a reason and instruction scope: revise-and-resubmit /
hard stop / escalate to conversation. After repeated rejections of the same
segment, the sending CoS escalates to conversation rather than iterating
agents against a wall.

### 4.5 Pull-based only

The approver's instance **pulls** work from the inbox; no desktop pushes
into another sovereign instance (desk-never-door, generalized). Each
expert's agent is pointed at their area + their approval inbox — scoped
read/write paths enforced by their own credentials.

## 5. Notifications (optional, forge-dependent)

A notification only *points at* a pending request in git; **the notification
is never the control** — the control is the hash-pinned approval written by
the approver's instance. A missed or ignored notification degrades to
polling, not to a bypass.

- **Forge-native** (use when the git host provides it): GitHub review
  requests on pull requests (email/web/mobile/Slack, approval action
  native); Azure DevOps Alerts & Subscriptions (email/Teams); Gitea/Forgejo
  email notifications for self-hosted estates.
- **Agent-side (default, forge-independent):** the approver's CoS instance
  polls the inbox and surfaces pending approvals on its work board (the
  D12-style board pattern; one board per domain reviewer).
- **Out-of-band:** named experts without a desktop — proxy attestation: a
  human reads the packet outside the system and the record is committed by
  the operator *on their behalf*, explicitly logged as such, never silently,
  never by the requesting agent.

## 6. Approval-status dashboard (observability projection)

A dashboard shows outstanding approvals and bottlenecks across domains. One
architectural rule: **the dashboard is a projection, never the truth.** Git
is the source of truth (D4); the dashboard is a read-only view computed from
the approval inbox. It holds no approval authority — it can show a
bottleneck, but only the approver's instance can be the bottleneck's exit.

- **Bottleneck = aging, not state:** time-in-`pending` per request, with
  aging thresholds, not just counts.
- **Consumer views:** per domain — "what is waiting on me" (action view)
  and "what am I waiting on" (blocking view).
- **Feed to the CoS:** machine-readable input for the CoS's documented
  cross-domain status-rollup job.
- Placement: the observability team (ea-org Technology Architecture pillar)
  is the natural owner of the deliverable. Configuration-topic candidate:
  dashboard scope, refresh cadence, per-domain visibility rules.

## 7. Solo-operator degenerate mode

The mechanism does not require a second human to exist — it requires each
boundary to be *open* for one. Until named experts exist, the operator's own
instance writes their approvals at each boundary with their own credentials,
on the strength of the responsible agent's reviewer brief, logged as
*sole-operator + agent counsel*. T3 domains without a named human
(currently: legal, per the licensed-attorney rule) hard-stop with "obtain
counsel" instead of proceeding.

## 8. Where this lives in the roster

- The **gate reviewer** designation per domain is an org-design fact: it
  belongs in the agent definitions (bus-org pillar leads, ea-org leads,
  legal GC) as a responsibility line, added only after this draft is
  accepted.
- The **CoS runtime-only package rule** (propose only against
  `consumption: "runtime"` entries; persona entries are role-play/HITL
  targets) is already enforced manager-side (ephemeral-agent-org ADR-0008);
  the CoS-side statement is a persona rule, not a new index field.
- No index schema change is required by this design; `consumption` /
  `lifecycle` (already shipped) are its only catalog dependencies.

## 9. Open items (decided with the owner at acceptance)

- Per-boundary tier assignments and responsible reviewer agents.
- Standing-approval scope/expiry defaults (configuration-topic parking).
- Whether the dashboard lands on the existing observability stack or as a
  repo-rendered page first (both are projections of the same inbox).
