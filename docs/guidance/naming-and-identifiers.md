# Naming and identifiers

Use filenames and identifiers that are readable, stable, and easy to link.

## Files

Use lowercase words separated by hyphens for new document filenames, with the `.md` extension. Keep filenames descriptive and avoid dates unless date-based naming is useful for an ordered series such as release notes. Existing projects may retain a consistent established convention. Adopter collection templates use descriptive names such as `_adr-template.md`, `_change-request-template.md`, and `_feature-spec-template.md` in their respective collection directories.

In the framework repository only, installed copies use names ending in `-framework` to distinguish them from generic canonical sources and adopter destinations. This repository-specific suffix is not part of the adopter naming convention. See [the framework overview](../project-overview-framework.md).

## Document IDs

Follow the [metadata identifier rules](metadata.md#identifiers): lowercase ASCII letters, digits, and hyphens; begin with a letter; unique within the project; stable after creation. Prefixes and numbering are optional. If adopted, define the pattern once and use it consistently. Do not infer identity solely from a mutable title or file path.

## Titles

Use a concise title that describes the document's subject. A title may change without changing the document ID. Template filenames should make their document kind clear; adopter collection examples use the descriptive names listed above.
