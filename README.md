# ComfyUI Random Seed List

Manages six seeds with per-seed modes `random`, `fixed` and `none`. Seed fields are text fields (initial values 1–6) so 64-bit values stay exact. After each execution the fields are updated from the output. The output is a comma-separated string; `none` positions are omitted. Pure CPU/Python, no VRAM. Compatible with ComfyUI 0.38.0 and NVIDIA GeForce GTX 1080 Ti.

**[English description](README_EN.md)** · **[Русское описание](README_RU.md)**

## Quick start

1. Copy the folder `comfyui_random_seed_list` into `ComfyUI/custom_nodes`.
2. Restart ComfyUI.
3. Use the standalone node file **`Random Seed List.json`** from the package root, or the node **Random Seed List** (`utils/seed`). You can also add the Subgraph `Random Seed List` from `subgraphs/Random Seed List.json`, but its top-level fields are proxy widgets and may not update after RUN; use the standalone node file for live field updates.
4. Connect the `SEED_LIST` output to a STRING-consuming node.

Each seed field has a mode below it. With all modes `fixed`, the output is `1,2,3,4,5,6`. Use `random` to generate a new seed for a position; the field is updated after execution. Use `none` to omit that position from the output.

Example: `seed_3 = 123456`, `mode_3 = fixed`, all other modes `random` → six values with `123456` third. `mode_2 = none` → five values without the second position.

See [README_EN.md](README_EN.md) for full details and [README_RU.md](README_RU.md) for the Russian version. MIT license.
