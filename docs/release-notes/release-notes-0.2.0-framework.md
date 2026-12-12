---
id: framework-release-0-2-0
type: release-notes
title: Release notes for version 0.2.0
status: active
created: "2026-12-11"
updated: "2026-12-11"
tags: []
related:
  - adr-0001
  - adr-0002
  - adr-0003
  - adr-0004
  - adr-0005
---

# Release notes for version 0.2.0

## Summary

Version 0.2.0 establishes Development Framework as a project-neutral documentation framework with a curated, validated adopter package. It is prepared for its initial public release and has not yet been published.

## Added, changed, and fixed

- Reorganized and consolidated project documentation around three distinct layers: canonical templates, framework-installed documentation, and the explicitly mapped adopter package.
- Added five architectural decision records covering the documentation architecture, package distribution, explicit inclusion, framework dogfooding, and project-neutral design.
- Added project-neutral templates and guidance for project documentation, adoption, and manual integration.
- Added an explicit package manifest and Python package builder. The implemented tooling validates manifest structure and source and destination paths, detects destination collisions, and builds and verifies a ZIP archive.
- Added packaging unit tests and GitHub Actions validation for manifest validation, tests, and package building.
- Excluded Python bytecode and cleaned up generated files from the repository.

## Known limitations and migration

Adoption requires reviewing existing destination files for collisions and manually integrating the provided README and AGENTS helpers. The package does not run an initialization wizard or integrate itself automatically. Formal schema validation and installed-copy synchronization are not implemented; schema validation remains a possible future direction.
