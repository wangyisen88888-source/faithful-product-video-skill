# Contributing

Thanks for helping make product videos that do not rewrite the product.

## Most valuable contributions

- **Real failure cases**: a generated frame where a model changed product
  text, a logo, or packaging, plus which rule in `SKILL.md` would have
  caught it — or the new rule that should exist.
- **New worked examples** under `examples/` for other text-bearing products
  (book covers, signage, apparel prints, menus).
- **Prompt-template improvements** with before/after evidence.

## Ground rules

- Examples must use products you have the right to share. Do not upload
  another seller's product photos or personal data.
- Keep `SKILL.md` model-agnostic: describe the discipline, not one vendor's
  buttons.
- Helper scripts stay dependency-light (Python 3 standard library, ffmpeg).
  Add tests under `tests/` for script changes and run them before opening a
  pull request:

  ```bash
  python3 -m pytest tests/ -q
  ```

## Pull requests

Explain the failure mode your change addresses and how you verified it.
Small, single-purpose pull requests are reviewed fastest.
