# Changelog

All notable changes to this extension are documented here.

The project follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

- Added `categories` and `license` fields to `extension.toml`.
- Added `assets/screenshots/` directory with screenshot capture guide.
- Improved README with screenshot placeholder table and updated file tree.
- Updated CONTRIBUTING.md with screenshot placement guidance.
- Enhanced `scripts/validate.py` with categories, license, and screenshot checks.
- Removed empty `.agents/` and `.codex/` directories.
- Updated `.gitignore` to exclude agent tool directories.

## [0.0.1] - 2026-06-14

### Added

- **Three theme variants**: JetBrains Air Dark Blue, Dark Rosé, and Dark Forest.
- **Broad syntax coverage**: Tree-sitter and semantic-token roles for functions,
  methods, types, properties, parameters, namespaces, decorators, built-ins,
  and embedded languages.
- **Editor surfaces**: tab bar, title bar, status bar, toolbar, panels, gutter,
  scrollbar, minimap, indent guides, active/highlighted lines, search matches,
  and document highlights.
- **Diagnostic colors**: error, warning, info, hint, conflict, and their
  background/border variants.
- **Version-control decorations**: created, deleted, modified, renamed,
  conflict, ignored, added, and hidden states.
- **Terminal ANSI colors**: 16-color palette with bright and dim variants.
- **Collaboration (players)**: multi-cursor support with 8 distinct color slots.
- **Registry-ready manifest**: `extension.toml` with all required metadata.
- **Automated validation**: `scripts/validate.py` with manifest, theme schema,
  JSON structure, color format, and consistency checks.
- **CI pipeline**: GitHub Actions workflow for pull-request validation.
- **Documentation**: README, CONTRIBUTING, CHANGELOG, LICENSE, and screenshot
  capture guide.
