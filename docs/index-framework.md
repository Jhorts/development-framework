---
id: framework-project-index
type: project-index
title: Development Framework project documentation
status: active
created: "2026-12-08"
updated: "2026-12-11"
tags: []
related: []
---

# Development Framework project documentation

This index navigates durable documentation for the framework project. Rolling work files and installed template examples are not formal project records.

## Getting started and project context

- [Framework documentation landing page](README-framework.md) — entry point for this project's maintained documentation.
- [Project overview](project-overview-framework.md) — purpose, users, concepts, architecture, package model, and current limitations.
- [Project requirements](requirements-framework.md) — authoritative maintained requirements and explicit boundaries.
- [Documentation instructions](AGENTS.md) — local rules for work under `docs/`.
- [Root contributor instructions](../AGENTS.md) and [framework maintenance guide](../MAINTAINING.md) — repository-wide contribution context and source/copy maintenance.
- [Changelog](../CHANGELOG.md) — notable framework changes.
- [Release notes for version 0.2.1](release-notes/release-notes-0.2.1-framework.md) — summary of the release prepared for initial public release, not yet published.
- [Release notes for version 0.2.0](release-notes/release-notes-0.2.0-framework.md) — historical notes for the unpublished 0.2.0 baseline.

## Architecture decisions

- Formal architecture decisions. Current records:
  - [ADR-0001: Three-layer documentation architecture](adrs/adr-0001-three-layer-documentation.md)
  - [ADR-0002: Package distribution into an existing project](adrs/adr-0002-package-distribution.md)
  - [ADR-0003: Explicit package inclusion](adrs/adr-0003-explicit-package-inclusion.md)
  - [ADR-0004: Framework dogfooding and copy naming](adrs/adr-0004-framework-dogfooding.md)
  - [ADR-0005: Lightweight, project-neutral design](adrs/adr-0005-lightweight-project-neutral-design.md)

## Guidance and standards

- [Documentation standard](guidance/documentation.md) — format, structure, optional content, and upkeep.
- [Metadata standard](guidance/metadata.md) — frontmatter, types, statuses, IDs, and relationships.
- [Naming and identifiers](guidance/naming-and-identifiers.md) — file, title, and ID conventions.
- [Linking and traceability](guidance/linking-and-traceability.md) — useful relationships between records.
- [Project lifecycle](guidance/lifecycle.md) and [documentation lifecycle](guidance/documentation-lifecycle.md) — where records help and how to maintain them.
- [AI-assisted development](guidance/ai-assisted-development.md) — evidence, review, and responsible contribution.
- [Maintaining documentation](guidance/maintaining-documentation.md) — ongoing review and correction.
- [Adopting the framework](guidance/adopting-framework.md) — adapting the declared package and conventions.
- [Optional GitHub workflow](guidance/github-workflow.md) — one possible mapping to GitHub collaboration features.
- [Versioning](guidance/versioning.md) — framework version policy and release records.

## Collections and installed template examples

These framework-specific `*-template-framework.md` files demonstrate installed collection structures; they are not formal records or adopter package sources. Canonical generic sources live under root `templates/collections/` and are mapped separately.

- [ADR template example](adrs/_adr-template-framework.md)
- [Change request template example](change-requests/_change-request-template-framework.md)
- [Feature specification template example](feature-specs/_feature-spec-template-framework.md)
- [Investigation template example](investigations/_investigation-template-framework.md)
- [Test plan template example](test-plans/_test-plan-template-framework.md)
- [Release note template example](release-notes/_release-note-template-framework.md)
- [Retrospective template example](retrospectives/_retrospective-template-framework.md)

## Working documents

- [`docs/work/feature-requests-framework.md`](work/feature-requests-framework.md) — informal feature intake and scratch requests.
- [`docs/work/bugs-framework.md`](work/bugs-framework.md) — informal defect intake.
- [`docs/work/notes-framework.md`](work/notes-framework.md) — scratch observations.

These are disposable working records, not authoritative requirements or formal records. Preserve context and intentionally triage entries; promote validated, durable findings to the appropriate record or tracker.

## Framework-installed copies and canonical sources

- [Installed version](VERSION-FRAMEWORK) and [installed license](LICENSE-FRAMEWORK) are framework-specific copies of root release files.
- Canonical sources are maintained under repository-root `templates/`, not installed as a matching full tree here. Start with the [required-document sources](../templates/required-documents/README.md), [ADR source template](../templates/collections/adr.md), or [work-record sources](../templates/work/notes.md). See [MAINTAINING.md](../MAINTAINING.md) for source-to-copy mappings.
- The [package manifest](../package-manifest.yaml) defines adopter destinations; it does not maintain framework-installed copies.
- [`schemas/README.md`](../schemas/README.md) describes possible future schema validation; schemas are not implemented.
