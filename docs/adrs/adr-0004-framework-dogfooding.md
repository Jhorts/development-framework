---
id: adr-0004
type: adr
title: Maintain separate framework-installed documentation
status: accepted
created: "2026-12-08"
updated: "2026-12-08"
tags: [documentation, maintenance]
related: [adr-0001]
---

# Maintain separate framework-installed documentation

## Context

The framework uses its own documentation conventions while also maintaining generic source templates for adopters. Framework requirements and project context cannot be represented by generic adopter starter content. The repository contains both source templates and installed framework-specific documents.

## Decision

Maintain this project's installed documentation under `docs/`, separately from canonical sources under root `templates/`. Canonical files use generic names; framework-installed copies use `-framework` suffixes. Adopter destinations use generic names. Use uppercase `VERSION` and `LICENSE` for canonical root files and adopter destinations, and `VERSION-FRAMEWORK` and `LICENSE-FRAMEWORK` for framework-installed copies.

## Consequences

The framework can document its own requirements and demonstrate adoption without making those details part of generic adopter content. Installed copies need deliberate review when sources change. The package manifest maps adopter files and does not generate or maintain installed copies.

## Alternatives considered

No alternative dogfooding arrangement or naming scheme is established in the available project history. The current source, installed, and destination names provide a visible distinction.
