#!/usr/bin/env python3

import argparse
import json
import re
import sys
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "extension.toml"
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
COLOR = re.compile(r"^#[0-9a-fA-F]{6}([0-9a-fA-F]{2})?$")
REQUIRED_MANIFEST_FIELDS = {
    "id",
    "name",
    "version",
    "schema_version",
    "authors",
    "description",
    "repository",
    "themes",
}


class ValidationError(Exception):
    pass


def load_json(path):
    def reject_duplicates(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValidationError(f"{path}: duplicate JSON key {key!r}")
            result[key] = value
        return result

    try:
        return json.loads(path.read_text(), object_pairs_hook=reject_duplicates)
    except json.JSONDecodeError as error:
        raise ValidationError(f"{path}: {error}") from error


def validate_manifest():
    try:
        manifest = tomllib.loads(MANIFEST_PATH.read_text())
    except tomllib.TOMLDecodeError as error:
        raise ValidationError(f"{MANIFEST_PATH}: {error}") from error

    missing = REQUIRED_MANIFEST_FIELDS - manifest.keys()
    if missing:
        raise ValidationError(f"extension.toml: missing fields: {sorted(missing)}")

    extension_id = manifest["id"]
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", extension_id):
        raise ValidationError("extension.toml: id must be lowercase kebab-case")
    if not extension_id.endswith("-theme"):
        raise ValidationError("extension.toml: theme extension id must end in '-theme'")
    if any(word in manifest["name"].lower().split() for word in ("zed", "extension")):
        raise ValidationError("extension.toml: name must not contain 'Zed' or 'extension'")
    if manifest["schema_version"] != 1:
        raise ValidationError("extension.toml: schema_version must be 1")
    if not SEMVER.fullmatch(manifest["version"]):
        raise ValidationError("extension.toml: version must be semantic x.y.z")
    if not manifest["authors"]:
        raise ValidationError("extension.toml: at least one author is required")
    if not manifest["description"].strip():
        raise ValidationError("extension.toml: description must not be empty")
    if not manifest["description"].strip().endswith("."):
        raise ValidationError("extension.toml: description must end with a period")
    if "license" in manifest and not manifest["license"].strip():
        raise ValidationError("extension.toml: license must not be empty if present")
    if "categories" in manifest:
        cats = manifest["categories"]
        if not isinstance(cats, list) or "theme" not in cats:
            raise ValidationError("extension.toml: theme extensions must include 'theme' in categories")
    if not manifest["repository"].startswith("https://github.com/"):
        raise ValidationError("extension.toml: repository must be a public HTTPS GitHub URL")
    if not manifest["themes"]:
        raise ValidationError("extension.toml: themes must register at least one theme file")

    return manifest


def validate_colors(value, location):
    if isinstance(value, dict):
        for key, child in value.items():
            validate_colors(child, f"{location}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            validate_colors(child, f"{location}[{index}]")
    elif isinstance(value, str) and value.startswith("#") and not COLOR.fullmatch(value):
        raise ValidationError(f"{location}: invalid color {value!r}")


def validate_theme(path):
    document = load_json(path)
    if document.get("$schema") != "https://zed.dev/schema/themes/v0.2.0.json":
        raise ValidationError(f"{path}: unexpected or missing theme schema URL")
    if not document.get("name") or not document.get("author"):
        raise ValidationError(f"{path}: theme family name and author are required")

    themes = document.get("themes")
    if not themes:
        raise ValidationError(f"{path}: theme family must contain at least one theme")

    names = [theme.get("name") for theme in themes]
    if None in names or len(names) != len(set(names)):
        raise ValidationError(f"{path}: theme names must be present and unique")

    syntax_keys = None
    for theme in themes:
        if theme.get("appearance") not in {"dark", "light"}:
            raise ValidationError(f"{path}: invalid appearance for {theme.get('name')!r}")
        style = theme.get("style")
        if not isinstance(style, dict):
            raise ValidationError(f"{path}: missing style for {theme['name']!r}")
        syntax = style.get("syntax")
        if not isinstance(syntax, dict) or not syntax:
            raise ValidationError(f"{path}: missing syntax map for {theme['name']!r}")
        current_keys = set(syntax)
        if syntax_keys is None:
            syntax_keys = current_keys
        elif current_keys != syntax_keys:
            raise ValidationError(
                f"{path}: syntax keys differ between theme variants"
            )

    validate_colors(document, str(path))
    return document


def validate_schema(theme_path, schema_path):
    try:
        import jsonschema
    except ImportError as error:
        raise ValidationError(
            "--schema requires the 'jsonschema' Python package"
        ) from error

    schema = load_json(schema_path)
    theme = load_json(theme_path)
    try:
        jsonschema.validate(theme, schema)
    except jsonschema.ValidationError as error:
        raise ValidationError(f"{theme_path}: schema validation failed: {error}") from error


def main():
    parser = argparse.ArgumentParser(description="Validate the Zed theme extension")
    parser.add_argument(
        "--schema",
        type=Path,
        help="path to Zed's themes/v0.2.0 JSON schema",
    )
    args = parser.parse_args()

    try:
        manifest = validate_manifest()
        registered_paths = []
        for relative_path in manifest["themes"]:
            theme_path = ROOT / relative_path
            if not theme_path.is_file():
                raise ValidationError(
                    f"extension.toml: registered theme does not exist: {relative_path}"
                )
            validate_theme(theme_path)
            if args.schema:
                validate_schema(theme_path, args.schema)
            registered_paths.append(theme_path.resolve())

        theme_files = sorted((ROOT / "themes").glob("*.json"))
        unregistered = [
            path.relative_to(ROOT)
            for path in theme_files
            if path.resolve() not in registered_paths
        ]
        if unregistered:
            raise ValidationError(f"unregistered theme files: {unregistered}")

        screenshot_dir = ROOT / "assets" / "screenshots"
        if not screenshot_dir.is_dir():
            print(
                f"warning: {screenshot_dir.relative_to(ROOT)}/ does not exist",
                file=sys.stderr,
            )

        expected = [
            "dark-blue-typescript.png",
            "dark-rose-python.png",
            "dark-forest-rust.png",
            "dark-blue-markdown.png",
            "dark-blue-config.png",
            "dark-blue-terminal-logs.png",
        ]
        missing = [name for name in expected if not (screenshot_dir / name).is_file()]
        if missing:
            print(
                f"warning: assets/screenshots/ missing: {', '.join(missing)}",
                file=sys.stderr,
            )
    except (OSError, ValidationError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    print(
        f"validated {len(manifest['themes'])} registered theme file(s) "
        f"for {manifest['id']} {manifest['version']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
