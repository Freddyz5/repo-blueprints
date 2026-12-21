# Principles

These apply to every blueprint, in any language. A preset or variant may make them more specific, but never contradict them. When a situation is not covered by a variant, decide using these.

## Organization

1. **Organize by module, not by file type (screaming architecture).** Things that change together live together. A module is a business concept (`Users`, `Orders`), not a technical layer, so opening the source folder shows what the system is about, not which framework it uses. Inside a module, the preset may split by layer (e.g. hexagonal: `domain`, `application`, `infrastructure`).
   - **Not strictly everywhere.** Folders that a framework or tool requires by name or location (`app/` in Next.js, `pages/` in Astro, `public/`, migration folders, CI config…) keep the shape the tool imposes. What lives there stays thin and delegates to the modules.
2. **Same module, same name, everywhere.** If `Orders` exists in the core, the API and the web app, it is called `Orders` in all of them.
3. **Every module has a public entry point** (an `index`, `__init__`, `mod`, barrel, package export…). Code outside the module imports only from that entry point, never from its internals. Whatever is not exported is private; exposing it is an explicit decision.

## Naming

4. **Domain concepts and technical folders follow different casing.** The preset defines which casing each one uses, and it is applied without exceptions other than the ones the preset lists.
5. **Folders that group many files of the same kind are plural** (`handlers`, `queries`, `schemas`).
6. **Files are named after the concept plus its role** (`OrderRepository`, `order_repository`), never with generic prefixes like `Module` or `Base` unless that is the concept.
7. **Identifiers use one language, set by the preset.** Modules, folders, files, components, functions, variables, types and database names are written in that language, whatever language the user, the UI or the conversation uses. A concept named in another language is translated (*Gastos* → `Expenses`) and the mapping is stated once. Text shown to end users is content, not an identifier.

## Architecture

8. **Dependencies point inward.** Domain code depends on nothing technical. Adapters depend on the domain, never the other way around.
9. **Adapters are thin.** Routes, resolvers, handlers, controllers and pages translate input, delegate to the application layer and format output. If an adapter orchestrates several use cases, that flow is a new use case.
10. **Infrastructure is not exported by default.** Only the code that assembles the application (an app's entry point or composition root) uses it.

## Growth

11. **Start flat, split at a threshold.** A small module keeps its files flat; it gets subfolders when it crosses the threshold the variant defines (e.g. a third use case, a third repetition of the same wiring).
12. **Optional structure is created only when needed.** No empty folders "for later".
13. **`shared` receives only what two or more modules use.** If only one module uses it, it lives in that module.
14. **Ask before expanding.** Creating an optional folder, splitting a module, adding a composition root, a new shared package or switching to a monorepo is confirmed with the user first.

## Project

15. **Each app is independent.** A monorepo only wraps apps and packages; it never changes their internal structure.
16. **Tests live next to the code they test**, unless the preset says otherwise.
17. **Commands are documented where they live.** Every command a developer runs by hand during normal work is listed in the README of the app or package that defines it: how to run it, its arguments (`<required>`, `[optional]`), what it needs (e.g. an environment variable) and one line on what it does. Commands that run on their own (install and lifecycle hooks, helpers only called by other commands) are left out, unless they have a side effect the developer should know. The README is updated in the same change that adds, changes or removes a command.
