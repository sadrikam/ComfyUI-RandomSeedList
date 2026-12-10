# ComfyUI Random Seed List

A small ComfyUI custom node (ComfyUI 0.38.0) plus a Subgraph that manages **six seeds** with per-seed modes: `random`, `fixed`, `none`. The output is a **comma-separated string**; the implementation is pure Python/CPU: no torch, no CUDA, no VRAM usage. It works on any GPU, including an NVIDIA GeForce GTX 1080 Ti.

## The node: Random Seed List

The node has six seed fields and six mode fields. The pairs are stacked vertically: `seed_1` / `mode_1`, `seed_2` / `mode_2`, ... `seed_6` / `mode_6`.

| Field | Type | Default | Description |
|---|---|---|---|
| `seed_1` ... `seed_6` | INT | 1 ... 6 | Manual seed value for the position. Range: 0 to 2^64−1. |
| `mode_1` ... `mode_6` | COMBO | `fixed` | `random` — generate a new 64-bit seed; `fixed` — use the current/manual value; `none` — do not generate/include this seed. |

**Output:** `SEED_LIST` (STRING) — the active seeds in positions 1..6, separated by commas without spaces. `none` positions are omitted. Example: `123456,789012,345678`.

### Behavior

- Initial values: `seed_1..seed_6 = 1,2,3,4,5,6`; all modes default to `fixed`. The first run outputs `1,2,3,4,5,6`.
- `random`: the position gets a new random 64-bit seed. Random values are independent; duplicates between positions are possible.
- `fixed`: the position uses the current/manual value in `seed_i`.
- `none`: the position is not generated and is omitted from the output. If all six are `none`, the output is an empty string.
- Output order follows positions 1..6, skipping `none`.
- You can edit any `seed_i` manually; with `mode_i = fixed` the value is used as is.

Examples:

- All modes `fixed`, seeds 1..6 → `1,2,3,4,5,6`.
- `seed_3 = 123456`, `mode_3 = fixed`, others `random` → six values with `123456` in the third position; the rest are random.
- `mode_2 = none` → the output has five values, without the second position.
- All modes `none` → empty string.

## The Subgraph

The file `subgraphs/Random Seed List.json` contains a widget-only Subgraph that wraps the node. It exposes the six `seed_i` / `mode_i` pairs and outputs the `SEED_LIST` string. Add the Subgraph in ComfyUI (Subgraphs menu, or load the JSON) and connect `SEED_LIST` to any node that accepts a STRING.

## Install

1. Copy the folder `comfyui_random_seed_list` into `ComfyUI/custom_nodes` (or clone the repository into `custom_nodes`).
2. Restart ComfyUI.
3. The node **Random Seed List** appears in the `utils/seed` category. Add the Subgraph from the Subgraphs menu, or load `subgraphs/Random Seed List.json`.

The pack has no external Python dependencies and works with ComfyUI 0.38.0 and Python 3.10+.

## Compatibility and performance

- ComfyUI 0.38.0; pure CPU/Python logic; no CUDA or VRAM usage.
- Tested on an NVIDIA GeForce GTX 1080 Ti (the node itself does not use the GPU; it works with any GPU/CPU).
- Seeds are 64-bit values (0 to 2^64−1), matching ComfyUI's seed range.

## Files

| File | Purpose |
|---|---|
| `__init__.py` | Pack entry point / node registration |
| `nodes.py` | `RandomSeedList` node implementation |
| `subgraphs/Random Seed List.json` | The packaged Subgraph |
| `README_EN.md` | This English description |
| `README_RU.md` | Russian description |
| `README.md` | Bilingual landing page |
| `LICENSE` | MIT license |
| `pyproject.toml` | Package metadata for ComfyUI / GitHub |
| `.gitignore` | Ignore Python/cache files |

## License

MIT — see [LICENSE](LICENSE). The package metadata uses the `sadrikam` GitHub account; update `PublisherId` if you fork it.
