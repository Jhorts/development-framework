---
id: adr-0003
type: adr
title: Define package contents with an explicit allowlist
status: accepted
created: "2026-12-08"
updated: "2026-12-09"
tags: [package]
related: [adr-0001, adr-0002]
---

# Define package contents with an explicit allowlist

## Context

The repository includes maintainer resources, framework-specific installed documentation, generic reusable sources, and other files that do not all belong in an adopter package. The manifest declares the source files and adopter destinations to include, along with repository paths excluded from implicit discovery.

## Decision

Manifest entries are the package inclusion allowlist. Each entry explicitly maps a source to a destination and declares its classification and mode. Exclusions are safeguards against implicit discovery; they never cancel explicit entries. Canonical templates are selected and mapped individually rather than distributed wholesale.

## Consequences

Package contents and destinations remain reviewable in the single authoritative inventory, [`package-manifest.yaml`](../../package-manifest.yaml). Adding content requires an explicit manifest entry; the builder does not discover files from directory structure. Exclusions remain safeguards and do not filter or cancel declared entries.

The Python builder at [`tools/package_framework.py`](../../tools/package_framework.py) validates the manifest and sources, stages only declared entries at their destinations, creates a versioned ZIP with destination paths at its root, and verifies that the archive contents match those destinations. It does not install or extract the package into adopter projects. The repository validation workflow at [`repository-validation.yml`](../../.github/workflows/repository-validation.yml) installs the declared PyYAML dependency, runs manifest validation and tests, and builds and verifies the package. Local maintainer commands and runtime requirements are documented in [`MAINTAINING.md`](../../MAINTAINING.md).

## Alternatives considered

No implicit directory-copy or exclusion-driven inclusion model is recorded as an adopted alternative. The available history does not establish a detailed comparison of packaging technologies.
