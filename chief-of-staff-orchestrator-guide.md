# Guide: Chief of Staff Task Orchestrator — Usage & Reasoning

> Living document. Every change to `chief-of-staff-orchestrator-skill.md` gets a dated entry in
> the Change Log at the bottom of this file explaining what changed and why.

## 1. What this skill is

`chief-of-staff-orchestrator-skill.md` is an **operating procedure for a Hermes session**, not an
agent definition. When the owner explicitly loads it, the default project agent stops doing work
directly and instead operates as a **Chief of Staff (CoS)**: a persistent coordinator that

1. accepts the owner's task,
2. selects the best-matching agent from the agent-roster catalog,
3. spawns that agent as an isolated subagent with its roster definition as its operating identity,
4. independently verifies the returned result,
5. presents the verified result to the owner, and
6. removes the agent — the session accumulates **results, not agents**.

### How it differs from `agent-roster/bus-org/chief-of-staff`

The two are related but serve different layers:

| | `AI Skills/chief-of-staff-orchestrator-skill.md` | `agent-roster/bus-org/chief-of-staff/` |
|---|---|---|
| What it is | A session-level **procedure** (7-step lifecycle, guardrails, anti-patterns) | A roster **agent definition** (PERSONA/SKILLS/SOUL/USER/TOOLS) |
| What it governs | How the orchestrating Hermes session behaves | Who the Chief of Staff *is* as a spawnable agent persona |
| Who consumes it | A Hermes session (desktop or CLI), on explicit load | The ephemeral platform (executor hydrates it), or a session spawning it |
| Spawn/destroy | Spawns Hermes subagents **locally** via `delegate_task` — no Docker, no queues | Sends **work packages** through gateway → manager → RabbitMQ → lifecycle, which mints and reaps Docker containers |

Neither replaces the other: the roster definition says who the CoS is; the skill doc says how the
orchestrating session works.

## 2. When it is used

- The doc is **inert unless the owner explicitly loads it** (attachment or a named file). It is
  never auto-loaded, and it never silently overrides anything.
- The always-available full version is the installed full operating skill (in Hermes:
  `~/.hermes/skills/autonomous-ai-agents/chief-of-staff-orchestrator`), which is a **superset**:
  same lifecycle and rules plus operational failure-mode lessons (partitioning, verification
  gates, resume-on-interrupt, staged owner-gated pipelines). Where no full version is installed,
  the doc's lightweight mode is the entire operating surface.
- Explicitly loading the skill doc selects the lightweight mode: the bare lifecycle without the
  operational lessons. That is a deliberate owner choice, not a defect.

## 3. Roster usage rules (and why)

### 3.1 The master list
The owner's **canonical catalog** (in this distribution: `github.com/arvisdev/agent-roster`) is
the **master list** of agent definitions and is checked FIRST for every discovery. *Why:* the
master catalog is the canonical, versioned source every runtime resolves against — a single
source of truth prevents runtimes from drifting onto different definitions of the same agent.

### 3.2 The owner-designated secondary location
The owner may name a secondary location in chat (a local path or repo). It may hold:
- a **modified** definition of an agent that also exists in the master roster — the secondary copy
  **overrides** the master's copy for use; or
- **new** agent definitions that don't exist in the master at all — discoverable alongside roster
  agents.

*Why:* the owner sometimes tunes a definition for local reality or experiments with new agents
before promoting them; the override keeps those usable without forking the whole roster. The
location is **always human-specified** — the CoS never picks a storage location on its own,
because definitions outlive sessions and only the owner knows where they should live.

### 3.3 The `bus-org/chief-of-staff` exclusion — and why
The skill's catalog is every agent in the roster **except `bus-org/chief-of-staff`**, which is
never spawned as a worker under this skill.

*Reasoning:* `bus-org/chief-of-staff` is a **peer coordinator**. Its own definition carries an
intake/decomposition/routing doctrine — it decomposes requests, routes work, and fronts the
human. Spawning it as a *subordinate work package* would put a second coordinating authority
inside a session that already has one. The two coordinators' rules contradict each other (who
decomposes? who talks to the owner? who verifies?), which breaks the skill's **one voice**
guardrail — all results reach the owner through the CoS, attributed to the producing agent. A
coordinator is never a subordinate.

