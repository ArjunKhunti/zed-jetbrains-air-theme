# Screenshot Guide

Registry screenshots should be captured from a real Zed installation using
the released theme JSON. Do not use generated editor mockups.

## Required Capture Set

Capture one overview for each theme variant, then use Dark Blue for the
workflow-specific images:

| Screenshot | Content to show |
| --- | --- |
| Dark Blue overview | TypeScript or TSX with imports, types, functions, JSX, strings, and diagnostics |
| Dark Rosé overview | Python with classes, decorators, type annotations, docstrings, and exceptions |
| Dark Forest overview | Rust or Go with types, methods, constants, and comments |
| Documentation | Markdown with headings, lists, links, emphasis, code spans, and a fenced code block |
| Configuration | YAML plus `.env` content showing keys, values, numbers, booleans, URLs, and comments |
| Operations | Terminal or log output with timestamps, paths, JSON fragments, warnings, and errors |

## Capture Standards

- Use a 16:10 or 16:9 window at native resolution.
- Keep the editor font between 14 and 16 px and use a widely available
  monospace font.
- Hide personal paths, account names, tokens, and unrelated notifications.
- Show the tab bar, gutter, active line, minimap or scrollbar, and a small
  portion of the project panel so UI colors are visible.
- Use realistic code that fits without horizontal scrolling.
- Capture PNG files without recompression artifacts.
- Use descriptive alternative text in the README.

## Recommended Files

Screenshots should be saved to `assets/screenshots/`:

```text
assets/screenshots/
├── dark-blue-typescript.png
├── dark-rose-python.png
├── dark-forest-rust.png
├── dark-blue-markdown.png
├── dark-blue-config.png
└── dark-blue-terminal-logs.png
```

Once captured, replace the placeholder table in the README with the actual
screenshots and update the table to reference the real file paths.
