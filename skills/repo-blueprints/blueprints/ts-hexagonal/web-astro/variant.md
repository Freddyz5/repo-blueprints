---
name: web-astro
preset: ts-hexagonal
description: Astro website organized by modules, with thin pages and the site's text kept in content/.
extends:
---

## When to use

- Content-driven sites: landings, portfolios, catalogs, blogs, with islands of interactivity.
- For app-like products with authenticated, highly interactive screens, prefer `web-next`.

## Required

- `public/` — static assets.
- `src/content/site.json` — the site's text (titles, descriptions, copy).
- `src/pages/` — routes. Thin: they only compose modules imported from their `index`.
- `src/modules/__Module__/index.ts` — the module's public API.
- `src/modules/__Module__/components/` — the module's components.

Modules are wrapped in `src/modules/` because they share `src/` with `pages/` and `content/`.

## Optional

- `src/modules/__Module__/hooks/` — when interactive islands need state or effects.
- `src/modules/__Module__/services/` — API clients used by the module (no business logic).
- `src/modules/__Module__/constants/` — values the module's code uses (list options, states, limits).
- `src/modules/__Module__/utils/` — pure helpers of the module.
- `src/modules/__Module__/layout/` — internal layout pieces of the module.
- `src/modules/shared/` — components, hooks, layouts, services and utils used by two or more modules.

## Growth rules

- Multilingual site → one file per language in `src/content/` (`es.json`, `en.json`) instead of `site.json`.
- A component used by a second module moves to `src/modules/shared/components/`.
- Bilingual URLs → one route folder per locale in `src/pages/` (`es/`, `en/`), each segment in its own language.

## Questions

- Language of URLs, if the preset question was not answered yet: Spanish only, English only, or bilingual (and the default locale)?

- Which sections or modules does the site start with?
- Will the site be multilingual? (changes `content/`)
- Does it consume an API from this project (`api-graphql` / `api-rest`)?
