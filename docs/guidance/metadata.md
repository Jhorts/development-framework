# Metadata standard

This standard defines a small shared vocabulary for documents using YAML frontmatter. It is intended to be clear to people now and expressible as a machine-readable schema later. Formal validation schemas are not currently part of the adopter package.

## Common fields

Every formal document following the framework metadata convention has these required fields. Rolling work files and temporary integration helpers are exempt; projects should state any other exceptions in their local instructions.

| Field | Type | Meaning |
| --- | --- | --- |
| `id` | string | Stable, unique document identifier within its project. |
| `type` | string | Document kind, using a value from the vocabulary below or a documented project extension. |
| `title` | string | Human-readable document title. |
| `status` | string | Current state from the applicable vocabulary below. |
| `created` | string (`YYYY-MM-DD`) | Date the document was first created. |
| `updated` | string (`YYYY-MM-DD`) | Date its meaningful content was last updated. |

`tags` and `related` are optional. Documents may add justified, document-specific fields; describe local extensions in project guidance. Avoid adding fields that merely repeat the body or another system of record.

## Dates

Use the calendar date format `YYYY-MM-DD` (for example, `"2026-04-09"`) without a time or timezone. Quote YAML date values so parsers handle them consistently as date strings. `updated` must be the same day as or later than `created`. A planned date in a body is not a metadata date.

## Types

Use a concise, lowercase, hyphen-separated type. The initial suggested types are `project-index`, `project-overview`, `requirements`, `feature-spec`, `adr`, `change-request`, `investigation`, `test-plan`, `release-notes`, and `retrospective`. Projects may add a type when it represents a useful, distinct document kind; use it consistently and document its meaning.

## Statuses

Status describes the document or the decision it records, not the state of every related task. Suggested shared values are:

- `draft`: being prepared; not yet accepted as authoritative.
- `active`: current operational documentation or guidance.
- `accepted`: a reviewed and approved decision, specification, or other record where acceptance is meaningful.
- `superseded`: replaced by a newer authoritative document or decision; link to it.
- `archived`: retained for history and no longer maintained as current guidance.

These are general defaults, not rigid mappings by document type. Use the subset meaningful to a document type. A project may define additional states where necessary, with clear meanings. Do not use a status to duplicate issue or pull request state.

## Identifiers

IDs are stable and unique within a project, using lowercase ASCII letters, digits, and hyphens. Begin with a letter and keep IDs short and descriptive. A project can use a type prefix, such as `adr-0001`, if it applies the pattern consistently. Do not change an ID merely because a title changes. See [Naming and identifiers](naming-and-identifiers.md).

## Tags and relationships

`tags` is an optional YAML sequence of short lowercase labels. Use tags to group documents across types; do not use them as a substitute for status or type.

`related` is an optional YAML sequence containing document IDs only. Do not put repository paths or external URLs in this field. Use ordinary relative Markdown links in the document body for repository files, and labeled Markdown links for external resources such as GitHub Issues and Pull Requests. This separation is intentional: it makes future machine validation and relationship resolution more predictable. Explain relationships in nearby prose or a link label when they are not obvious. See [Linking and traceability](linking-and-traceability.md).

## Example

```yaml
---
id: adr-0001
type: adr
title: Example decision title
status: accepted
created: "2026-04-09"
updated: "2026-04-09"
tags:
  - example
related:
  - req-001
---
```
