---
id: adr-0003
type: adr
title: Define package contents with an explicit allowlist
status: accepted
created: "2026-12-08"
updated: "2026-12-08"
tags: [package]
related: [adr-0001, adr-0002]
---

# Define package contents with an explicit allowlist

## Context

The repository includes maintainer resources, framework-specific installed documentation, generic reusable sources, and other files that do not all belong in an adopter package. The manifest records an expected destination set and exclusions for repository resources.

## Decision

Manifest entries are the package inclusion allowlist. Each entry explicitly maps a source to a destination and declares its classification and mode. Exclusions are safeguards against implicit discovery; they never cancel explicit entries. Canonical templates are selected and mapped individually rather than distributed wholesale.

## Consequences

Package contents and destinations are reviewable in one inventory, and validation can compare entries with expected destinations. Adding content requires an explicit mapping and corresponding validation expectation. The workflow validates the declaration; it does not create or extract a package.

## Alternatives considered

No implicit directory-copy or exclusion-driven inclusion model is recorded as an adopted alternative. The available history does not establish a detailed comparison of packaging technologies.
