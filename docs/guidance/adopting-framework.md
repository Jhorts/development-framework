# Adopting the framework

Adopt the parts that improve a project's shared understanding. The framework does not require a specific language, architecture, build system, testing tool, project platform, or repository layout.

## A practical start

1. Identify the project's existing sources of truth and documentation conventions.
2. Add or adapt a project index and a concise overview. Make the index the navigation entry point.
3. Adopt the metadata fields and status terms that fit. Document meaningful local extensions or deviations.
4. Add requirements, decisions, investigations, test plans, and other documents when they solve a real communication need. Start from the relevant template.
5. Add project-specific contributor or AI instructions, including setup and verification guidance where applicable.
6. Review links and ownership. Note the framework version or adopted convention baseline if it will help future maintainers.

## Adaptation

The package manifest declares selected sources and generic adopter destinations. It is an inventory, not a package generator; package creation and extraction are not currently automated. The package is designed for an existing project root without a wrapper directory. Review destination collisions and resolve them explicitly. Preserve existing root `README.md` and `AGENTS.md`; merge relevant content from the temporary integration helpers and then remove the helpers.

Adapt starter documents and collection templates to the project's existing structure and conventions; projects may rename directories or omit documents that do not help. When templates are copied, renamed, or relocated, update relative links to match actual file locations. Preserve stable identifiers and make authoritative documents easy to find from the index. The manifest uses generic adopter destination names; framework-specific installed copies in this repository are not adopter destinations.

## Review adoption

After using the conventions, adjust local practice when it creates friction. If a change could benefit other projects, propose it to the framework owner and consider whether it changes the [versioning policy](versioning.md).
