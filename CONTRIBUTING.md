# Contributing

Contributions should preserve the existing JetBrains Air visual identity and
keep the extension small, predictable, and easy to review.

## Before Changing the Theme

- Confirm that the target capture is emitted by a current Zed grammar,
  language extension, or semantic-token rule.
- Reuse an existing palette role unless a new distinction materially improves
  code comprehension.
- Apply syntax-role changes consistently to all three theme variants.
- Avoid unrelated UI changes and broad palette redesigns.

## Validation

Run:

```sh
python3 scripts/validate.py
```

Then install the repository with `zed: install dev extension` and verify:

- All three themes appear in the theme selector.
- JavaScript, TypeScript, Python, and Markdown retain their visual hierarchy.
- JSON, YAML, TOML, `.env`, HTML, CSS, diffs, and terminal output remain
  readable.
- Diagnostics, selections, search matches, and active-line states are clear.

## Pull Requests

Describe the user-facing issue, the captures or UI keys affected, and why the
chosen color role solves the issue. Include before-and-after screenshots for
visual changes. Place screenshots in `assets/screenshots/` and reference them
from the pull request description.

Version changes and release notes belong in `extension.toml` and
`CHANGELOG.md`.