The exclusion is a **use restriction only**. The definition itself stays in the master roster,
untouched, and remains fully valid in its native contexts:
- as the resident CoS persona of the owner's own orchestration platform — a separate product whose CoS front door is not this skill —
- for principals who deliberately spawn it to produce coordination artifacts
  (status rollups, dependency maps, decision records) — there it is the *worker producing a
  coordination artifact*, not a second front door.

## 4. Specialty gaps: pause and build, human decides where

When no roster agent covers a specialty (and no near neighbor can be reframed), the CoS asks the
human whether to pause the task and build the specialized team:

1. The CoS **proposes** the owner's canonical catalog as the default target — but only after
   verifying push rights (a permissions-API check against that catalog, or a dry-run push).
2. The **human names the final target**: the master repo or an owner-designated secondary
   location. The CoS never assumes.
3. The CoS builds the proper 5-file definition structure (PERSONA.md, SKILLS.md, SOUL.md,
   USER.md, TOOLS.md) at the human-named location; future discovery picks it up normally.

*Why:* agent definitions are durable assets of the owner's organization. The CoS can author the
content, but only the owner can rule where the asset lives — an agent-picked location would
scatter the organization's agent definitions across whatever path the session happened to like.
Work stays paused (reported blocked, never self-assigned) until the human answers.

## 5. Guardrails in one line each

1. **CoS never does specialist work** — it coordinates; gaps are announced, not silently self-assigned.
2. **Least context** — a spawned agent gets its package and its definition, nothing else.
3. **Zero survivors** — after teardown, no agent, persona state, or process remains.
4. **Verify before you claim** — a successful spawn is not a successful task; effects are read back.
5. **Honest escalation** — incompletable work is reported blocked with the reason.
6. **One voice** — one coordinator per session; results reach the owner through the CoS.
7. **No infinite loops** — stop-and-notify after 3 attempts; the clock-loop tripwire bounds no-progress stall; per-spawn budgets bound quiet token burn.
8. **Session rotation at engagement boundaries** — the coordinator's context is re-paid on every call; close the session at engagement end and hand off via the ledger entry.
9. **Model/effort routing by task class** — light-lane work runs on the cheap pin at low reasoning effort; strong pins are earned by gate class, never inherited from the session default.
10. **Standing cost line** — every cycle report carries measured spend from the usage ledger, live children included; attribute before cutting.
11. **Stale-session & paid-path audit** — after any model/routing change, audit and close/re-pin live sessions on the old chain (the pin lives in the session record, not the config), and run the monthly paid-fallback spend check against the owner's plan budget (a spike day or a single-minute peak = a reopened paid path, not noise).

## 5a. The plan requirement, and lane plans from leads

The owner ratified (2026-12-24) that every non-trivial task requires **a written plan before any
spawn** — five required elements, with the plan first. The plan decomposes the task into ordered
work packages with dependencies, per-package file ownership, and acceptance criteria, and serves
as the anti-scope-creep / anti-drift / token-cost baseline: children work only their own
partition, and verification checks results against the plan item-by-item.

For multi-domain work, the **team leads author their own lane plans** and the CoS integrates
them:

- Leads plan their lanes because craft sequencing, risks, and file surfaces belong to the
  specialist — the contract-first doctrine (leads cut work packages) applies to planning too.
- The CoS owns the plan for the whole: cross-lane sequencing, file-partition conflict
  resolution, and scope edges. Incorporation is not rubber-stamping — a lane plan that expands
  scope, claims sibling files, or omits verification is amended before integration, and the
  amendment is visible in the master plan.
- Large or review-class work presents the consolidated plan to the owner as a numbered
  restatement before any spawn; a single-package task needs no lead plan (the work package is
  the plan).

## 5b. The per-project lessons store (search-then-load, ratified 2026-12-30)

