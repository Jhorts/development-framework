# Versioning policy

The framework repository's root `VERSION` is its canonical release version. An installed package records the adopted framework baseline in `docs/VERSION`; this does not set a versioning scheme for the adopting project.

## Semantic versioning

The intended policy follows semantic versioning, written `MAJOR.MINOR.PATCH`:

- Increase **MAJOR** for incompatible changes to established conventions or guidance.
- Increase **MINOR** for backward-compatible additions, such as new optional guidance or templates.
- Increase **PATCH** for backward-compatible corrections and clarifications.

Before a `1.0.0` release, conventions are still under development and may change as experience accumulates. The initial `0.1.0` identifies a development baseline, not a published release. Version numbers do not imply that a project must upgrade or adopt every framework update.

## Changes and releases

Framework maintainers record notable changes in the repository's `CHANGELOG.md`. When publishing a release, update the canonical `VERSION` and changelog, then optionally create a matching Git tag and release. Adopting projects may record changes in their own chosen release system. Tags and publication are not automatic, and the initial development baseline must not be treated as a published release.

An adopting project should record which framework version or conventions it adopted if that helps maintainability. It may adapt the guidance locally and should document meaningful deviations.
