# repo-blueprints

[![Validate blueprints](https://github.com/Freddyz5/repo-blueprints/actions/workflows/validate.yml/badge.svg)](https://github.com/Freddyz5/repo-blueprints/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

[English](README.md) · **Español**

Una skill para agentes de IA que mantiene consistente la estructura de carpetas de tus repositorios.

Si le pides a un asistente que cree dos proyectos parecidos, lo normal es que salgan dos organizaciones distintas. `repo-blueprints` lo resuelve: describes tu estructura una vez como un **blueprint** (plano), y el asistente la copia, la hace crecer con reglas explícitas y te pregunta antes de cualquier cambio estructural que las reglas no resuelvan.

Funciona con cualquier lenguaje o framework. Incluye un preset de ejemplo (TypeScript con arquitectura hexagonal) y un formato sencillo para agregar los tuyos.

---

## Qué hace

| Modo | Pídele algo como | Resultado |
|---|---|---|
| **Nuevo** | "Crea un proyecto con core, API REST y web en Next.js" | Genera las variantes elegidas y las registra en `.blueprint.json` |
| **Expandir** | "Agrega un módulo `Orders`" · "¿Dónde va este hook?" | Aplica las reglas de crecimiento; pregunta antes de lo opcional |
| **Crear variante** | "Convierte este repo en un blueprint" | Extrae el árbol, abstrae los nombres de módulos y escribe la ficha |
| **Auditar** | "Revisa la estructura de este repo" | Reporta rutas faltantes, nombres inconsistentes y problemas de capas, sin editar |

## Cómo funciona

La estructura es **screaming architecture por fuera, hexagonal por dentro**: las carpetas de primer nivel son módulos del negocio (`Users`, `Orders`) y cada módulo se divide por capas. Las carpetas que impone un framework (`app/`, `pages/`, `public/`…) mantienen la forma que exige y se mantienen delgadas.

Las reglas viven en tres niveles, de lo más general a lo más específico:

```
Principios   →  reglas universales (organizar por módulo, adaptadores delgados, crecer por umbrales…)
  Preset     →  convenciones de una familia: nombres, tests, monorepo        p. ej. ts-hexagonal
    Variante →  un tipo de proyecto: su árbol, opcionales, reglas de crecimiento   p. ej. web-next
```

Una variante es una carpeta con un `variant.md` (qué es obligatorio, qué es opcional, cuándo separar, qué preguntar) y un `tree/` con el esqueleto, usando marcadores como `__Module__` y `__Entity__`:

```
core/tree/src/__Module__/
├── index.ts
├── domain/__Entity__.ts, __Entity__Id.ts, __Entity__Repository.ts …
├── application/__Entity____Action__.ts
└── infrastructure/__Entity____Tech__Repository.ts
```

Al generar un módulo `Users` con Drizzle, eso se convierte en `src/Users/domain/User.ts`, `src/Users/infrastructure/UserDrizzleRepository.ts`, etc.

## Instalación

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

Usa `.claude/skills/` dentro de un proyecto en lugar de `~/.claude/skills/` para limitarla a ese proyecto.

### Otros agentes y apps

La skill es una carpeta con un `SKILL.md`. Copia o comprime `skills/repo-blueprints` donde tu agente cargue las skills.

## Presets incluidos

### `ts-hexagonal`

Proyectos TypeScript organizados por módulo (screaming architecture) con un core hexagonal.

| Variante | Para |
|---|---|
| `core` | Lógica de negocio independiente del framework: `domain` / `application` / `infrastructure` por módulo |
| `api-graphql` | API GraphQL con typeDefs, queries y mutations juntos por módulo |
| `api-rest` | API REST (Hono) con rutas, handlers y schemas de validación por módulo |
| `web-astro` | Sitios de contenido con páginas delgadas y textos en `content/` |
| `web-next` | Apps Next.js (App Router) con rutas en `app/` y módulos en `src/` |

Cada variante funciona sola o dentro de un monorepo (`apps/` + `packages/`).

## Agrega tus propias variantes

No necesitas hacer fork. La skill busca blueprints en tres lugares, y gana el primero que encuentre:

1. `.blueprints/` en el repositorio actual — variantes propias del proyecto.
2. `~/.repo-blueprints/` — tus variantes personales, disponibles en todos tus proyectos.
3. `skills/repo-blueprints/blueprints/` — las incluidas.

La forma más rápida es pedirlo: *"Crea una variante a partir de este repo"*. El asistente lee el árbol, reemplaza los nombres concretos de módulos por marcadores, separa lo obligatorio de lo opcional y te pide confirmar antes de guardar.

Para escribirla a mano, copia `blueprints/_template/` y sigue [`VARIANT_SPEC.md`](skills/repo-blueprints/VARIANT_SPEC.md). Luego valida:

```bash
python3 skills/repo-blueprints/scripts/validate_blueprints.py ruta/a/blueprints
```

## Estructura del repositorio

```
.claude-plugin/              manifiestos del plugin y del marketplace
skills/repo-blueprints/
├── SKILL.md                 cómo usa el asistente los blueprints (los cuatro modos)
├── PRINCIPLES.md            reglas universales
├── VARIANT_SPEC.md          formato de presets y variantes
├── blueprints/
│   ├── _template/           punto de partida para presets y variantes nuevas
│   └── ts-hexagonal/        preset de ejemplo
└── scripts/
    └── validate_blueprints.py
```

## Contribuir

Presets nuevos para otros lenguajes y stacks son bienvenidos. Revisa [CONTRIBUTING.md](CONTRIBUTING.md).

## Licencia

[MIT](LICENSE) © Freddy Tacuri
