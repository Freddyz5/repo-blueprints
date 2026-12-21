---
name: ts-hexagonal
description: TypeScript projects organized by module (screaming architecture) with a hexagonal core, consumed by GraphQL/REST APIs and Astro/Next web apps.
language: TypeScript
placeholders:
  - token: __Module__
    meaning: Module / business concept name
    case: PascalCase plural (Users, Orders)
  - token: __Entity__
    meaning: Main entity of the module
    case: PascalCase singular (User, Order)
  - token: __Action__
    meaning: Use case action; one file per action
    case: PascalCase verb (Create, Update, Find)
  - token: __Tech__
    meaning: Persistence technology of a repository adapter
    case: PascalCase (Drizzle, Prisma, Postgres)
  - token: __route__
    meaning: URL segment of a page, in the language chosen for URLs
    case: lowercase kebab-case (users, historial-pedidos)
---

## Naming

- **Identifiers are always in English**: modules, folders, files, components, hooks, functions, variables, types, GraphQL types and database tables/columns. A concept named in Spanish is translated: `Tableros` → `Boards`, `TarjetaGasto` → `ExpenseCard`, `useResumenMes` → `useMonthSummary`. Spanish (or any other language) appears only in text users see, which lives in `content/`.
- Modules and domain concepts in **PascalCase**: `Users`, `Create`, `UserCreate`.
- Exception: the `shared` module is always lowercase.
- Technical and layer folders in lowercase kebab-case: `domain`, `application`, `use-cases`, `value-objects`.
- Folders that group many files of the same kind are **plural**: `queries`, `mutations`, `handlers`, `schemas`, `dtos`, `use-cases`.
- Files: entity name + role, no generic prefixes. Module `Users` → `User`, `UserId`, `UserErrors`, `UserRepository`.
- Repository adapters: `<Entity><Tech>Repository` → `UserDrizzleRepository`.
- Use cases: `<Entity><Action>` + `<Entity><Action>Request` → `UserCreate`, `UserCreateRequest`.
- API operation files (resolvers, handlers) in camelCase, named after the operation: `createUser`, `getUser`.
- URL segments (route folders) in lowercase kebab-case, in the language chosen for URLs (see Questions). Never assume it: the app may be Spanish-only, English-only or bilingual.
- Comments and in-repo docs are written in the language chosen for comments (see Questions). Never assume it.

## Conventions

- Every module exposes an `index.ts` as its public API. Outside code imports only that file.
- Whatever is not exported from `index.ts` is private to the module; exposing it is an explicit decision.
- `shared` is a module like the others, sibling of the rest, meant to be used by them. Only what two or more modules use goes into it.
- Tests live next to the code: `<File>.test.ts`.
- Commands are the `scripts` of each `package.json`, run with the project's package manager, detected from the lockfile (`yarn.lock`, `bun.lock`/`bun.lockb`, `pnpm-lock.yaml`, `package-lock.json`); never assume one. Each README has a **Commands** section written as one code block, grouped by topic, with a comment per command:

  ```bash
  # Database (requires DATABASE_URL in .env)
  yarn db:generate <name>   # creates a new migration; name is required
  yarn migrate              # applies pending migrations

  # Quality
  yarn lint [--fix]         # checks the code; --fix applies automatic fixes

  # Runs on its own
  # postinstall: generates the GraphQL client (needs the API schema)
  ```

  Lifecycle hooks (`pre*`, `post*`, `prepare`) and helper scripts only called by other scripts are omitted, except for a one-line note when they have a side effect worth knowing.
- In a monorepo, the root README lists the global commands and how to run an app's command from the root; each app and package documents its own commands in its own README.
- Web apps keep two kinds of static data apart: `constants/` inside a module for values its code uses (list options, states, limits), and `content/` for the site's text (titles, descriptions, copy), with one file per language if the site is multilingual.
- Functions are written mostly as **arrow functions** assigned to `const`: components, hooks, resolvers, handlers, helpers and callbacks (`export const createUser = async (input) => { … }`). Declare them before use, since `const` is not hoisted. Exceptions, where `function` or method syntax is kept:
  - Class methods (use cases, entities, value objects, repositories keep `class` with methods like `run`): arrow properties break `super`, are recreated per instance and are harder to mock.
  - Generators (`function*`), which have no arrow form.
  - Overloaded functions, which TypeScript only allows as declarations.
- Web markup is **semantic HTML**. Not a style choice: it is required for accessibility and SEO.
  - Landmarks: `header`, `nav`, `main` (one per page), `aside`, `footer`; `section` and `article` for blocks of content. `div` and `span` only for layout or styling without meaning.
  - `button` for actions, `a href` for navigation. Never a `div` or `span` with a click handler.
  - One `h1` per page and headings in order, without skipping levels.
  - Lists in `ul`/`ol`, tabular data in `table`.
  - Every form control has a `label`; every image has an `alt` (empty only when it is decorative).

## Layout

Ask at the start whether the project is standalone or a monorepo.

- **Standalone:** each variant is its own project at the repository root.
- **Monorepo** (Turborepo or similar): apps under `apps/` (`api-graphql`, `api-rest`, `web-astro`, `web-next`) and packages under `packages/` (`core`, plus shared packages such as a database client or a generated GraphQL client). The internal structure of each variant does not change.
- A monorepo is worth it when two or more apps consume `core` or share types.

## Questions

Asked once when a project starts, for every variant of this preset. Record the answers in `.blueprint.json` under `decisions` and never assume them.

- **Language of comments and in-repo docs**: Spanish, English or other? (`decisions.commentsLanguage`)
- **Language of URLs** (only when a web variant is chosen): Spanish only, English only, or bilingual? If bilingual, which locale is the default? (`decisions.urlLanguage`, `decisions.defaultLocale`)
