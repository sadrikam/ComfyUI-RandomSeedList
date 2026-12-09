# ComfyUI Random Seed List

A small ComfyUI custom node (ComfyUI 0.38.0) plus a Subgraph that generates **1–10 random 64-bit seeds** and outputs them as a **comma-separated string**. The implementation is pure Python/CPU: no torch, no CUDA, no VRAM usage. It works on any GPU, including an NVIDIA GeForce GTX 1080 Ti.

## The node: Random Seed List

| Input | Type | Default | Description |
|---|---|---|---|
| `count` | INT | 4 | Number of seeds, from 1 to 10. |
| `generate` | BOOLEAN | true | ON: generate random seeds. OFF: static mode (the fixed seed is repeated `count` times). |
| `fixed_index` | INT | 0 | 1-based position to pin (1–10). `0` means “no pinned position”. If the value is outside `1..count`, no seed is pinned. |
| `fixed_seed` | INT | 0 | Value written to the pinned position; in static mode, the value repeated. Range: 0 to 2^64−1. |

**Output:** `SEED_LIST` (STRING) — the seeds separated by commas, without spaces, for example `123456,789012,345678`.

### Behavior

- **Generate ON:** `count` unique 64-bit seeds are generated. The position `fixed_index` (1-based) is exactly `fixed_seed`; the other positions are random and unique. The fixed value is excluded from the random pool, so the result never contains duplicates.
- **Generate OFF (static mode):** the output is `fixed_seed` repeated `count` times, e.g. `42,42,42`. The output does not change when the other inputs change, so the subgraph can be used as a constant seed list when embedded in a larger workflow.
- **Fixed Index 0 or outside `1..count`:** no position is pinned. With Generate ON, all `count` seeds are random and unique.
- `count` is clamped to the valid range 1–10 for robustness.

Examples:

- Count 5, Generate ON, Fixed Index 3, Fixed Seed 123456 → 5 values, the 3rd is `123456`, all values unique.
- Count 3, Generate OFF, Fixed Seed 42 → `42,42,42`.
- Count 10, Generate ON, Fixed Index 0 → 10 unique random seeds.

## The Subgraph

The file `subgraphs/Random Seed List.json` contains a widget-only Subgraph that wraps the node. It exposes `count`, `generate`, `fixed_index` and `fixed_seed` as widgets and outputs the `SEED_LIST` string. Add the Subgraph in ComfyUI (Subgraphs menu, or load the JSON) and connect `SEED_LIST` to any node that accepts a STRING.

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