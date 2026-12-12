# Instructions for AI contributors

These instructions apply across the framework repository. When working in `docs/`, first read [its index](docs/index-framework.md) and [documentation instructions](docs/AGENTS.md). Root instructions also govern framework source templates, package maintenance resources, and project working records.

## Working with project knowledge

- Follow the project's adopted documentation standards and frontmatter conventions.
- Check existing documentation and links before proposing or creating a document. Update an authoritative existing document when that is the clearest home for the information.
- Treat validated project documentation and explicitly accepted decisions as the source of truth. Preserve established decisions unless the user explicitly asks to revisit them.
- Record durable, validated findings in project documentation. Do not present investigation or model output as validated fact without checking it.
- Keep implementation and documentation synchronized when either changes materially.
- Avoid copying GitHub Issues and Pull Requests into Markdown. Link to them when useful; capture durable decisions or requirements in project documentation.
- Keep documentation proportional to project complexity and risk.
- Treat `docs/work/feature-requests-framework.md`, `docs/work/bugs-framework.md`, and `docs/work/notes-framework.md` as disposable intake and scratch records. Do not silently promote, rewrite, or delete an entry; preserve its context and make an intentional triage decision. Record durable validated findings in the appropriate indexed document or chosen tracker.

## Changes requiring discussion

Ask before making significant architectural or framework-level changes when the request does not already clearly authorize them. Explain the impact and present a concrete proposal. Routine edits within the requested scope do not need additional approval.

## Framework repository

Use the framework's own [documentation standard](docs/guidance/documentation.md), [metadata standard](docs/guidance/metadata.md), and [versioning guidance](docs/guidance/versioning.md). Keep root `templates/` canonical and maintain the intentional installed copies under `docs/` as described in [MAINTAINING.md](MAINTAINING.md). Do not introduce application code, mandatory project tooling, or automation beyond the requested scope.
