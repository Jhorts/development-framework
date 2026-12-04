# Future schema validation

Automated validation is intentionally not implemented in this initial framework version. The human-readable rules in [Metadata](../standards/metadata.md) are the source convention; a future machine-readable schema should encode the same rules rather than create a competing definition.

## Planned relationship

1. **Conventions** define fields, types, dates, statuses, and relationships in plain language. Future validation must account for YAML parser behavior and ensure date values are interpreted consistently as date strings; quoting date values in frontmatter helps establish that behavior.
2. **Schemas** express checkable parts of those conventions in JSON Schema or another suitable format. They should distinguish universally required fields from conditional and optional fields and allow documented project extensions where practical.
3. **Validation** checks documents against the selected schema and reports locations, violated rules, and useful explanations. It should not silently rewrite project knowledge.
4. **Validation reports** identify nonconforming documents and classify issues so maintainers can review them.
5. **Remediation** updates documents or proposes an approved convention change. Reports should help identify the affected material and avoid discarding validated knowledge.

Future work should begin with a small schema for the shared frontmatter, test it against the templates, and document extension behavior before adding repository-wide automation. No particular validator, CI system, or project configuration is required by this framework.
