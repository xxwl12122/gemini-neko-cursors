"""Prepare vivid heterochromia + localized cat-ear twitch chibi variants for 04_busy.ani."""

import os
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(ROOT, "build", "assets")


def boost_eye_iris(rgba: np.ndarray, boost_left_pink: bool = True) -> np.ndarray:
    """Gently boost magenta-pink (viewer's left) and amber-gold (viewer's right) iris vibrancy
    plus crisp mini star catchlights so heterochromia pops clearly at 32px.
    """
    out = rgba.astype(np.float32).copy()
    h, w, _ = out.shape
    yy, xx = np.mgrid[0:h, 0:w]

    # Viewer's right eye: amber-gold iris (center ~153, 139)
    r_box = (xx >= 132) & (xx <= 184) & (yy >= 118) & (yy <= 166) & (out[:, :, 3] > 180)
    R, G, B = out[:, :, 0], out[:, :, 1], out[:, :, 2]
    is_gold = r_box & (R > 165) & (G > 110) & (B < 145) & ((R - B) > 45)
    # Softly expand to golden highlight/midtones
    gold_w = ndimage.gaussian_filter(is_gold.astype(np.float32), sigma=1.2)
    gold_w = np.clip(gold_w * 1.4, 0.0, 1.0) * r_box
    out[:, :, 0] = np.clip(out[:, :, 0] + gold_w * 28.0, 0, 255)
    out[:, :, 1] = np.clip(out[:, :, 1] + gold_w * 18.0, 0, 255)
    out[:, :, 2] = np.clip(out[:, :, 2] - gold_w * 26.0, 0, 255)

    # Viewer's left eye: magenta-pink iris (center ~105, 141)
    if boost_left_pink:
        l_box = (xx >= 74) & (xx <= 126) & (yy >= 118) & (yy <= 166) & (out[:, :, 3] > 180)
        is_pink = l_box & (R > 155) & (G < 145) & (B > 85) & ((R - G) > 38)
        pink_w = ndimage.gaussian_filter(is_pink.astype(np.float32), sigma=1.2)
        pink_w = np.clip(pink_w * 1.4, 0.0, 1.0) * l_box
        out[:, :, 0] = np.clip(out[:, :, 0] + pink_w * 32.0, 0, 255)
        out[:, :, 1] = np.clip(out[:, :, 1] - pink_w * 22.0, 0, 255)
        out[:, :, 2] = np.clip(out[:, :, 2] + pink_w * 18.0, 0, 255)

    # Add subtle crisp luminous catchlight dots directly via PIL overlay
    im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), mode="RGBA")
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    # Right gold eye vivid inner glint (around 153, 139)
    d.ellipse((145, 130, 154, 139), fill=(255, 252, 224, 215))
    d.ellipse((156, 143, 162, 149), fill=(255, 232, 130, 165))
    # Left pink eye vivid inner glint (around 104, 141)
    if boost_left_pink:
        d.ellipse((98, 131, 107, 140), fill=(255, 244, 252, 215))
        d.ellipse((109, 144, 115, 150), fill=(255, 150, 212, 165))

    return np.array(Image.alpha_composite(im, ov), dtype=np.uint8)


