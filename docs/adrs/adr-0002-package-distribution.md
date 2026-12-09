---
id: adr-0002
type: adr
title: Distribute selected files into an existing project
status: accepted
created: "2026-12-08"
updated: "2026-12-08"
tags: [package, adoption]
related: [adr-0001, adr-0003]
---

# Distribute selected files into an existing project

## Context

Adopters already have project roots, documentation, and contributor instructions. A package layout must make destinations predictable and must not replace established project entry points. The manifest defines destinations relative to the adopter root and sets collision handling to stop for explicit resolution.

## Decision

Design the package to extract into the existing project root without a wrapper directory. Use explicit source-to-destination mappings. Preserve existing root `README.md` and `AGENTS.md`; provide temporary integration helpers with mergeable snippets instead of distributing replacements. Require explicit resolution for destination collisions.

## Consequences

The package fits an established project layout and makes included destinations reviewable. Integration requires the adopter to merge relevant helper content and resolve collisions. No package extractor currently enforces the policy because packaging is not automated.

## Alternatives considered

The manifest explicitly excludes overwriting root entry points and declares no wrapper directory. The available history does not establish a broader comparison of extraction workflows.
