---
id: framework-project-requirements
type: requirements
title: Development Framework project requirements
status: active
created: "2026-12-08"
updated: "2026-12-08"
tags: []
related:
  - adr-0001
  - adr-0002
  - adr-0003
  - adr-0004
  - adr-0005
---

# Development Framework project requirements

## Purpose and intended outcomes

Development Framework helps maintainers and contributors keep useful project knowledge findable and trustworthy without imposing a particular engineering process. It provides practical documentation conventions, reusable templates, and adoption guidance. The framework should be lightweight to adopt and maintain, and useful without a required toolchain.

## Adoption and documentation organization

| ID | Requirement | Verification or acceptance notes |
| --- | --- | --- |
| REQ-001 | Adoption should require little initial effort and add documentation overhead in proportion to project size and risk. | Guidance permits selective adoption and optional records. |
| REQ-002 | Durable project knowledge must be distinguishable from transient work tracking and scratch notes. | Index durable records; keep rolling work records informal and separate. |
| REQ-003 | The framework must define clear roles for canonical sources, this project's installed documentation, and adopter package destinations. | See [ADR-0001](adrs/adr-0001-three-layer-documentation.md) and the [project overview](project-overview-framework.md). |
| REQ-004 | Existing project documentation and instructions must be preserved during adoption and integrated deliberately. | Package destinations and temporary helpers must not overwrite root `README.md` or `AGENTS.md`; see [ADR-0002](adrs/adr-0002-package-distribution.md). |

## Metadata, identifiers, and traceability

| ID | Requirement | Verification or acceptance notes |
| --- | --- | --- |
| REQ-005 | Shared metadata and naming conventions must be readable, stable, and consistently documented. | See [metadata](guidance/metadata.md) and [naming and identifiers](guidance/naming-and-identifiers.md). |
| REQ-006 | Documents should link needs, decisions, investigations, implementation, and verification where useful without requiring exhaustive traceability. | See [linking and traceability](guidance/linking-and-traceability.md). |
| REQ-007 | Templates must be useful starting points, while use of a collection or optional section remains a project choice. | Documented in the [documentation standard](guidance/documentation.md). |

## Knowledge quality and lifecycle

| ID | Requirement | Verification or acceptance notes |
| --- | --- | --- |
| REQ-008 | AI-generated and human-contributed material must be reviewed against project evidence; unsupported claims and invented project knowledge must not be presented as fact. | See [AI-assisted development](guidance/ai-assisted-development.md). |
| REQ-009 | Validated, durable findings belong in an authoritative project document or chosen tracker; transient status should not be duplicated in Markdown. | See [documentation lifecycle](guidance/documentation-lifecycle.md). |
| REQ-010 | Documentation must be updated when implementation, decisions, or conventions materially change. | Review against current repository behavior and keep source and installed copies synchronized deliberately. |
| REQ-011 | Requirements remain the authoritative home for maintained project needs; supporting guidance should not create conflicting duplicate requirements. | Keep supporting documents focused and link to this document where appropriate. |

## Package distribution and integration

| ID | Requirement | Verification or acceptance notes |
| --- | --- | --- |
| REQ-012 | The adopter package must be a curated explicit mapping from source files to predictable destinations in an existing project root, without a wrapper directory. | See [ADR-0002](adrs/adr-0002-package-distribution.md) and `package-manifest.yaml`. |
| REQ-013 | Package inclusion must be defined by explicit manifest entries; exclusions are safeguards and cannot cancel an explicit entry. | See [ADR-0003](adrs/adr-0003-explicit-package-inclusion.md); the workflow checks expected destinations. |
| REQ-014 | Destination collisions require explicit resolution; packaging must not silently overwrite adopter content. | The manifest records this policy; actual package extraction is not implemented. |
| REQ-015 | Canonical templates must remain project-neutral and must not be distributed wholesale when only selected files are intended. | Manifest entries select the included sources individually. |

## Validation, maintainability, and constraints

| ID | Requirement | Verification or acceptance notes |
| --- | --- | --- |
| REQ-016 | The framework must remain language-, technology-, architecture-, and project-management-tool-neutral. | See [ADR-0005](adrs/adr-0005-lightweight-project-neutral-design.md). |
| REQ-017 | Current guidance and declared package contents must be reviewable using lightweight conventions and validation. | Current workflow checks manifest structure, source existence, classifications, modes, destinations, and expected destinations; it does not build a package or validate documentation links. |
| REQ-018 | Canonical sources and framework-installed copies must be distinguishable and maintained separately. | See [ADR-0004](adrs/adr-0004-framework-dogfooding.md) and [MAINTAINING.md](../MAINTAINING.md). |

## Current implementation

Canonical, reusable sources are in root `templates/`. This repository's framework-specific installed documentation is under `docs/`; its copies are maintained separately. `package-manifest.yaml` is a declarative inventory mapping selected repository sources to adopter destinations. The repository validation workflow checks manifest parsing, policy fields, source presence, entry classifications and modes, destination paths and uniqueness, exclusions, and the expected destination set.

There is no package generator or extractor, schema implementation, automated synchronization of installed copies, or general Markdown link checker. `schemas/README.md` describes possible future schema work. Adoption currently requires applying the declared package and resolving any collisions deliberately.

## Future possibilities

Package creation or extraction, schema validation, and synchronization or link-checking automation may be considered later if they solve a demonstrated maintenance problem. They are not current capabilities or requirements for adopters.

## Explicit non-goals

- Requiring a particular issue tracker, project-management platform, programming language, software architecture, development methodology, or CI provider.
- Requiring every template, document type, metadata extension, or process to be adopted.
- Replacing a project's root README, contributor instructions, or chosen work-tracking system.
- Building a comprehensive documentation platform or automating project knowledge decisions.

## Scope

These requirements cover the framework repository, its installed documentation, canonical templates, and the declared adopter package. See the [project overview](project-overview-framework.md).
