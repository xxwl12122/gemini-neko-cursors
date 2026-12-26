"""Extract 48x48 transparent PNGs directly from built .cur/.ani presets for 3-size comparison in docs/index.html."""

import os
import struct
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_dib_from_cur_bytes(data: bytes, target_size: int = 48) -> Image.Image:
    _res, _type, count = struct.unpack_from("<HHH", data, 0)
    for i in range(count):
        wb, hb, _cc, _r, _hx, _hy, size_in_bytes, offset = struct.unpack_from("<BBBBHHII", data, 6 + i * 16)
        w = 256 if wb == 0 else wb
        h = 256 if hb == 0 else hb
        if w == target_size and h == target_size:
            dib = data[offset:offset + size_in_bytes]
            xor = dib[40:40 + w * h * 4]
            arr = np.frombuffer(xor, dtype=np.uint8).reshape((h, w, 4))
            # Flip bottom-up BGRA -> top-down RGBA
            rgba = arr[::-1, :, [2, 1, 0, 3]].copy()
            return Image.fromarray(rgba, mode="RGBA")
    raise ValueError(f"Size {target_size} not found in CUR")


def read_first_cur_from_ani(ani_path: str) -> bytes:
    with open(ani_path, "rb") as f:
        data = f.read()
    idx = data.find(b"icon")
    if idx < 0:
        raise ValueError(f"No icon chunk in {ani_path}")
    length = struct.unpack_from("<I", data, idx + 4)[0]
    return data[idx + 8:idx + 8 + length]


def export_theme(theme_name: str, out_web_subdir: str, preset_map: dict) -> None:
    out_dir = os.path.join(ROOT, "docs", out_web_subdir, "sizes")
    os.makedirs(out_dir, exist_ok=True)
    targets = [
        ("01_normal", "01_normal.cur", False),
        ("04_busy", "04_busy.ani", True),
        ("15_link", "15_link.ani", True),
    ]
    for size_label, folder in preset_map.items():
        for stem, fname, is_ani in targets:
            p = os.path.join(ROOT, folder, fname)
            if is_ani:
                cur_bytes = read_first_cur_from_ani(p)
            else:
                with open(p, "rb") as f:
                    cur_bytes = f.read()
            im = read_dib_from_cur_bytes(cur_bytes, 48)
            out_p = os.path.join(out_dir, f"{stem}_{size_label}.png")
            im.save(out_p)
            print(f"Saved {out_p}")


def main() -> None:
    export_theme("navy", "web_cursors", {
        "mini": "cursors_mini",
        "standard": "cursors",
        "large": "cursors_large",
    })
    export_theme("pink", "web_cursors_pink", {
        "mini": "cursors_pink_mini",
        "standard": "cursors_pink",
        "large": "cursors_pink_large",
    })


if __name__ == "__main__":
    main()
