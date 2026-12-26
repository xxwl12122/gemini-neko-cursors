"""Create pastel sakura-pink & cream fluffy cat tail asset for the Pink-White cursor theme."""

import os
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(ROOT, "build", "assets")


def make_pink_tail() -> None:
    src = os.path.join(ASSETS_DIR, "cat_tail.png")
    im = Image.open(src).convert("RGBA")
    arr = np.array(im, dtype=np.float32)

    rgb = arr[:, :, :3] / 255.0
    a = arr[:, :, 3]

    # Luminance preserves fluffy fur shading depth cleanly
    lum = 0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]

    # Map blue-purple fur shades into creamy pearl-white -> sakura pink -> soft plum-rose shadow
    # Keep bright sticker rim pure white
    r_out = np.clip(0.84 + 0.20 * lum, 0.0, 1.0)
    g_out = np.clip(0.38 + 0.62 * (lum ** 1.15), 0.0, 1.0)
    b_out = np.clip(0.58 + 0.42 * (lum ** 1.05), 0.0, 1.0)

    # Preserve near-white pixels (the soft outer sticker rim and brightest fluff)
    is_rim = (rgb.min(axis=2) > 0.90)
    r_out = np.where(is_rim, rgb[:, :, 0], r_out)
    g_out = np.where(is_rim, rgb[:, :, 1], g_out)
    b_out = np.where(is_rim, rgb[:, :, 2], b_out)

    out = np.zeros_like(arr)
    out[:, :, 0] = r_out * 255.0
    out[:, :, 1] = g_out * 255.0
    out[:, :, 2] = b_out * 255.0
    out[:, :, 3] = a

    out_path = os.path.join(ASSETS_DIR, "cat_tail_pink.png")
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), mode="RGBA").save(out_path)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    make_pink_tail()