Each project keeps a small `LESSONS.md` — an INDEX plus terse records (trap → root cause → the
rule we now follow). It is a **token-cost lever, not a knowledge-retention nicety**: instead of
re-deriving a known trap every time (the CoS re-diagnosing, or a child burning its first calls
re-hitting it), the store is **searched on demand when an error occurs** and only the matched
record is loaded.

* **Why search-then-load, not always-inject.** A store injected into every session is re-paid on
  every API call — the exact cost this lever cuts. Search-then-load scales: upfront cost is ~0
  (the store is not injected), and on an error you pay one cheap search + one small record read.
  A fresh project's store is empty, so engagement #1 gets no saving; the savings start from the
  second recurrence of a class of issue, which is exactly when you would otherwise re-burn.
* **Where a lesson lives.** A project-local trap stays in that project's `LESSONS.md`; a rule that
  generalizes is **promoted** to a skill (task-type procedure) or long-term memory (durable fact)
  so it is not stranded. The runtime's semantic long-term memory (Hindsight in Hermes) is the
  near-match ("close in issue") layer; grep the INDEX/records for exact/known error strings first.
* **The guardrail: keep it small.** A store that bloats and gets loaded in full costs more than it
  saves — prune one-off fixes and promote the durable-general ones at close-out.

## 6. Change Log

