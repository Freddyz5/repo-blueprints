---
name: core
preset: ts-hexagonal
description: Framework-agnostic business core with hexagonal layers (domain, application, infrastructure) per module.
extends:
---

## When to use

- The project has business rules worth isolating from frameworks and transport.
- Two or more apps (APIs, web, mobile, jobs) need the same rules.
- For a static site or a thin CRUD with no rules, skip `core` and use only a web or API variant.

## Required

- `src/index.ts` — re-exports each module's public API.
- `src/__Module__/index.ts` — exports `domain` and `application` only. Never `infrastructure`.
- `src/__Module__/domain/` — flat: `__Entity__`, `__Entity__Id`, `__Entity__Errors`, `__Entity__Repository` (the port).
- `src/__Module__/application/` — one file per action (`__Entity____Action__`) and an `index.ts`.
- `src/__Module__/infrastructure/` — port implementations (`__Entity____Tech__Repository`) and its own `index.ts`, imported only by the apps that assemble the system.
- `src/shared/` — base domain errors and its `index.ts`.

## Optional

- `src/__Module__/application/dtos/` — when a response is not the entity itself (`__Entity__ResponseDTO`).
- `src/__Module__/application/services/` — read-side ports for queries that do not fit the repository (CQRS), e.g. `__Entity__QueryRepository`. Ask first.
- `src/shared/domain/value-objects/` — when two or more modules share value objects (`Email`, `Uuid`, `ValueObject` base).
- `src/shared/infrastructure/persistence/` — base classes or helpers shared by repository adapters.
- `src/shared/utils/` — pure helpers used by two or more modules.

## Growth rules

- A module with 1–2 actions keeps them flat in `application/`.
- From the 3rd action, move to `application/use-cases/<Action>/` with `<Entity><Action>.ts` and `<Entity><Action>Request.ts`, and keep `application/index.ts` re-exporting them.
- A module may have no `infrastructure/` when it only coordinates other modules' ports; delete the folder instead of leaving it empty.
- If an API adapter orchestrates several use cases, create that flow as a new use case here.

## Rules

- `domain/` imports nothing outside `domain/` and `shared/domain/`.
- `application/` depends on `domain/` ports, never on `infrastructure/`.
- Use cases receive their dependencies through the constructor.

## Questions

- Which modules does the project start with, and what is the main entity of each?
- Which actions does each module start with? (3 or more → `use-cases/` layout from the start.)
- Which persistence technology do the repository adapters use? (fills `__Tech__`)
