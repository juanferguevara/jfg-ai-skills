# Version management

The repository uses a three-part version number (MAJOR.MINOR.PATCH). Before 1.0.0, interfaces and skill behavior may change. Increment PATCH for corrections, MINOR for new capabilities or significant changes in instructions, and MAJOR for incompatible changes once stable.

## Release checklist

1. Create a focused branch on the authorized repository.
2. Record each material change in CHANGELOG.md; keep VERSION consistent.
3. Run the structural checks. Review the actual changes for privacy, provenance, and unintended behavior.
4. Review representative examples manually in each supported environment; record only verified results.
5. Obtain maintainer approval, merge, then create an annotated Git tag matching the version (for example v0.1.0).
6. Publish release notes documenting changes, validation and known limitations. If a problem is found, fix forward or revert via a reviewed change rather than rewriting shared history.

Keep private implementations separate from the public repository. Never promote private changes automatically.
