---
id: adr-0005
type: adr
title: Keep the framework lightweight and project-neutral
status: accepted
created: "2026-12-08"
updated: "2026-12-08"
tags: [scope, design]
related: [framework-project-requirements]
---

# Keep the framework lightweight and project-neutral

## Context

The framework is intended to serve projects with different technical stacks, structures, and collaboration practices. A mandatory toolchain or process would limit adoption and add ongoing maintenance overhead.

## Decision

Keep the framework technology-, language-, architecture-, and project-management-tool-neutral. Keep adoption selective and lightweight. Provide human-readable conventions and templates that are useful without automation or a particular toolchain; introduce automation only when justified by a demonstrated need.

## Consequences

Projects can adapt the conventions to local needs and use them with different tools. The framework does not promise uniform process or automated enforcement. Contributors must review documentation and package declarations with lightweight human and workflow checks. The available history establishes this direction but not a detailed evaluation of particular tools or methodologies.

## Alternatives considered

No required toolchain or project-management platform is established. The available project history does not record specific alternatives or a comparative evaluation.
