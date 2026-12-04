# Versioning policy

The `VERSION` file is the canonical version of this framework. The version identifies the framework's conventions and published framework content; it does not set a versioning scheme for projects that adopt it.

## Semantic versioning

The intended policy follows semantic versioning, written `MAJOR.MINOR.PATCH`:

- Increase **MAJOR** for incompatible changes to established conventions or guidance.
- Increase **MINOR** for backward-compatible additions, such as new optional guidance or templates.
- Increase **PATCH** for backward-compatible corrections and clarifications.

Before a `1.0.0` release, conventions are still under development and may change as experience accumulates. The initial `0.1.0` identifies a development baseline, not a published release. Version numbers do not imply that a project must upgrade or adopt every framework update.

## Changes and releases

Record notable changes in [CHANGELOG.md](../CHANGELOG.md). When the owner decides to publish a release, update `VERSION` and the changelog, then optionally create a matching Git tag and release. Tags and publication are not automatic, and this repository's initial development baseline must not be treated as a published release.

An adopting project should record which framework version or conventions it adopted if that helps maintainability. It may adapt the guidance locally and should document meaningful deviations.
