"""Extract clean transparent RGBA assets:
1. Four chibi Gemini-chan stickers from the 2x2 generated sprite sheet
2. Official fluffy cat tail from Row 4 of the uploaded reference sheet
Uses exterior flood-fill + anti-aliased edge decontamination so white highlights
inside dark outlines are completely preserved.
"""

import os
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF_SHEET = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GEMINI_REF_SHEET", "")
ASSETS_DIR = os.path.join(ROOT, "build", "assets")
CHIBI_RAW = os.path.join(ASSETS_DIR, "chibi_sheet_raw.png")


def remove_outer_white_bg(rgb: np.ndarray, bg_thresh: float = 242.0, soft_band: float = 28.0) -> np.ndarray:
    """Remove exterior white background via border flood-fill with soft anti-aliased edges."""
    h, w, _ = rgb.shape
    f = rgb.astype(np.float32)

    # Whiteness metric: distance from pure white (0 = pure white)
    dist = np.sqrt(np.mean((255.0 - f) ** 2, axis=2))
    is_bg_candidate = (f.min(axis=2) >= bg_thresh) | (dist <= 16.0)

    # Flood-fill from all border pixels using 4-connectivity (stops at closed outlines!)
    labeled, _ = ndimage.label(is_bg_candidate, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]))
    border_labels = set()
    border_labels.update(np.unique(labeled[0, :]))
    border_labels.update(np.unique(labeled[-1, :]))
    border_labels.update(np.unique(labeled[:, 0]))
    border_labels.update(np.unique(labeled[:, -1]))
    border_labels.discard(0)

    bg_mask = np.isin(labeled, list(border_labels))

    # Build smooth alpha around the exterior boundary only (2px transition zone)
    dist_from_bg = ndimage.distance_transform_edt(~bg_mask)
    edge_zone = (~bg_mask) & (dist_from_bg <= 2.2)

    alpha = np.where(bg_mask, 0.0, 1.0).astype(np.float32)
    # Softly feather very bright near-white fringe pixels right against the exterior
    fringe_alpha = np.clip((dist - 10.0) / soft_band, 0.0, 1.0)
    alpha = np.where(edge_zone & (f.min(axis=2) > 205), np.minimum(alpha, fringe_alpha), alpha)

    # Slight RGB decontamination for semi-transparent edge pixels blended with white
    out_rgb = f.copy()
    semi = (alpha > 0.02) & (alpha < 0.98)
    for c in range(3):
        dec = (f[:, :, c] - (1.0 - alpha) * 255.0) / np.maximum(alpha, 0.08)
        out_rgb[:, :, c] = np.where(semi, np.clip(dec, 0, 255), out_rgb[:, :, c])

    rgba = np.zeros((h, w, 4), dtype=np.uint8)
    rgba[:, :, :3] = np.clip(out_rgb, 0, 255).astype(np.uint8)
    rgba[:, :, 3] = np.clip(alpha * 255.0, 0, 255).astype(np.uint8)
    return rgba


def keep_largest_component(rgba: np.ndarray) -> np.ndarray:
    """Keep only the main subject (and closely attached parts) to drop stray specks."""
    opaque = rgba[:, :, 3] > 20
    # Slight dilation so small hair strands/floating ear tufts stay connected
    dilated = ndimage.binary_dilation(opaque, iterations=3)
    labeled, num = ndimage.label(dilated)
    if num <= 1:
        return rgba
    counts = np.bincount(labeled.ravel())
    counts[0] = 0
    max_c = counts.max()
    # Keep components >= 4% of the largest (preserves accessories while dropping dust)
    keep_labels = np.where(counts >= max_c * 0.04)[0]
    keep_mask = np.isin(labeled, keep_labels)
    out = rgba.copy()
    out[~keep_mask, 3] = 0
    return out


