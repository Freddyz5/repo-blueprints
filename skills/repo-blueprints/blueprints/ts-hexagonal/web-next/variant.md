---
name: web-next
preset: ts-hexagonal
description: Next.js (App Router) web app with routes in app/ and modules directly in src/.
extends:
---

## When to use

- App-like products: authenticated areas, dashboards, highly interactive screens, server actions.
- For content-driven sites, prefer `web-astro`.

## Required

- `public/` — static assets.
- `content/site.json` — the site's text, at the root next to `app/`.
- `app/layout.tsx`, `app/page.tsx` — root layout and home route.
- `app/__route__/page.tsx` — thin route that only composes modules imported from their `index`.
- `src/__Module__/index.ts` — the module's public API.
- `src/__Module__/components/` — the module's components.

Modules live directly in `src/` (no `modules/` wrapper) because routes live in `app/`, so `src/` only contains modules.

## Optional

- `src/__Module__/actions/` — server actions of the module.
- `src/__Module__/hooks/` — client state and effects.
- `src/__Module__/services/` — API clients used by the module (no business logic).
- `src/__Module__/constants/` — values the module's code uses.
- `src/__Module__/utils/` — pure helpers of the module.
- `src/__Module__/layout/` — internal layout pieces of the module. Route layouts go in `app/`.
- `src/shared/` — components, hooks, services and utils used by two or more modules.

## Growth rules

- Route groups `(group)/` and dynamic segments `[id]/` are added in `app/` as routes need them; route folders are lowercase.
- Multilingual app → one file per language in `content/` instead of `site.json`.
- A component used by a second module moves to `src/shared/components/`.
- Bilingual URLs → a `[locale]/` segment at the top of `app/`; route segments follow `decisions.urlLanguage`.

## Questions

- Language of URLs, if the preset question was not answered yet: Spanish only, English only, or bilingual (and the default locale)?

- Which modules does the app start with, and which route shows each?
- Will it use server actions, or consume an API from this project?
- Will it be multilingual?
