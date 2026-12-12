# Changelog

Notable changes to Development Framework are recorded here. Dates use `YYYY-MM-DD`. This file tracks framework changes, not every project change.

## [Unreleased]

## [0.2.1] - 2026-12-11

- Fixed Windows archive temporary directories to inherit the destination directory's ACL so generated ZIPs remain accessible according to destination permissions.
- Created Windows archive temporary directories with the destination directory's inherited ACL so generated ZIPs remain accessible according to destination permissions.

## [0.2.0] - 2026-12-11

- Reorganized and consolidated project documentation into a three-layer architecture, with five architecture decision records and project-neutral templates and guidance.
- Added an explicit package manifest and Python package builder, including manifest validation, source and destination checks, collision detection, and verified ZIP generation.
- Added adoption and integration guidance, automated packaging unit tests, and GitHub Actions repository validation.
- Excluded Python bytecode from the repository and cleaned up tracked generated files.

## [0.1.0] - 2026-12-04

- Initial framework foundation prepared for owner review.