def trim_and_pad_square(rgba: np.ndarray, pad_ratio: float = 0.06, out_size: int = 256) -> Image.Image:
    """Trim transparent margins, center in a square canvas, and resize cleanly."""
    ys, xs = np.where(rgba[:, :, 3] > 10)
    if len(xs) == 0:
        return Image.new("RGBA", (out_size, out_size), (0, 0, 0, 0))
    x0, x1 = xs.min(), xs.max() + 1
    y0, y1 = ys.min(), ys.max() + 1
    crop = rgba[y0:y1, x0:x1]
    ch, cw, _ = crop.shape
    side = int(max(cw, ch) * (1.0 + 2.0 * pad_ratio))
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    crop_im = Image.fromarray(crop, mode="RGBA")
    canvas.paste(crop_im, ((side - cw) // 2, (side - ch) // 2), crop_im)
    return canvas.resize((out_size, out_size), Image.Resampling.LANCZOS)


def add_sticker_rim(im: Image.Image, rim_color=(255, 255, 255), rim_alpha=235, radius=3) -> Image.Image:
    """Add a subtle smooth sticker rim around the chibi silhouette for universal visibility."""
    arr = np.array(im, dtype=np.float32)
    alpha = arr[:, :, 3] / 255.0
    # Soft outer dilation via distance transform
    dist = ndimage.distance_transform_edt(alpha < 0.35)
    rim = np.clip(1.0 - (dist - (radius - 0.8)) / 1.4, 0.0, 1.0)
    rim_a = rim * (rim_alpha / 255.0)

    # Composite original OVER rim
    out_a = alpha + rim_a * (1.0 - alpha)
    out = np.zeros_like(arr)
    for c in range(3):
        fg = arr[:, :, c] * alpha
        bg = rim_color[c] * rim_a * (1.0 - alpha)
        out[:, :, c] = np.where(out_a > 1e-4, (fg + bg) / np.maximum(out_a, 1e-4), 0.0)
    out[:, :, 3] = out_a * 255.0
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), mode="RGBA")


def extract_cat_tail() -> None:
    ref = Image.open(REF_SHEET).convert("RGB")
    arr = np.array(ref)
    # Row 4 cat tail located at X=[619, 814], Y=[720, 920]
    crop = arr[730:910, 600:830]
    rgba = remove_outer_white_bg(crop, bg_thresh=240.0, soft_band=30.0)
    rgba = keep_largest_component(rgba)
    im = trim_and_pad_square(rgba, pad_ratio=0.05, out_size=256)
    im = add_sticker_rim(im, rim_color=(250, 246, 255), rim_alpha=210, radius=3)
    out_path = os.path.join(ASSETS_DIR, "cat_tail.png")
    im.save(out_path)
    print(f"Saved {out_path}")


def extract_chibis() -> None:
    if not os.path.exists(CHIBI_RAW):
        print(f"ERROR: Missing {CHIBI_RAW}")
        sys.exit(1)

    sheet = Image.open(CHIBI_RAW).convert("RGB")
    w, h = sheet.size
    arr = np.array(sheet)
    print(f"Chibi sheet size: {w}x{h}")

    mx, my = w // 2, h // 2
    quads = {
        "chibi_wink.png": arr[0:my, 0:mx],
        "chibi_happy.png": arr[0:my, mx:w],
        "chibi_no.png": arr[my:h, 0:mx],
        "chibi_curious.png": arr[my:h, mx:w],
    }

    for name, q in quads.items():
        rgba = remove_outer_white_bg(q, bg_thresh=238.0, soft_band=32.0)
        rgba = keep_largest_component(rgba)
        im = trim_and_pad_square(rgba, pad_ratio=0.05, out_size=256)
        im = add_sticker_rim(im, rim_color=(255, 255, 255), rim_alpha=225, radius=4)
        out_path = os.path.join(ASSETS_DIR, name)
        im.save(out_path)
        print(f"Saved {out_path}")

    # Create a quick verification montage over dark + light checkerboard
    cols = ["chibi_wink.png", "chibi_happy.png", "chibi_no.png", "chibi_curious.png", "cat_tail.png"]
    cell = 160
    montage = Image.new("RGBA", (cell * len(cols), cell * 2), (24, 22, 43, 255))
    light_strip = Image.new("RGBA", (cell * len(cols), cell), (246, 245, 252, 255))
    montage.paste(light_strip, (0, cell))
    for i, name in enumerate(cols):
        p = os.path.join(ASSETS_DIR, name)
        if not os.path.exists(p):
            continue
        im = Image.open(p).convert("RGBA").resize((cell - 16, cell - 16), Image.Resampling.LANCZOS)
        montage.paste(im, (i * cell + 8, 8), im)
        montage.paste(im, (i * cell + 8, cell + 8), im)
    montage_path = os.path.join(ASSETS_DIR, "assets_check.png")
    montage.convert("RGB").save(montage_path)
    print(f"Saved {montage_path}")


if __name__ == "__main__":
    extract_cat_tail()
    if os.path.exists(CHIBI_RAW):
        extract_chibis()
    else:
        print("Skipped chibis (chibi_sheet_raw.png not ready yet).")
