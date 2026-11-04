---
name: api-rest
preset: ts-hexagonal
description: REST API (Hono) as an input adapter of the core, with routes, handlers and validation schemas per module.
extends:
---

## When to use

- Resource-oriented endpoints, webhooks, public APIs, or a lightweight backend for a web app.
- When clients need flexible nested queries, prefer `api-graphql`.

## Required

- `src/index.ts` — server entry point; starts the app.
- `src/app.ts` — creates the Hono app and mounts every module's routes.
- `src/modules/__Module__/index.ts` — exports the module's routes.
- `src/modules/__Module__/routes.ts` — maps each endpoint to its handler.
- `src/modules/__Module__/handlers/` — one handler per endpoint (`create__Entity__`).

## Optional

- `src/modules/__Module__/schemas/` — input validation schemas, when the endpoints receive a body or query params worth validating.
- `src/modules/shared/` — middlewares, error handling and helpers used by two or more modules.
- `src/container.ts` — composition root, when the same wiring repeats (see growth rules).

## Growth rules

- Wiring starts inside each handler.
- When the same wiring repeats in 3 or more places, move it to `src/container.ts`. Ask first.

## Rules

- Handlers only validate input, call core use cases and format the response. No business rules.
- One handler per endpoint, named after the operation in camelCase.

## Questions

- Which modules does the API expose?
- Do the endpoints need input validation from the start? (adds `schemas/`)
