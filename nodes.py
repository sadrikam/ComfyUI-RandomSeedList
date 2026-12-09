"""
Random Seed List - generates a comma-separated list of random seeds.

Pure CPU / Python standard library: no torch, no CUDA, no VRAM usage.
Works with ComfyUI 0.38.0 and any GPU (tested on GeForce GTX 1080 Ti).
"""

import random


class RandomSeedList:
    """Generate a list of random seeds as a comma-separated string.

    Inputs:
        count        - how many seeds to generate (1..10)
        generate     - False -> static mode: fixed_seed repeated count times
        fixed_index  - 1-based position to pin (0 = no pinned position)
        fixed_seed   - value written to fixed_index (and repeated in static mode)

    Output:
        SEED_LIST    - string such as "123456,789012,345678"
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "count": ("INT", {"default": 4, "min": 1, "max": 10, "step": 1}),
                "generate": ("BOOLEAN", {"default": True}),
                "fixed_index": ("INT", {"default": 0, "min": 0, "max": 10, "step": 1}),
                "fixed_seed": ("INT", {"default": 0, "min": 0, "max": 0xFFFFFFFFFFFFFFFF, "step": 1}),
            }
        }

    RETURN_TYPES = ("STRING",)
    FUNCTION = "generate"
    CATEGORY = "utils/seed"
    DISPLAY_NAME = "Random Seed List"

    def generate(self, count, generate, fixed_index, fixed_seed):
        try:
            count = int(count)
        except Exception:
            count = 4
        count = max(1, min(10, count))

        try:
            fixed_index = int(fixed_index)
        except Exception:
            fixed_index = 0
        fixed_index = max(0, min(10, fixed_index))

        try:
            fixed_seed = int(fixed_seed)
        except Exception:
            fixed_seed = 0

        if not generate:
            # Static mode: deterministic, no RNG. Useful as a constant seed list.
            seeds = [fixed_seed] * count
        else:
            rng = random.SystemRandom()
            pin = fixed_index - 1 if 1 <= fixed_index <= count else None
            # When a position is pinned, the fixed value must not appear among
            # the random values, otherwise the list would contain duplicates.
            excluded = {fixed_seed} if pin is not None else set()
            seeds = []
            used = set()
            for i in range(count):
                if i == pin:
                    seeds.append(fixed_seed)
                    used.add(fixed_seed)
                else:
                    while True:
                        value = rng.getrandbits(64)  # 0 .. 2^64-1
                        if value not in used and value not in excluded:
                            seeds.append(value)
                            used.add(value)
                            break

        return (",".join(str(s) for s in seeds),)


NODE_CLASS_MAPPINGS = {
    "RandomSeedList": RandomSeedList,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "RandomSeedList": "Random Seed List",
}