def warp_cat_ears(rgba: np.ndarray, left_deg: float = 0.0, right_deg: float = 0.0,
                  left_dy: float = 0.0, right_dy: float = 0.0) -> np.ndarray:
    """Localized smooth ear twitch using Gaussian masks strictly clamped above y=104
    so face/eyes/hairline below y=104 have strictly zero displacement.
    """
    h, w, _ = rgba.shape
    f = rgba.astype(np.float32)
    alpha = f[:, :, 3:4] / 255.0
    prem = np.concatenate([f[:, :, :3] * alpha, f[:, :, 3:4]], axis=2)

    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)

    # Smooth Gaussian falloff centered on each cat ear, zero below y=104
    y_gate = np.clip((104.0 - yy) / 26.0, 0.0, 1.0)
    y_gate = y_gate * y_gate * (3.0 - 2.0 * y_gate)  # smoothstep

    m_l = np.exp(-((xx - 64.0) ** 2 / (2.0 * 30.0 ** 2) + (yy - 42.0) ** 2 / (2.0 * 28.0 ** 2))) * y_gate
    m_r = np.exp(-((xx - 192.0) ** 2 / (2.0 * 30.0 ** 2) + (yy - 42.0) ** 2 / (2.0 * 28.0 ** 2))) * y_gate

    # Inverse-map coordinates around ear base pivot points
    src_x = xx.copy()
    src_y = yy.copy()

    if abs(left_deg) > 1e-3 or abs(left_dy) > 1e-3:
        px, py = 78.0, 82.0
        ang = np.deg2rad(left_deg) * m_l
        dx, dy = xx - px, yy - py
        ca, sa = np.cos(-ang), np.sin(-ang)
        rx = px + dx * ca - dy * sa
        ry = py + dx * sa + dy * ca - left_dy * m_l
        src_x += (rx - xx)
        src_y += (ry - yy)

    if abs(right_deg) > 1e-3 or abs(right_dy) > 1e-3:
        px, py = 178.0, 82.0
        ang = np.deg2rad(right_deg) * m_r
        dx, dy = xx - px, yy - py
        ca, sa = np.cos(-ang), np.sin(-ang)
        rx = px + dx * ca - dy * sa
        ry = py + dx * sa + dy * ca - right_dy * m_r
        src_x += (rx - xx)
        src_y += (ry - yy)

    warped = np.zeros_like(prem)
    for c in range(4):
        warped[:, :, c] = ndimage.map_coordinates(
            prem[:, :, c], [src_y, src_x], order=3, mode="constant", cval=0.0
        )

    wa = np.clip(warped[:, :, 3:4], 0.0, 255.0)
    wa_f = wa / 255.0
    rgb = np.where(wa_f > 1e-3, warped[:, :, :3] / np.maximum(wa_f, 1e-3), 0.0)
    out = np.concatenate([np.clip(rgb, 0.0, 255.0), wa], axis=2).astype(np.uint8)
    return out


def main() -> None:
    happy_raw = np.array(Image.open(os.path.join(ASSETS_DIR, "chibi_happy.png")).convert("RGBA"))
    wink_raw = np.array(Image.open(os.path.join(ASSETS_DIR, "chibi_wink.png")).convert("RGBA"))

    happy_enh = boost_eye_iris(happy_raw, boost_left_pink=True)
    wink_enh = boost_eye_iris(wink_raw, boost_left_pink=False)

    variants = {
        "busy_happy_idle.png": happy_enh,
        "busy_happy_ear_out.png": warp_cat_ears(happy_enh, left_deg=-13.0, right_deg=13.0, left_dy=5.0, right_dy=5.0),
        "busy_happy_ear_L.png": warp_cat_ears(happy_enh, left_deg=-18.0, right_deg=3.0, left_dy=7.0, right_dy=1.0),
        "busy_wink_idle.png": wink_enh,
        "busy_wink_ear_out.png": warp_cat_ears(wink_enh, left_deg=-15.0, right_deg=15.0, left_dy=6.0, right_dy=6.0),
    }

    for fname, arr in variants.items():
        out_p = os.path.join(ASSETS_DIR, fname)
        Image.fromarray(arr, mode="RGBA").save(out_p)
        print(f"Saved {out_p}")

    # Quick inspection montage (Dark top, Light bottom, + 32px preview strip)
    names = list(variants.keys())
    cell = 180
    montage = Image.new("RGBA", (cell * len(names), cell * 2 + 56), (22, 19, 42, 255))
    light_strip = Image.new("RGBA", (cell * len(names), cell), (246, 245, 252, 255))
    montage.paste(light_strip, (0, cell))
    draw = ImageDraw.Draw(montage)
    for i, name in enumerate(names):
        im = Image.fromarray(variants[name], mode="RGBA")
        im_big = im.resize((cell - 16, cell - 16), Image.Resampling.LANCZOS)
        montage.alpha_composite(im_big, (i * cell + 8, 8))
        montage.alpha_composite(im_big, (i * cell + 8, cell + 8))
        im_32 = im.resize((32, 32), Image.Resampling.LANCZOS)
        montage.alpha_composite(im_32, (i * cell + cell // 2 - 16, cell * 2 + 12))
        draw.text((i * cell + 8, cell * 2 + 2), name.replace("busy_", "").replace(".png", ""), fill=(230, 224, 255, 255))

    check_p = os.path.join(ASSETS_DIR, "busy_variants_check.png")
    montage.convert("RGB").save(check_p)
    print(f"Saved {check_p}")


if __name__ == "__main__":
    main()
