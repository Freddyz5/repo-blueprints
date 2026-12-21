# repo-blueprints

[![Validate blueprints](https://github.com/Freddyz5/repo-blueprints/actions/workflows/validate.yml/badge.svg)](https://github.com/Freddyz5/repo-blueprints/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**English** · [Español](README.es.md)

An agent skill that keeps your repositories' folder structure consistent.

Ask an AI assistant to scaffold two similar projects and you usually get two different layouts. `repo-blueprints` fixes that: you describe your structure once as a **blueprint**, and the assistant copies it, grows it by explicit rules, and asks before any structural change the rules don't settle.

It works with any language or framework. It ships with one example preset (TypeScript, hexagonal architecture) and a simple format to add your own.

---

## What it does

| Mode | Ask something like | Result |
|---|---|---|
| **New** | "Start a project with a core, a REST API and a Next.js web app" | Scaffolds the chosen variants and records them in `.blueprint.json` |
| **Expand** | "Add an `Orders` module" · "Where does this hook go?" | Applies the variant's growth rules; asks before optional changes |
| **Create variant** | "Turn this repo into a blueprint" | Extracts the tree, abstracts module names, writes the variant spec |
| **Audit** | "Review this repo's structure" | Reports missing paths, naming drift and layering issues, without editing |

## How it works

The structure is **screaming architecture outside, hexagonal inside**: top-level folders are business modules (`Users`, `Orders`), and each module is split by layer. Folders a framework imposes (`app/`, `pages/`, `public/`…) keep their required shape and stay thin.

Rules live at three levels, from most general to most specific:

```
Principles   →  universal rules (organize by module, thin adapters, grow by thresholds…)
  Preset     →  conventions of a family: naming, tests, monorepo layout   e.g. ts-hexagonal
    Variant  →  one kind of project: its tree, optional paths, growth rules   e.g. web-next
```

A variant is a folder with a `variant.md` (what's required, what's optional, when to split, what to ask) and a `tree/` with the skeleton, using placeholders like `__Module__` and `__Entity__`:

```
core/tree/src/__Module__/
├── index.ts
├── domain/__Entity__.ts, __Entity__Id.ts, __Entity__Repository.ts …
├── application/__Entity____Action__.ts
└── infrastructure/__Entity____Tech__Repository.ts
```

Scaffolding a `Users` module with Drizzle turns that into `src/Users/domain/User.ts`, `src/Users/infrastructure/UserDrizzleRepository.ts`, and so on.

## Installation

### Claude Code (plugin)

```
/plugin marketplace add Freddyz5/repo-blueprints
/plugin install repo-blueprints@freddyz5
```

### Claude Code (manual)

```bash
git clone https://github.com/Freddyz5/repo-blueprints.git
cp -r repo-blueprints/skills/repo-blueprints ~/.claude/skills/
```

Use `.claude/skills/` inside a project instead of `~/.claude/skills/` to scope it to that project.

### Other agents and apps

The skill is a plain folder with a `SKILL.md`. Copy or zip `skills/repo-blueprints` into wherever your agent loads skills from.

## Included presets

### `ts-hexagonal`

TypeScript projects organized by module (screaming architecture) with a hexagonal core.

| Variant | For |
|---|---|
| `core` | Framework-agnostic business logic: `domain` / `application` / `infrastructure` per module |
| `api-graphql` | GraphQL API with typeDefs, queries and mutations co-located per module |
| `api-rest` | REST API (Hono) with routes, handlers and validation schemas per module |
| `web-astro` | Content-driven sites with thin pages and text in `content/` |
| `web-next` | Next.js App Router apps with routes in `app/` and modules in `src/` |

Each variant works standalone or inside a monorepo (`apps/` + `packages/`).

## Add your own variants

You don't need to fork this repo. The skill looks for blueprints in three places, and the first match wins:

1. `.blueprints/` in the current repository — project-specific variants.
2. `~/.repo-blueprints/` — your personal variants, available in every project.
3. `skills/repo-blueprints/blueprints/` — the built-in ones.

The fastest way is to ask: *"Create a variant from this repo"*. The assistant reads the tree, replaces concrete module names with placeholders, separates required from optional paths, and asks you to confirm before saving.

To write one by hand, copy `blueprints/_template/` and follow [`VARIANT_SPEC.md`](skills/repo-blueprints/VARIANT_SPEC.md). Then validate:

```bash
python3 skills/repo-blueprints/scripts/validate_blueprints.py path/to/blueprints
```

## Repository layout

```
.claude-plugin/              plugin and marketplace manifests
skills/repo-blueprints/
├── SKILL.md                 how the assistant uses blueprints (the four modes)
├── PRINCIPLES.md            universal rules
├── VARIANT_SPEC.md          format of presets and variants
├── blueprints/
│   ├── _template/           starting point for new presets and variants
│   └── ts-hexagonal/        example preset
└── scripts/
    └── validate_blueprints.py
```

## Contributing

New presets for other languages and stacks are very welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) © Freddy Tacuri
