"""
Random Seed List - six seeds with per-seed modes.

Pure CPU / Python standard library: no torch, no CUDA, no VRAM usage.
Works with ComfyUI 0.38.0 and any GPU (tested on GeForce GTX 1080 Ti).
"""

import random

MODES = ("random", "fixed", "none")


class RandomSeedList:
    """Generate up to six seeds as a comma-separated string.

    Each position has a seed value and a mode:
        random - generate a new 64-bit seed
        fixed  - use the current/manual seed value
        none   - do not generate/include this seed

    Output:
        SEED_LIST - comma-separated seeds in positions 1..6, omitting "none"
    """

    @classmethod
    def INPUT_TYPES(cls):
        required = {}
        for index in range(1, 7):
            required[f"seed_{index}"] = (
                "INT",
                {"default": index, "min": 0, "max": 0xFFFFFFFFFFFFFFFF, "step": 1},
            )
            required[f"mode_{index}"] = (list(MODES), {"default": "fixed"})
        return {"required": required}

    RETURN_TYPES = ("STRING",)
    FUNCTION = "generate"
    CATEGORY = "utils/seed"
    DISPLAY_NAME = "Random Seed List"

    def generate(self, **kwargs):
        seeds = []
        for index in range(1, 7):
            seed = kwargs.get(f"seed_{index}", index)
            mode = kwargs.get(f"mode_{index}", "fixed")
            try:
                seed = int(seed)
            except Exception:
                seed = index
            mode = str(mode).lower()
            if mode == "random":
                seeds.append(random.SystemRandom().getrandbits(64))
            elif mode == "fixed":
                seeds.append(seed)
            # "none": skip this seed entirely
        return (",".join(str(seed) for seed in seeds),)


NODE_CLASS_MAPPINGS = {
    "RandomSeedList": RandomSeedList,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "RandomSeedList": "Random Seed List",
}
