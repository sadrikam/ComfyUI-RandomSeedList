# ComfyUI Random Seed List

This pack adds a ComfyUI node and a Subgraph for managing six seeds. Every seed has a value and a mode: `random`, `fixed` or `none`. The node outputs a comma-separated string. The implementation is pure Python/CPU: no torch, no CUDA, no VRAM usage. It works with ComfyUI 0.38.0 and any GPU, including an NVIDIA GeForce GTX 1080 Ti.

## How it works

The node contains six pairs of fields stacked vertically:

- `seed_1` / `mode_1`
- `seed_2` / `mode_2`
- `seed_3` / `mode_3`
- `seed_4` / `mode_4`
- `seed_5` / `mode_5`
- `seed_6` / `mode_6`

Seed fields are text fields. This keeps 64-bit values exact. On first start the values are `1, 2, 3, 4, 5, 6`; all modes start as `fixed`.

Modes:

- `random` — generate a new 64-bit seed for this position. The seed field is updated after execution, so the next run uses the new value if the mode is changed to `fixed`.
- `fixed` — use the current value shown in the seed field. You can edit it manually.
- `none` — do not generate this position. The position is omitted from the output.

Output: `SEED_LIST` (STRING) — the active seeds in positions 1..6, separated by commas without spaces. Positions with `none` are omitted. If all six are `none`, the output is an empty string.

After each execution the frontend extension writes the values from `SEED_LIST` back into the six seed fields. That makes random fields show their new seeds and makes `fixed` use the current displayed value.

Examples:

- All modes `fixed`, seeds 1..6 → `1,2,3,4,5,6`.
- `seed_3 = 123456`, `mode_3 = fixed`, others `random` → six values, third is `123456`; the rest are random.
- `mode_2 = none` → five values, without the second position.
- All modes `none` → empty string.

## Subgraph

`subgraphs/Random Seed List.json` is a widget-only Subgraph that wraps the node. It exposes the six seed/mode pairs and outputs `SEED_LIST`. Add it from the Subgraphs menu or load the JSON, then connect `SEED_LIST` to a STRING-consuming node.

For live updates of the seed fields, use the node directly (`utils/seed`): it has the same fields and logic. The Subgraph's top-level fields are proxy widgets; the extension targets all node types, but if the subgraph still shows old values after a hard refresh, use the node directly.

## Install

1. Copy the folder `comfyui_random_seed_list` into `ComfyUI/custom_nodes` (or clone the repository into `custom_nodes`).
2. Restart ComfyUI.
3. The node **Random Seed List** appears in `utils/seed`. Add the Subgraph from the Subgraphs menu or load `subgraphs/Random Seed List.json`.

The JavaScript extension that updates the seed fields is loaded automatically from `web/extensions/`.

## Compatibility and performance

- ComfyUI 0.38.0; pure CPU/Python logic; no CUDA or VRAM usage.
- Tested on an NVIDIA GeForce GTX 1080 Ti (the node itself does not use the GPU; it works with any GPU/CPU).
- Seeds are 64-bit values (0 to 2^64−1).

## Files

| File | Purpose |
|---|---|
| `__init__.py` | Pack entry point / node registration |
| `nodes.py` | `RandomSeedList` node implementation |
| `web/extensions/random_seed_list.js` | Updates the six seed fields after execution |
| `subgraphs/Random Seed List.json` | The packaged Subgraph |
| `README_EN.md` | This English description |
| `README_RU.md` | Russian description |
| `README.md` | Bilingual landing page |
| `LICENSE` | MIT license |
| `pyproject.toml` | Package metadata for ComfyUI / GitHub |
| `.gitignore` | Ignore Python/cache files |

## License

MIT — see [LICENSE](LICENSE). The package metadata uses the `sadrikam` GitHub account; update `PublisherId` if you fork it.
