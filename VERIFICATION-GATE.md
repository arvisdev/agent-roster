# VERIFICATION-GATE — the roster's Verifiable Sourcing & Verification Gate (canonical spec)

Single source of truth for the sourcing and verification rules every agent in this roster carries
(per-agent files hold a short summary and point here). Read this document when: (a) producing an
informational deliverable, (b) verifying one, or (c) auditing a verdict. Both verification lines —
the cross-domain `verification-agent` and the orchestrator's (CoS) read-back — check against the
SAME criteria list below, so a work product that passes one gate is not re-litigated by the other
on a different reading.

## 1. The rule (roster-wide)
1. **Verifiable sources.** Every informational deliverable — any report, reference, analysis, presented fact, discovery, or related information/data output — carries valid sources a human in the loop can verify: each material claim traces to a cited source, and each citation points somewhere a human can actually check it (a URL, document, dataset, command output, or file path with the claim's location). Unsourced presented facts are not deliverables.
2. **Verification gate.** Before a final work product is delivered, it is verified by the roster's cross-domain **verification-agent** (roster root), which any agent building a deliverable calls; the verdict accompanies the delivery. An agent's own edits are subject to that gate: after editing, facts are re-checked against the source artifact, and an edit that changed meaning, data, or a source is a FAIL finding against the editor.
3. **Creative-by-nature exception.** Work whose value is imaginative rather than factual — advertisements, what-if scenarios, and similar creative artifacts — is exempt from both requirements; when a creative deliverable makes factual claims, those claims still carry verifiable sources.

## 2. Shared criteria list (both gates check these, and only these)
- **C1 Sourcing** — every material claim in the deliverable has a cited source.
- **C2 Resolvable citations** — each citation resolves to something a human can actually verify (URL / document / dataset / command output / file path + location).
- **C3 Completeness** — the deliverable meets its acceptance criteria / work-package scope, item by item.
- **C4 Consistency** — the deliverable is internally consistent (no contradictions between its own sections, data, and claims).
- **C5 Edit fidelity** (edits only) — facts re-checked against the source artifact; no change of meaning, data, or source.
- **C6 External effects** (side-effect work only) — each declared effect (commit, push, deploy, record written, message sent) carries read-back evidence.
- Creative work: C1/C2 apply to embedded factual claims only; the verdict records the creative exception.

## 3. Structured verdict format
The verification-agent returns — and the orchestrator consumes — a compact structured verdict, not a prose essay:

    {
      "verdict": "PASS" | "FAIL",
      "criteria": { "C1": "pass|fail|n/a", "C2": "...", "C3": "...", "C4": "...", "C5": "...", "C6": "..." },
      "findings": [ { "criterion": "C2", "issue": "...", "evidence": "..." } ],
      "model_family": { "producer": "...", "verifier": "...", "same_family": true|false },
      "notes": "..."
    }

`findings` is present only on FAIL; `notes` is at most two lines. A verdict cites the checks actually
performed, so a verdict is itself source-verifiable.

## 4. Model-family independence record
The verdict records the model family used by the producing chain vs. the verifier's. If both ran on the
same provider/model family, the verdict is labeled same-family with that stated limitation, and the
verdict recommends whether a rival-family audit pass is warranted for the change class.

## 5. Worked examples
- **PASS:** deliverable D cites 12 sources, all resolve (C1/C2 pass); acceptance criteria A1–A4 all met (C3); no internal contradictions (C4). Verdict: `PASS`, findings: [].
- **FAIL:** deliverable D' presents a market-share figure with no source (C1 fail); one URL 404s (C2 fail). Verdict: `FAIL`, findings: [{C1: "§3 market share unsourced"}, {C2: "src-7 URL 404"}]. The producer returns D' once with these findings; a second FAIL escalates to the owner.
