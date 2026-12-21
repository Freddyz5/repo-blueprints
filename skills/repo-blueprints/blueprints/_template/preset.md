---
name: my-preset
description: One line saying what this family of variants is for.
language: Any
placeholders:
  - token: __Module__
    meaning: Module / business concept name
    case: PascalCase plural
---

<!--
Copy this folder to start a new preset:
  cp -r blueprints/_template blueprints/<your-preset>
Rename `example-variant`, fill every section and run:
  python3 scripts/validate_blueprints.py blueprints
-->

## Naming

- Language of identifiers: …
- Modules: …
- Technical folders: …
- Files: …
- Exceptions: …

## Conventions

- Module entry point: …
- Shared module: …
- Tests: …
- Commands: where they are defined and how they are run …

## Layout

- Standalone: …
- Monorepo: …

## Questions

Optional. Project-level decisions this preset leaves open; asked once at the start and recorded in `.blueprint.json` under `decisions`.

- …