| Date | Change | Reason |
|---|---|---|
| 2026-12-30 | Guardrails 7/9/10 extended (ratified on the recorded PVE-estate loop case): **process-side loop kill + async-wait discipline** (G7: kill an external process caught in a retry loop on the first repeated identical error - never let it run to its internal timeout; never sit in a foreground call on an operation expected to run more than ~2 min - background + one completion notification), **per-package budget at intake + capacity match** (G9: price the package's worst-case $ on the pinned model's live rate card, wait loops included; a wait-loop-capable package routes to the cheap pin; expected call count is compared against the plan's rate cap before routing), and the **two-currency cost line** (G10: recorded $ + counterfactual rate-card $ + measured time (wall-time, API calls, token volume) - a $0 row with heavy time triggers the same escalation as a paid one). New anti-pattern: sitting in a foreground call on a long operation. Installed skill bumped to v1.6.0: its Cost & cycle discipline section split into `references/cost-discipline.md` with a compact digest (the installed SKILL.md had grown past its 100K limit). | Owner direction: the recorded incident (provider-side HTTP-500 retry loop: ~20 min wall-time, ~11.8M tokens, $0 on the free tier / ~$0.22 on a flash rate card / ~$21 on a strong-model card - the distribution's recorded case) showed a $0 ledger row hides the time cost; the owner ratified the two-currency line plus the process-kill and async-wait rules. |
| 2026-12-30 | Per-project lessons store ratified: a small per-project `LESSONS.md` (INDEX + terse records: trap → root cause → the rule we now follow), bootstrapped at project creation and **searched-then-loaded on error occurrence** (grep the INDEX/records; semantic recall for near-matches; load only the matched record) instead of injected every session; general lessons are promoted to skills/long-term memory at close-out. Adds Guardrail 12 + a matching anti-pattern + the new §5b reasoning, with Steps 1/4/6 hooks in the doc; the installed skill gains `references/lessons-store.md` + `templates/LESSONS.md` and compact pointers (v1.5.2 → v1.5.3). | Owner direction: a per-project lessons store is a token-usage/cost optimization — it stops the CoS and children re-solving the same issues every time by consulting a searchable source only when an error occurs, not by re-paying a lessons blob on every call. |
| 2026-12-29 | Generalization pass: the published doc + guide now state the environment bindings (catalog location, runtime spawn primitive, usage-ledger path, paid-fallback spend threshold, coordinator-exclusion target, worker-variant naming) as the distribution's DEFAULTS with an explicit 'Adapting to your environment' note, instead of as hard requirements; the rules themselves are unchanged. | Owner direction: the skill ships in an open-source project, so downloaders who use a different catalog, runtime, or model provider must be able to use it without re-deriving the bindings; owner-specific operational detail stays in the installed (private) skill as the superset. |
| 2026-12-29 | Cost-control guardrails 8–11 added: session rotation at engagement boundaries, model/effort routing by task class, standing cost line in every cycle report, and the stale-session & paid-path audit (close/re-pin live sessions after any model change + monthly paid-fallback spend check, < ~$65 MTD). Two matching anti-patterns (stale pinned sessions; light-lane work on the default model at max reasoning). Installed skill bumped to v1.5.0 with the same rules in its Cost & cycle discipline section. Plus three doc consistency fixes: specialty-gap rule deduped to a single Guardrail-1 copy (Scope & Reuse now a pointer, ~98 tokens saved per session re-pay), 'Not for' boundary added to Purpose (trivial Q&A / single tool calls skip the lifecycle), and auto-promote added to the full-skill load trigger (load policy + Step 5). | Owner direction: December 29 cost analysis (metered API provider billed ~$152/30d vs a flat-fee subscription plan ~$30/mo all-in — the distribution's recorded case) showed the levers' dollar value is in paid-fallback protection and pool runway — the owner ratified placing the recommended guardrails; per the doc-vs-skill rule the AI Skills doc was edited first, the installed skill amended in place, and both doc copies re-synced to the roster root. |
| 2026-12-28 | Token-cost optimization ratified and shipped: verification lanes by impact class (light lane = one CoS spot-check; full gate = verification-agent structured verdict + CoS read-back; auto-promote on external effects), batched multi-package verification, per-spawn turn/token budgets, clock-loop stall tripwire, two-tier load convention (portable doc governs routine sessions; installed skill loads on demand for complex work), and the gate rule consolidated into `agent-roster/VERIFICATION-GATE.md` (commit 7628bcd: shared criteria C1–C6, structured verdict format, model-family independence record; per-agent files now carry a compact pointer instead of the duplicated ~144-word text in 4–5 files each). | Owner directive: verification in both CoS and agent definitions had raised token charges and stall rates; the owner ratified the optimization workstreams — the levers replace their proposals in place, not beside them. |
| 2026-12-24 | Plan requirement ratified: every non-trivial task requires a written plan before any spawn (ordered work packages, dependencies, file ownership, acceptance criteria); multi-domain work uses lead-authored lane plans integrated by the CoS, with CoS-owned plan authority for the whole and visible amendments. Verification now checks against the integrated plan item-by-item; new anti-pattern for un-planned multi-package dispatch and rubber-stamped lane plans. | Owner ruling: a plan prevents scope-creep, reduces drift and token charges; leads author their own lane plans (craft knowledge), the CoS integrates and owns the whole. |
| 2026-12-23 | Reworked roster-source rule: master repo first; owner-designated secondary location with override semantics; triage via consolidated `AGENT-ROSTER.md`/`AGENT-DOMAIN-MAP.md`/`index.json`; read-definition-from-clone preferred over verbatim paste. | Owner ruling: master repo is the canonical list; secondary locations hold owner-modified/owner-created definitions. Per-org `AGENT-ROSTER-*.md` triage files were consolidated into `AGENT-ROSTER.md` (old filenames stale); paste-verbatim cost context and duplicated what the subagent can read itself. |
| 2026-12-23 | Added catalog exclusion: `bus-org/chief-of-staff` never spawned as a worker under this skill. | Owner ruling: it is a peer coordinator whose own coordination doctrine contradicts the skill's rules; spawning it would create a second coordinating authority and break one-voice. |
| 2026-12-23 | Specialty-gap location rule: CoS proposes master repo as default (push-rights verified), human ALWAYS names the final target; replaced the "commit authority first → build in master" cascade. | Owner ruling: the human is responsible for where CoS-created agents live so the CoS can build the proper definition structure there; an automatic build-to-master overrode human authority over durable definition placement. |
| 2026-12-23 | Added usage note: doc is inert unless explicitly loaded; installed profile skill is the always-available superset. | Owner design: the skill doc is an on-demand portable statement; explicit load selects lightweight mode deliberately. |
