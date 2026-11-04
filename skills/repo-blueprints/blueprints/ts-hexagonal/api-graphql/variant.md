---
name: api-graphql
preset: ts-hexagonal
description: GraphQL API as an input adapter of the core, with typeDefs and resolvers co-located per module.
extends:
---

## When to use

- Clients need flexible queries over related data (dashboards, mobile apps, several frontends).
- For simple resource endpoints or webhooks, prefer `api-rest`.

## Required

- `src/index.ts` — server entry point.
- `src/schema.ts` — joins the typeDefs and resolvers of every module.
- `src/modules/__Module__/index.ts` — the module's resolver map.
- `src/modules/__Module__/typeDefs.ts` — the module's types, inputs and operations.
- `src/modules/__Module__/queries/` — one file per query (`get__Entity__`).
- `src/modules/__Module__/mutations/` — one file per mutation (`create__Entity__`).

## Optional

- `src/modules/shared/` — context, auth helpers, scalars, error formatting used by two or more modules.
- `src/container.ts` — composition root, when the same wiring repeats (see growth rules).

## Growth rules

- Wiring (instantiating repositories and use cases) starts inside each resolver.
- When the same wiring repeats in 3 or more places, move it to `src/container.ts`. Ask first.
- A module with no mutations keeps no `mutations/` folder, and the same for queries.

## Rules

- Resolvers only translate arguments, call core use cases and return results. No business rules.
- The authenticated identity comes from the context, never from client input.

## Questions

- Which modules does the API expose?
- Does it share the module list with an existing `core`?
