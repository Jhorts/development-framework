# Linking and traceability

Links help a reader follow how project needs lead to decisions, implementation, verification, and operation. Traceability should answer useful questions without creating a duplicate work-management system.

## Link related knowledge

Use relative Markdown links for documents in the same repository. Link requirements to relevant designs or feature specifications, decisions to the context and requirements they address, test plans to the behaviors they verify, and release notes to notable changes where useful. Keep links close to the statement they explain.

The optional `related` metadata field contains document IDs only. Do not store repository paths or external URLs in it. Use ordinary relative Markdown links in document bodies to link to repository files, and labeled Markdown links for external resources, including GitHub Issues and Pull Requests. This separation is intentional: it makes future machine validation and relationship resolution more predictable. Explain non-obvious relationships in nearby body text and use meaningful link labels.

## Work tracking and external references

Issues, pull requests, and other work items can remain in their chosen system of record. Link to them from durable documentation when they provide useful context. Do not routinely duplicate their changing descriptions or status in Markdown. A project's platform is optional; see [GitHub workflow](../guidance/github-workflow.md) for one possible mapping.

## Keep traceability lightweight

Create only the links that help someone understand why work exists, what was decided, or how a result was checked. Update broken links when changing files. Avoid elaborate matrices unless project scale, risk, or a specific obligation makes them valuable.
