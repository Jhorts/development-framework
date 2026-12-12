# Documentation standard

This standard describes the default shape and quality of project documentation. Projects may adopt it fully or selectively; document any local differences in their index or contributor guidance.

## Format and structure

Use Markdown (`.md`) for human-readable documents and YAML frontmatter for structured metadata. Keep each document focused on one subject and give it a descriptive title. Use headings in a logical hierarchy, concise paragraphs, lists for scannable items, and relative links to related documents in the same repository.

Use standalone YAML only when structured data or a future schema benefits from it. Do not require a particular editor, renderer, repository host, project-management tool, or configuration format.

## Frontmatter

Use a YAML block at the start of documents that follow the framework metadata convention. The opening and closing delimiter is `---`. Field names and rules are defined in [Metadata](metadata.md); examples are provided by the project's installed templates.

## Content quality

Write for a reader who may not know the project's history. Expand unfamiliar abbreviations, distinguish facts from assumptions, and record the context and rationale needed to understand decisions. Mark unresolved questions explicitly. Do not copy transient discussion when a link to its authoritative issue or pull request is enough.

## Required and optional content

Required sections apply when a project chooses to use a template; projects are not required to create every template document. A project may omit documents and optional sections that do not help its scale or risk. If a required section genuinely does not apply, briefly explain why rather than silently removing it or leaving an unexplained blank.

## Maintenance

Update documents when their authoritative content changes. Use `updated` for the date of the last meaningful content change, not every formatting touch. See [Maintaining documentation](../guidance/maintaining-documentation.md) and [Documentation lifecycle](../guidance/documentation-lifecycle.md).
