# Optional GitHub workflow

GitHub is one possible collaboration platform, not a framework requirement. Projects can map the concepts below to another platform or use a lighter process.

## Roles

- **Issues** describe proposed work, questions, or defects and support discussion and tracking. Link from durable documents when needed; avoid copying changing issue state into Markdown.
- **Pull Requests (PRs)** propose and review a set of changes before integration. They provide a place for review discussion and a record of what changed.
- **Branches** isolate concurrent work before it is integrated. Branch naming and lifetime are project choices.
- **Commits** record coherent changes in repository history. Commit message conventions are optional project choices.
- **Projects** can organize and view work across issues and PRs. They are optional and should not become a required second copy of documentation.
- **Releases and tags** identify repository snapshots or communicate packaged changes. A tag is a Git reference to a commit; a release is a platform presentation that may include notes or downloadable artifacts. They are optional and distinct.

## A lightweight flow

A project may discuss work in an issue, propose changes in a PR, review them, and integrate them through its chosen branch and commit practices. For a decision with lasting consequences, record the accepted decision in an ADR and link relevant issue or PR context. For a release, publish notes if they help users and maintainers. Choose only the process that fits the project.
