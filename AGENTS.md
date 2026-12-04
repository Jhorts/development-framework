# Instructions for AI contributors

These instructions apply to work in this framework repository. For a project initialized with this framework, first read its project index (normally `docs/index.md`) and any project-specific `AGENTS.md` files that apply to the files being changed.

## Working with project knowledge

- Follow the project's adopted documentation standards and frontmatter conventions.
- Check existing documentation and links before proposing or creating a document. Update an authoritative existing document when that is the clearest home for the information.
- Treat validated project documentation and explicitly accepted decisions as the source of truth. Preserve established decisions unless the user explicitly asks to revisit them.
- Record durable, validated findings in project documentation. Do not present investigation or model output as validated fact without checking it.
- Keep implementation and documentation synchronized when either changes materially.
- Avoid copying GitHub Issues and Pull Requests into Markdown. Link to them when useful; capture durable decisions or requirements in project documentation.
- Keep documentation proportional to project complexity and risk.

## Changes requiring discussion

Ask before making significant architectural or framework-level changes when the request does not already clearly authorize them. Explain the impact and present a concrete proposal. Routine edits within the requested scope do not need additional approval.

## Framework repository

Use the framework's own [documentation standard](standards/documentation.md), [metadata standard](standards/metadata.md), and [versioning policy](standards/versioning.md). The framework is tool- and language-neutral; do not introduce application code, mandatory project tooling, or automation outside the requested scope.
