# Development Framework

Development Framework is a reusable set of conventions, templates, and guidance for documenting software projects throughout their lifecycle. It is language-, architecture-, tooling-, and platform-neutral. Adopt only the documentation that helps a project; scale the practices to its size and risk.

The current development version is **0.1.0** (see [`VERSION`](VERSION)). This is not a published release. No license has been selected; see the owner review notes below.

## Start here

- [Adopting the framework](guidance/adopting-framework.md) explains how to introduce it to a project.
- [Documentation standard](standards/documentation.md) explains document structure and writing practices.
- [Metadata standard](standards/metadata.md) defines the shared frontmatter vocabulary.
- [Templates](templates/) provide starting structures for common project knowledge.
- [Project starter](project-starter/) contains a small set of files to adapt for a new project.
- [Lifecycle guidance](standards/lifecycle.md) describes documentation through initiation, delivery, operation, and improvement.
- [Changelog](CHANGELOG.md) records notable framework changes.

## Principles

Markdown is the default human-readable format, with YAML frontmatter for consistent metadata. Documents should link requirements, decisions, investigations, work, and releases where useful. Validated knowledge belongs in project documentation: AI agents and other contributors help create it, but are not authoritative sources of truth. Keep the source of truth clear, avoid duplicating work-tracking systems, and prefer maintainable conventions over premature automation.

## Using this repository

This repository describes the framework itself. When applying it to another project, adapt the starter files, retain relevant conventions, and add project-specific instructions where needed. Framework guidance is advisory unless a project adopts it. GitHub-specific workflows are optional; see [GitHub workflow](guidance/github-workflow.md).

## Owner review

Choose and add a license before distributing or reusing this repository. Review the initial metadata vocabulary and status terms before treating them as stable. This initial version intentionally has no automated validation, CI/CD, or project configuration requirement.
