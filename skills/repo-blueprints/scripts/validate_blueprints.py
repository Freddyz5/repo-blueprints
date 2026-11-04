#!/usr/bin/env python3
"""Validate a blueprints directory against VARIANT_SPEC.md.

Usage:
    python3 validate_blueprints.py [BLUEPRINTS_DIR]

BLUEPRINTS_DIR defaults to the `blueprints/` folder next to this script.
Exits with status 1 when any error is found. No third-party dependencies.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

PRESET_FIELDS = ("name", "description", "language", "placeholders")
PRESET_SECTIONS = ("Naming", "Conventions")
VARIANT_FIELDS = ("name", "preset", "description")
VARIANT_SECTIONS = ("When to use", "Required", "Optional", "Growth rules", "Questions")
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
TOKEN = re.compile(r"__[A-Za-z]+__")


def parse_markdown(path: Path) -> tuple[dict, list[str], str]:
    """Return (frontmatter, placeholder tokens, body)."""
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not match:
        return {}, [], text
    raw, body = match.groups()
    meta: dict[str, str] = {}
    tokens: list[str] = []
    for line in raw.splitlines():
        top = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if top:
            key, value = top.groups()
            meta[key] = value.split("#", 1)[0].strip()
            continue
        token = re.match(r"^\s*-\s*token:\s*(\S+)", line)
        if token:
            tokens.append(token.group(1))
    if tokens:
        meta["placeholders"] = ",".join(tokens)
    return meta, tokens, body


def sections(body: str) -> dict[str, str]:
    parts = re.split(r"^## +(.+?)\s*$", body, flags=re.M)
    return {parts[i].strip(): parts[i + 1] for i in range(1, len(parts) - 1, 2)}


def tree_paths(tree: Path) -> set[str]:
    paths = set()
    for item in tree.rglob("*"):
        rel = item.relative_to(tree).as_posix()
        paths.add(rel + "/" if item.is_dir() else rel)
    return paths


def validate_variant(variant_dir: Path, preset_name: str, tokens: list[str],
                     siblings: set[str], errors: list[str]) -> None:
    where = variant_dir.as_posix()
    if not KEBAB.match(variant_dir.name):
        errors.append(f"{where}: variant folder name must be kebab-case")
    md = variant_dir / "variant.md"
    if not md.is_file():
        errors.append(f"{where}: missing variant.md")
        return
    meta, _, body = parse_markdown(md)
    for field in VARIANT_FIELDS:
        if not meta.get(field):
            errors.append(f"{md}: missing frontmatter field '{field}'")
    if meta.get("name") and meta["name"] != variant_dir.name:
        errors.append(f"{md}: name '{meta['name']}' does not match folder '{variant_dir.name}'")
    if meta.get("preset") and meta["preset"] != preset_name:
        errors.append(f"{md}: preset '{meta['preset']}' does not match parent '{preset_name}'")
    parent = meta.get("extends")
    if parent and parent not in siblings:
        errors.append(f"{md}: extends '{parent}', which is not a variant of '{preset_name}'")

    found = sections(body)
    for name in VARIANT_SECTIONS:
        if name not in found:
            errors.append(f"{md}: missing section '## {name}'")

    tree = variant_dir / "tree"
    if not tree.is_dir() or not any(tree.iterdir()):
        if not parent:
            errors.append(f"{where}: missing or empty tree/")
        return
    paths = tree_paths(tree)

    undeclared = sorted({t for rel in paths for t in TOKEN.findall(rel) if t not in tokens})
    for token in undeclared:
        errors.append(f"{where}/tree: placeholder {token} is not declared in preset.md")

    if parent:
        return  # required paths may come from the parent tree
    bullets = [l for l in found.get("Required", "").splitlines() if l.lstrip().startswith("- ")]
    for line in bullets:
        for path in re.findall(r"`([^`\s]+/[^`\s]*)`", line):
            if path not in paths and path.rstrip("/") + "/" not in paths:
                errors.append(f"{md}: Required path '{path}' is not in tree/")


def validate_preset(preset_dir: Path, errors: list[str]) -> int:
    where = preset_dir.as_posix()
    if preset_dir.name != "_template" and not KEBAB.match(preset_dir.name):
        errors.append(f"{where}: preset folder name must be kebab-case")
    md = preset_dir / "preset.md"
    if not md.is_file():
        errors.append(f"{where}: missing preset.md")
        return 0
    meta, tokens, body = parse_markdown(md)
    for field in PRESET_FIELDS:
        if not meta.get(field):
            errors.append(f"{md}: missing frontmatter field '{field}'")
    found = sections(body)
    for name in PRESET_SECTIONS:
        if name not in found:
            errors.append(f"{md}: missing section '## {name}'")

    variants = sorted(p for p in preset_dir.iterdir() if p.is_dir())
    if not variants:
        errors.append(f"{where}: preset has no variants")
    if len(variants) > 1 and "Layout" not in found:
        errors.append(f"{md}: missing section '## Layout' (required with more than one variant)")
    preset_name = meta.get("name") or preset_dir.name
    siblings = {v.name for v in variants}
    for variant in variants:
        validate_variant(variant, preset_name, tokens, siblings, errors)
    return len(variants)


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "blueprints"
    if not root.is_dir():
        print(f"error: {root} is not a directory")
        return 1
    errors: list[str] = []
    presets = sorted(p for p in root.iterdir() if p.is_dir())
    total = 0
    for preset in presets:
        total += validate_preset(preset, errors)
    if errors:
        print(f"✗ {len(errors)} problem(s) found:")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"✓ {len(presets)} preset(s), {total} variant(s) valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
