# Maintaining Development Framework

This file is for maintainers of the framework source repository. The root `templates/` directory is the canonical source for reusable templates. Framework-installed documentation under `docs/` demonstrates adoption by this project; its `*-framework.md` files and required-document copies are intentional copies, not independent sources.

## Updating installed copies

When a canonical template changes, review and update its corresponding installed copy:

- `templates/required-documents/{index,project-overview,requirements}.md` correspond to `docs/{index,project-overview,requirements}-framework.md`. The adopter package uses the generic destination names without the `-framework` suffix.
- `templates/required-documents/README.md` is a package-only landing page for adopters. This repository uses its root `README.md` and `docs/index-framework.md` for repository and documentation navigation, so it has no installed `docs/` copy.
- Each `templates/collections/*.md` corresponds to its descriptive `docs/<collection>/*-template-framework.md` installed copy. The adopter package uses the matching descriptive template name without the `-framework` suffix.
- Each `templates/work/*.md` corresponds to `docs/work/*-framework.md`; the adopter package keeps the generic source filenames.
- Root `VERSION` and `LICENSE` are authoritative. Their framework-installed copies are `docs/VERSION-FRAMEWORK` and `docs/LICENSE-FRAMEWORK`; the adopter destinations are `docs/VERSION` and `docs/LICENSE`.

Do not blindly overwrite project-specific documentation or populated working records. Compare the source and installed copy, preserve project-specific context, and deliberately reconcile applicable template changes. For collection examples, keep the project-identification note that identifies them as installed examples, while verifying the substantive structure and instructions remain aligned.

## Checking for drift

The package manifest maps package source files to adopter destinations only. It does not define the relationship between canonical sources and this repository's framework-installed copies. Maintain that relationship manually using the mappings above: compare substantive sections and instructions, preserve framework-identification notes and canonical-source links, and inspect frontmatter and relative links in both contexts. Do not blindly overwrite project-specific documentation or populated working records.

## Package preparation

Use `package-manifest.yaml` as the explicit package inventory. Confirm every listed source exists, destination paths are unique, all required entries are present, and excluded repository resources are absent. The manifest is declarative; no package builder is currently implemented. Any future packaging process must stop or require explicit resolution on destination collisions and must not silently overwrite adopter files.

The package is intended to extract directly into an adopter's existing project root, without a wrapper directory. It is curated from explicit files rather than copied from the repository. Do not include populated framework project documents, installed `*-framework.md` examples, the source template tree, maintainer files, Git metadata, or generated output.

## Release and validation status

The root `VERSION` is authoritative and is copied to `docs/VERSION-FRAMEWORK`; the root license is copied to `docs/LICENSE-FRAMEWORK`. For adopters, the package maps those same root files to `docs/VERSION` and `docs/LICENSE`. Update installed copies deliberately when their sources change. Follow [versioning guidance](docs/guidance/versioning.md) and record notable changes in `CHANGELOG.md`. Schema validation, package generation, and synchronization automation are not implemented.

The workflow under `.github/workflows/repository-validation.yml` runs on pushes and pull requests. It uses `actions/checkout@v4` and the Ruby/YAML runtime available on `ubuntu-latest` to check manifest parsing, source existence, valid entry classifications and modes, relative destinations, and destination uniqueness. It does not build a package, validate documentation schemas, or prove link integrity.
