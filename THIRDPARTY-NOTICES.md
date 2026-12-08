# Third-Party Notices

This repository is a **Markdown + JSON catalog only**: agent role definitions,
roster documents, and a machine-readable index. It contains no source code, no
container images, and no runtime dependencies — nothing is compiled,
executed, or downloaded by this repository itself.

## Components referenced by consuming systems

The catalog is consumed by runtime systems that DO carry third-party
components. Those components are NOT distributed here and are licensed by
their own terms; their attribution lives in the consuming repository:

- [ephemeral-agent-org](https://github.com/arvisdev/ephemeral-agent-org) —
  the orchestration runtime that resolves this catalog's `index.json` —
  see its `THIRDPARTY-NOTICES.md` for the runtime, executor-image, and
  Go-module attribution.

## Note on distribution

Because this repository ships documents only, no third-party license
obligations are triggered by distributing or mirroring it. The catalog's
own license is Apache-2.0 — see `LICENSE` and `NOTICE`.
