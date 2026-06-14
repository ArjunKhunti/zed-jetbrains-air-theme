# JetBrains Air Theme for Zed

A low-glare dark theme family for [Zed](https://zed.dev), inspired by the
focused visual hierarchy and restrained color system of JetBrains Air.

JetBrains Air uses a dark neutral foundation, clear structural contrast, and
purposeful syntax colors instead of rainbow highlighting. It is designed for
long coding sessions across source code, configuration files, documentation,
diffs, and terminal workflows.

## Themes

- **JetBrains Air Dark Blue**: the default blue-accented palette.
- **JetBrains Air Dark Rosé**: a warmer rose and violet palette.
- **JetBrains Air Dark Forest**: a low-glare green palette.

All variants share the same syntax roles and editor behavior. Only the palette
changes.

## Highlights

- Consistent Tree-sitter and semantic-token roles for functions, methods,
  types, properties, parameters, namespaces, decorators, and built-ins.
- Intentional highlighting for Markdown, HTML, CSS selectors, diffs, Git
  commits, configuration formats, and embedded code.
- Balanced diagnostics, version-control states, terminal colors, and editor
  surfaces.
- Restrained saturation and predictable color meaning for comfortable
  all-day use.

## Screenshots

Screenshots captured from Zed are stored in [`assets/screenshots/`](assets/screenshots/).

| Theme | Preview |
|-------|---------|
| JetBrains Air Dark Blue | `assets/screenshots/dark-blue-typescript.png` |
| JetBrains Air Dark Rosé | `assets/screenshots/dark-rose-python.png` |
| JetBrains Air Dark Forest | `assets/screenshots/dark-forest-rust.png` |

The full capture specification is documented in
[docs/SCREENSHOTS.md](docs/SCREENSHOTS.md).

---

*Screenshots will be added before the registry pull request. See the
[screenshot guide](docs/SCREENSHOTS.md) for the capture matrix and quality
standards.*

## Installation

### Zed Extension Registry

After the extension is published:

1. Open the command palette.
2. Run `zed: extensions`.
3. Search for `JetBrains Air`.
4. Install the extension.
5. Open `theme selector: toggle` and select a JetBrains Air variant.

### Development Install

1. Clone this repository.
2. In Zed, run `zed: install dev extension`.
3. Select the repository directory.
4. Choose a JetBrains Air variant from `theme selector: toggle`.

Zed should list all three variants. If it does not, open `zed: open log` and
check for manifest or theme-schema errors.

## Development

The extension is intentionally static and contains no Rust or WebAssembly
code.

```text
.
├── extension.toml
├── themes/
│   └── jetbrains-air.json
├── assets/
│   └── screenshots/
├── scripts/
│   └── validate.py
└── docs/
    └── SCREENSHOTS.md
```

Run the repository checks before opening a pull request:

```sh
python3 scripts/validate.py
```

To include validation against Zed's official theme schema:

```sh
curl -fsSL https://zed.dev/schema/themes/v0.2.0.json \
  -o /tmp/zed-theme-schema.json
python3 -m pip install jsonschema
python3 scripts/validate.py --schema /tmp/zed-theme-schema.json
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the review checklist and
[CHANGELOG.md](CHANGELOG.md) for release history.

## Publishing

Zed extensions are published through
[`zed-industries/extensions`](https://github.com/zed-industries/extensions).
For the initial registry submission:

1. Test this repository as a Zed dev extension.
2. Push the release commit to the public repository's `main` branch.
3. Add it as an HTTPS submodule at
   `extensions/jetbrains-air-theme`.
4. Add the following matching registry entry:

```toml
[jetbrains-air-theme]
submodule = "extensions/jetbrains-air-theme"
version = "0.0.1"
```

The submodule commit must be reachable from a branch, and the registry version
must exactly match `extension.toml`.

## Inspiration

This theme is an independent project inspired by JetBrains Air's visual
direction. It is not affiliated with or endorsed by JetBrains.

JetBrains and related marks are trademarks of JetBrains s.r.o.

## License

[MIT](LICENSE)
