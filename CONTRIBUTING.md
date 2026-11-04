# Contributing

Thanks for helping. The most valuable contributions are **new presets** for other languages and stacks (Python, Go, Java, Rust, mobile…) and **new variants** for existing presets.

## Adding a preset or variant

1. Copy the template:
   ```bash
   cp -r skills/repo-blueprints/blueprints/_template skills/repo-blueprints/blueprints/<your-preset>
   ```
2. Rename `example-variant` and fill `preset.md` and `variant.md` following [`VARIANT_SPEC.md`](skills/repo-blueprints/VARIANT_SPEC.md).
3. Build `tree/` with real extensions, placeholders declared in `preset.md`, and `.gitkeep` in empty folders. Only required paths go in the tree; optional ones are described in `variant.md`.
4. Validate:
   ```bash
   python3 skills/repo-blueprints/scripts/validate_blueprints.py
   ```
5. Open a pull request explaining what kind of project the variant is for.

Tip: you can ask the assistant to *"create a variant from this repo"* and then polish the result.

## Guidelines

- A blueprint describes structure, not implementation. Keep stub files empty or with a one-line comment.
- Prefer few required paths and clear growth rules over a big tree full of empty folders.
- Variants must not contradict [`PRINCIPLES.md`](skills/repo-blueprints/PRINCIPLES.md). If you think a principle is wrong, open an issue first.
- Write `variant.md` so someone who has never seen your project understands when to use it.

## Changing the skill itself

Changes to `SKILL.md`, `PRINCIPLES.md` or `VARIANT_SPEC.md` affect every preset. Open an issue to discuss them before sending a pull request, and update the validator if the spec changes.

## Commit messages

Use [Conventional Commits](https://www.conventionalcommits.org/): `feat(<preset>): add <variant> variant`, `fix: …`, `docs: …`.
