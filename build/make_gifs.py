"""Generate 3 smooth looping animated GIF demos for the GitHub README."""

import glob
import os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREVIEW_DIR = os.path.join(ROOT, "build", "frames_preview")
DOCS_DIR = os.path.join(ROOT, "docs")
os.makedirs(DOCS_DIR, exist_ok=True)


def make_gif(pattern: str, out_name: str, duration_ms=67, size: int = 144, pad: int = 12) -> None:
    files = sorted(glob.glob(os.path.join(PREVIEW_DIR, pattern)))
    if not files:
        raise FileNotFoundError(f"No frames matched {pattern}")

    frames_rgb = []
    bg_color = (25, 23, 48, 255)  # #191730 dark-indigo card
    border_color = (96, 84, 158, 255)
    canvas_bg = Image.new("RGBA", (size, size), bg_color)
    draw = ImageDraw.Draw(canvas_bg)
    draw.rounded_rectangle((1, 1, size - 2, size - 2), radius=16, fill=bg_color, outline=border_color, width=2)

    inner_sz = size - pad * 2
    for fp in files:
        im = Image.open(fp).convert("RGBA")
        im_res = im.resize((inner_sz, inner_sz), Image.Resampling.LANCZOS)
        frame = canvas_bg.copy()
        frame.alpha_composite(im_res, (pad, pad))
        # Quantize with adaptive palette to keep gradients crisp
        frames_rgb.append(frame.convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT))

    out_path = os.path.join(DOCS_DIR, out_name)
    frames_rgb[0].save(
        out_path,
        save_all=True,
        append_images=frames_rgb[1:],
        duration=duration_ms,
        loop=0,
        optimize=True,
    )
    print(f"Saved {out_path} ({len(frames_rgb)} frames, {os.path.getsize(out_path)/1024:.1f} KB)")


def main() -> None:
    make_gif("01_normal_breathe_f*.png", "demo_normal_breathe.gif", duration_ms=[1500, 75, 75, 75, 75, 75, 75, 75])
    make_gif("03_working_f*.png", "demo_working.gif", duration_ms=67)
    make_gif("04_busy_f*.png", "demo_busy.gif", duration_ms=67)
    make_gif("15_link_f*.png", "demo_link.gif", duration_ms=83)


if __name__ == "__main__":
    main()
