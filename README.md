# Development Framework

Development Framework is a reusable set of conventions, templates, and guidance for documenting software projects throughout their lifecycle. This repository is the framework project and also uses the framework in its own `docs/` directory. The framework is language-, architecture-, tooling-, and platform-neutral; adopters can choose the practices that fit their project.

The current development version is **0.1.0** (see [`VERSION`](VERSION)). This is not a published release. The repository uses MIT license text with an owner-resolved copyright placeholder.

## Start here

- [Project documentation index](docs/index-framework.md) is the navigation entry point for the framework project's durable documentation.
- [Framework guidance](docs/guidance/) includes the shared standards and practical guidance.
- [Canonical source templates](templates/) provide the content used in the installed documentation and adopter package.
- [Maintaining the framework](MAINTAINING.md) explains source templates, installed copies, and package preparation.
- The `docs/work/` files are disposable project intake and scratch records, not formal indexed documentation.
- [Changelog](CHANGELOG.md) records notable framework changes.

## Principles

Markdown is the default human-readable format, with YAML frontmatter for consistent metadata. Documents should link requirements, decisions, investigations, work, and releases where useful. Validated knowledge belongs in project documentation: AI agents and other contributors help create it, but are not authoritative sources of truth. Keep the source of truth clear, avoid duplicating work-tracking systems, and prefer maintainable conventions over premature automation.

## Using this repository

The repository root contains framework maintenance resources; `docs/` demonstrates the installed framework in this project. GitHub collaboration guidance is in [docs/guidance/github-workflow.md](docs/guidance/github-workflow.md). The package is a curated set of files described by [package-manifest.yaml](package-manifest.yaml), not a copy of this repository.

## Current implementation

The package manifest describes the intended adopter package, but package generation and schema validation are not implemented.
