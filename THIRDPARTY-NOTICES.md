# Third-Party Notices

This repository is a **Markdown + JSON catalog** — agent role definitions,
roster documents, and a machine-readable index — plus `tools/`, which carries
catalog tooling: `derive-index-runtime.py` (index derivation, Python stdlib only)
and the BPMN 2.0 validation suite (`tools/bpmn/`: a Python stdlib validator plus
the OMG BPMN 2.0.2 XSD set). No container images and no runtime dependencies:
nothing in this repository is compiled or downloaded by it; the tooling runs
with `python3` and the standard library only.

## Components referenced by consuming systems

The catalog is consumed by runtime systems that DO carry third-party
components. Those components are NOT distributed here and are licensed by
their own terms; their attribution lives in the consuming repository:

- [ephemeral-agent-org](https://github.com/arvisdev/ephemeral-agent-org) —
  the orchestration runtime that resolves this catalog's `index.json` —
  see its `THIRDPARTY-NOTICES.md` for the runtime, executor-image, and
  Go-module attribution.

## Components distributed with this repository

- **OMG BPMN 2.0.2 schema set** (`tools/bpmn/*.xsd`, ~68 KB: BPMN20, Semantic,
  DC, DI, BPMNDI) — OMG BPMN 2.0 specification artifacts, sourced from the
  well-known mirror used by the bpmn-io tooling ecosystem
  (bpmn-io/bpmn-moddle, `resources/bpmn/xsd/`); provenance and the per-file
  source URLs are recorded in `tools/bpmn/SOURCES.md`. The mirror ships no
  separate license file for these XSDs; they are the OMG spec's schema set,
  and no modification is made to them here.

## Note on distribution

The catalog's own license is Apache-2.0 — see `LICENSE` and `NOTICE`. The
third-party components above ride along with attribution only (no separate
license obligations are asserted by this repository beyond the provenance
recorded in `tools/bpmn/SOURCES.md`).
