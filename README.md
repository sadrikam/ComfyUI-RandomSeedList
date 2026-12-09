# ComfyUI Random Seed List

Generates 1–10 random 64-bit seeds and outputs them as a comma-separated string; one position can be pinned, and a static mode makes the output constant. Pure CPU/Python, no VRAM. Compatible with ComfyUI 0.38.0 and NVIDIA GeForce GTX 1080 Ti.

**[English description](README_EN.md)** · **[Русское описание](README_RU.md)**

## Quick start

1. Copy the folder `comfyui_random_seed_list` into `ComfyUI/custom_nodes`.
2. Restart ComfyUI.
3. Use the node **Random Seed List** (`utils/seed`) or add the Subgraph `Random Seed List` from `subgraphs/Random Seed List.json`.
4. Connect the `SEED_LIST` output to a STRING-consuming node.

Example: Count 5, Generate ON, Fixed Index 3, Fixed Seed 123456 → 5 unique values with `123456` in the 3rd position. Generate OFF with Fixed Seed 42 and Count 3 → `42,42,42`.

See [README_EN.md](README_EN.md) for full details and [README_RU.md](README_RU.md) for the Russian version. MIT license.