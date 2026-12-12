---
id: framework-release-0-2-1
type: release-notes
title: Release notes for version 0.2.1
status: active
created: "2026-12-11"
updated: "2026-12-11"
tags: []
related: []
---

# Release notes for version 0.2.1

## Summary

Version 0.2.1 follows the published 0.2.0 initial public release. It corrects Windows ACL inheritance for generated package archives.

## Added, changed, and fixed

- On Windows, the temporary archive directory now inherits permissions from its destination directory. The generated ZIP therefore remains accessible according to the destination directory's ACL after atomic replacement.
- POSIX temporary-directory behavior, private package staging, archive layout, and manifest contents are unchanged.

## Known limitations and migration

No package migration steps were added. Adoption still requires checking for destination collisions and manually integrating the supplied README and AGENTS helpers. Formal schema validation and installed-copy synchronization are not implemented.
