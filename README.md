# ComfyUI Random Seed List

Manages six seeds with per-seed modes `random`, `fixed` and `none`. Initial values are 1–6; all modes default to `fixed`. Manual seed entry is supported. The output is a comma-separated string; `none` positions are omitted. Pure CPU/Python, no VRAM. Compatible with ComfyUI 0.38.0 and NVIDIA GeForce GTX 1080 Ti.

**[English description](README_EN.md)** · **[Русское описание](README_RU.md)**

## Quick start

1. Copy the folder `comfyui_random_seed_list` into `ComfyUI/custom_nodes`.
2. Restart ComfyUI.
3. Use the node **Random Seed List** (`utils/seed`) or add the Subgraph `Random Seed List` from `subgraphs/Random Seed List.json`.
4. Connect the `SEED_LIST` output to a STRING-consuming node.

The six seed fields start at `1,2,3,4,5,6`; each has a mode below it. With all modes `fixed`, the output is `1,2,3,4,5,6`. Set a mode to `random` to generate a new seed for that position, or to `none` to omit that position from the output.

Example: `seed_3 = 123456`, `mode_3 = fixed`, all other modes `random` → six values with `123456` third. `mode_2 = none` → five values without the second position.

See [README_EN.md](README_EN.md) for full details and [README_RU.md](README_RU.md) for the Russian version. MIT license.
