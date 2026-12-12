---
id: adr-0001
type: adr
title: Keep three documentation layers distinct
status: accepted
created: "2026-12-08"
updated: "2026-12-08"
tags: [architecture, documentation]
related: [adr-0002, adr-0004]
---

# Keep three documentation layers distinct

## Context

The repository contains reusable material, documentation describing this framework project, and a declared set of files intended for adopters. These audiences need different names and project context. The package manifest maps selected sources to destinations but does not maintain the repository's installed copies.

## Decision

Maintain three layers: generic canonical sources under root `templates/`; framework-installed documentation under `docs/`; and adopter package destinations declared by `package-manifest.yaml`. Distinguish framework-installed copies with `-framework` names and use generic adopter destination names. Keep the roles clear through naming and documentation rather than adding another nested hierarchy. /guidance contains the only copy of standards documents as the framework docs should reflect the current version.

## Consequences

Readers can distinguish reusable sources, framework-specific context, and adopter-facing destinations. Framework-installed copies must be deliberately reconciled with their canonical sources. The package manifest is not a synchronization mechanism for those copies. The available project record establishes the structure, but does not establish a historical comparison of directory-hierarchy alternatives.

## Alternatives considered

The alternate option considered was dispersing templates next to the framework specific documents. This would have made separating updates of the templates and updates to the framework documents more difficult to discern.