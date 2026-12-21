# Blueprint specification

A blueprint library has two levels:

- **Preset**: a family of variants that share conventions (a language, an architecture style, a team's taste). Example: `ts-hexagonal`, `python-fastapi`, `go-clean`.
- **Variant**: the structure of one kind of project inside that preset. Example: `core`, `api-rest`, `web-next`.

```
blueprints/
└── <preset>/
    ├── preset.md
    └── <variant>/
        ├── variant.md
        └── tree/
```

Names of presets and variants are lowercase kebab-case.

---

## preset.md

```md
---
name: ts-hexagonal
description: One line saying what this family is for.
language: TypeScript        # free text: any language or mix
placeholders:
  - token: __Module__
    meaning: Module / business concept name
    case: PascalCase plural   # e.g. Users
  - token: __Entity__
    meaning: Main entity of the module
    case: PascalCase singular # e.g. User
---

## Naming
Language of identifiers, casing for modules, technical folders and files, plus any exceptions.

## Conventions
Rules shared by every variant of the preset (tests, entry points, shared module…).

## Layout
How variants are combined: standalone projects, monorepo layout, or both.

## Questions
Project-level decisions the preset leaves open (e.g. language of comments or URLs).
Asked once at the start; answers go to `.blueprint.json` under `decisions`.
```

Required: the frontmatter fields `name`, `description`, `language`, `placeholders`, and the sections **Naming** and **Conventions**. **Layout** is required when the preset has more than one variant. **Questions** is optional.

---

## variant.md

```md
---
name: web-next
preset: ts-hexagonal
description: One line saying what kind of project this is.
extends:                     # optional, another variant of the same preset
---

## When to use
Situations this variant fits, and when to pick a sibling instead.

## Required
Paths that always exist. Must match `tree/`.

## Optional
Paths created only when needed, each with the reason to create it.

## Growth rules
Thresholds that trigger structural changes (when to split, when to add a folder).

## Questions
What to ask the user before scaffolding this variant.
```

Optional sections: **Rules** (variant-specific rules on top of the preset), **Notes**.

Required: the frontmatter fields `name`, `preset`, `description`, and the sections **When to use**, **Required**, **Optional**, **Growth rules**, **Questions**.

---

## tree/

The skeleton that gets copied, with real names and real extensions (`.ts`, `.py`, `.go`, `.astro`…).

- Only **required** paths go in `tree/`. Optional paths are described in `variant.md` and created on demand.
- Concrete names are replaced by the preset's placeholders: `tree/src/__Module__/__Entity__Repository.ts`.
- A folder containing a placeholder is a **repeatable unit**: it is copied once per module the user asks for.
- Files are empty or contain a minimal stub. Do not put real logic in a blueprint.
- Empty folders contain a `.gitkeep` so git keeps them.

---

## extends

A variant can extend another variant of the same preset:

- Its `tree/` is overlaid on the parent's: same path replaces, new path adds.
- Its sections are appended to the parent's sections.
- To remove something inherited, add a **Removes** section listing the paths.

Only one level of `extends` is recommended. Deeper chains are allowed but harder to read.

---

## Where blueprints are discovered

The skill looks in these places, in this order. The first match for a `preset/variant` name wins, so a local copy overrides the built-in one:

1. `.blueprints/` at the root of the current repository (project-local).
2. `~/.repo-blueprints/` (personal, shared by all your projects).
3. `blueprints/` inside the skill (built-in).

Each location uses the same `<preset>/<variant>/` structure.

---

## The `.blueprint.json` record

Every scaffolded project gets a record at its root, so the skill can expand and audit it later:

```json
{
  "preset": "ts-hexagonal",
  "variants": [
    { "name": "core", "path": "packages/core" },
    { "name": "web-next", "path": "apps/web" }
  ],
  "modules": ["Users", "Orders"],
  "layout": "monorepo",
  "decisions": {
    "commentsLanguage": "es",
    "urlLanguage": "bilingual",
    "defaultLocale": "es"
  }
}
```

`decisions` holds the answers to the preset's and variants' **Questions** that affect later work. The skill reads them before generating code and never asks them again; a decision that is missing is asked, not assumed.

---

## Validation

Run `python3 scripts/validate_blueprints.py <blueprints-dir>` to check that every preset and variant follows this spec.
