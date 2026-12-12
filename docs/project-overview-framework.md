---
id: framework-project-overview
type: project-overview
title: Development Framework project overview
status: active
created: "2026-12-08"
updated: "2026-12-11"
tags: []
related:
  - framework-project-requirements
  - adr-0001
  - adr-0002
  - adr-0004
  - adr-0005
---

# Development Framework project overview

## Purpose

Development Framework is a reusable set of conventions, templates, and practical guidance for keeping software project knowledge findable, understandable, and trustworthy through a project's lifecycle. It addresses the cost of scattered context and duplicated or stale documentation while avoiding a mandatory process or toolchain.

## Intended users

Its users are maintainers and contributors who need to explain project context, needs, decisions, and operational knowledge to current and future collaborators. It is intended to fit projects of different sizes, languages, architectures, and collaboration practices.

## Core concepts

- **Durable knowledge:** maintained requirements, decisions, guidance, and other records that explain the project over time.
- **Transient work:** intake, scratch notes, and changing task status that belong in lightweight work files or the project's chosen tracker.
- **Templates and conventions:** optional starting points for consistent records; they do not require every collection to be used.
- **Traceability:** links between needs, choices, investigations, and verification where those links help readers.

## Documentation architecture

The repository has three distinct layers, described in [ADR-0001](adrs/adr-0001-three-layer-documentation.md):

1. Root `templates/` contains canonical, generic sources used to construct selected adopter content.
2. `docs/` contains this framework project's installed, dogfooding documentation. Framework-specific copies use `-framework` names to distinguish them from generic sources. The framework's `docs/README-framework.md` is its landing page, not the adopter README.
3. `package-manifest.yaml` maps selected sources to generic adopter destinations, such as `docs/README.md`, `docs/index.md`, and `docs/adrs/_adr-template.md`. It does not generate or maintain this repository's installed copies.

The layers have different audiences and may contain different project context. They are maintained separately; see [MAINTAINING.md](../MAINTAINING.md).

## Package and adoption model

The package is designed to extract into an existing project root, without a wrapper directory. Its explicit mappings avoid distributing the repository wholesale. Existing root `README.md` and `AGENTS.md` are preserved; temporary integration helpers provide mergeable content. See [ADR-0002](adrs/adr-0002-package-distribution.md) and [adopting the framework](guidance/adopting-framework.md).

The manifest is the explicit package inventory. A Python packaging script validates it, stages declared files, and builds a verified ZIP at `dist/development-framework-<VERSION>.zip`; the repository workflow runs validation, tests, and package verification. Building is separate from adoption, which requires the adopter to inspect destination collisions and integrate the README and AGENTS helpers manually. Automated documentation synchronization is not implemented.

## Documentation, implementation, and AI assistance

Documentation states intended needs and validated project knowledge; implementation and repository configuration establish what currently exists. Contributors, including AI tools, may draft or change material, but claims and decisions need review against evidence. The [requirements](requirements-framework.md) are authoritative for maintained framework requirements; this overview provides project context.

## Maturity and limitations

Version [0.2.1](VERSION-FRAMEWORK) is the current framework baseline, following the published 0.2.0 initial public release. It includes the Windows ACL inheritance correction for generated package archives. The conventions, canonical sources, installed examples, declarative manifest, and manifest validation and packaging workflow exist. Formal schemas, installed-copy synchronization, and general link validation do not. Schema work is described as a future possibility in [`schemas/README.md`](../schemas/README.md). The framework does not require a specific issue tracker, programming language, platform, or methodology.
