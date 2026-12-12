# Adopting the framework

Adopt the parts that improve a project's shared understanding. The framework does not require a specific language, architecture, build system, testing tool, project platform, or repository layout.

## A practical start

1. Identify the project's existing sources of truth and documentation conventions.
2. Add or adapt a project index and a concise overview. Make the index the navigation entry point.
3. Adopt the metadata fields and status terms that fit. Document meaningful local extensions or deviations.
4. Add requirements, decisions, investigations, test plans, and other documents when they solve a real communication need. Start from the relevant template.
5. Add project-specific contributor or AI instructions, including setup and verification guidance where applicable.
6. Review links and ownership. Note the framework version or adopted convention baseline if it will help future maintainers.

## Package and adaptation

The distributed ZIP is for adopting the framework in an existing project. It contains selected files at their declared project-root destinations; it does not include the package-building script or its PyYAML dependency. Package creation and validation are framework maintenance tasks performed in the framework source repository. Adopters use the ZIP contents and the guidance here; they do not need the maintainer build commands or dependencies.

The package is designed for an existing project root without a wrapper directory. Before extraction, inspect all package destinations and resolve collisions explicitly. Ordinary ZIP extraction can overwrite files, so do not extract over conflicting content. Preserve existing root `README.md` and `AGENTS.md`; manually merge relevant content from the temporary integration helpers, then remove the helpers when integration is complete.

Adapt starter documents and collection templates to the project's existing structure and conventions; projects may rename directories or omit documents that do not help. When templates are copied, renamed, or relocated, update relative links to match actual file locations. Preserve stable identifiers and make authoritative documents easy to find from the index. The manifest uses generic adopter destination names; framework-specific installed copies in this repository are not adopter destinations.

## Review adoption

After using the conventions, adjust local practice when it creates friction. If a change could benefit other projects, propose it to the framework owner and consider whether it changes the [versioning policy](versioning.md).
