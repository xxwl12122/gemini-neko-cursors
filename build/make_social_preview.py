"""Generate GitHub OpenGraph Social Preview banner (1280x640) for Gemini Neko Cursors."""

import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB_DIR = os.path.join(ROOT, "build", "frames_preview")
ASSETS_DIR = os.path.join(ROOT, "build", "assets")
OUT_PNG = os.path.join(ROOT, "docs", "social_preview.png")


def load_font(size: int, bold: bool = False):
    candidates = [
        r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\simhei.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def add_glow(base: Image.Image, cx: int, cy: int, radius: int, color: tuple):
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse((cx - radius, cy - radius, cx + radius, cy + radius), fill=color)
    layer = layer.filter(ImageFilter.GaussianBlur(radius * 0.65))
    return Image.alpha_composite(base, layer)


def main() -> None:
    W, H = 1280, 640
    canvas = Image.new("RGBA", (W, H), (18, 15, 40, 255))
    draw = ImageDraw.Draw(canvas)

    # Diagonal starlight gradient background
    for y in range(H):
        t = y / float(H)
        r = int(17 + t * 22)
        g = int(14 + t * 16)
        b = int(38 + t * 44)
        draw.line([(0, y), (W, y)], fill=(r, g, b, 255))

    # Soft cyan / lavender / sakura atmospheric glows
    canvas = add_glow(canvas, 230, 120, 240, (124, 210, 255, 48))
    canvas = add_glow(canvas, 1080, 170, 260, (247, 156, 224, 52))
    canvas = add_glow(canvas, 760, 560, 260, (166, 148, 255, 48))
    canvas = add_glow(canvas, 240, 560, 190, (240, 202, 123, 28))

    draw = ImageDraw.Draw(canvas)
    # Subtle outer champagne-gold frame
    draw.rounded_rectangle((18, 18, W - 18, H - 18), radius=24, outline=(240, 202, 123, 95), width=2)
    # Top rainbow accent bar
    for x in range(18, W - 18):
        t = (x - 18) / float(W - 36)
        if t < 0.33:
            u = t / 0.33
            col = (int(140 + u * 26), int(224 - u * 69), 255, 220)
        elif t < 0.66:
            u = (t - 0.33) / 0.33
            col = (int(166 + u * 81), int(155 + u * 8), int(255 - u * 13), 220)
        else:
            u = (t - 0.66) / 0.34
            col = (int(247 - u * 7), int(163 + u * 39), int(242 - u * 119), 220)
        draw.line([(x, 18), (x, 22)], fill=col)

    # Decorative 4-point mini stars
    def draw_star(cx, cy, r, fill):
        pts = []
        for i in range(8):
            ang = i * 3.14159265 / 4.0
            rad = r if i % 2 == 0 else r * 0.28
            import math
            pts.append((cx + rad * math.sin(ang), cy - rad * math.cos(ang)))
        draw.polygon(pts, fill=fill)

    draw_star(608, 92, 15, (255, 244, 198, 220))
    draw_star(645, 558, 12, (162, 232, 255, 210))
    draw_star(84, 540, 10, (255, 184, 230, 195))
    draw_star(1208, 72, 11, (255, 236, 178, 210))

    f_title = load_font(56, bold=True)
    f_ver = load_font(20, bold=True)
    f_sub = load_font(24, bold=False)
    f_sub2 = load_font(19, bold=False)
    f_chip = load_font(17, bold=True)
    f_url = load_font(18, bold=False)

    # Left column: Chibi mascot + Hero text
    mascot_path = os.path.join(ASSETS_DIR, "busy_happy_idle.png")
    if os.path.exists(mascot_path):
        m_im = Image.open(mascot_path).convert("RGBA").resize((132, 132), Image.Resampling.LANCZOS)
        canvas = add_glow(canvas, 134, 138, 78, (200, 148, 255, 70))
        canvas.alpha_composite(m_im, (68, 72))
        draw = ImageDraw.Draw(canvas)

    # Version pill beside mascot
    draw.rounded_rectangle((222, 108, 326, 144), radius=18, fill=(247, 163, 242, 255))
    draw.text((241, 112), "v1.2.1", font=f_ver, fill=(28, 20, 56, 255))
    draw.rounded_rectangle((340, 108, 548, 144), radius=18, fill=(38, 32, 76, 220), outline=(240, 202, 123, 180), width=1)
    draw.text((362, 112), "Windows 11 / 10", font=f_ver, fill=(255, 242, 204, 255))

    # Main Title
    draw.text((70, 224), "Gemini Neko", font=f_title, fill=(255, 250, 255, 255))
    draw.text((70, 290), "Cursors", font=f_title, fill=(242, 206, 126, 255))

    # Subtitles
    draw.text((72, 372), "四角星猫耳 · 全 17 状态 4K 鼠标指针套装", font=f_sub, fill=(224, 218, 255, 255))
    draw.text((72, 408), "Starlight Catgirl HiDPI Cursor Pack (32–128px)", font=f_sub2, fill=(176, 168, 224, 255))

    # Feature chips (2x2)
    chips = [
        ("17 全状态 · 4K 超清", (74, 466, 290, 508), (44, 38, 92, 235), (140, 224, 255, 190)),
        ("深蓝星穹 + 粉白樱星", (306, 466, 548, 508), (58, 34, 72, 235), (255, 174, 222, 190)),
        ("三套尺寸自由切换", (74, 520, 290, 562), (44, 38, 92, 235), (240, 202, 123, 190)),
        ("在线试玩 · 复制 CSS", (306, 520, 548, 562), (44, 38, 92, 235), (174, 156, 255, 190)),
    ]
    for label, box, bg, bd in chips:
        draw.rounded_rectangle(box, radius=12, fill=bg, outline=bd, width=2)
        draw.text((box[0] + 18, box[1] + 9), label, font=f_chip, fill=(250, 246, 255, 255))

    # URL footer left
    draw.text((74, 584), "github.com/xxwl12122/gemini-neko-cursors", font=f_url, fill=(196, 190, 232, 220))

    # Right column: Glass showcase card with 8 signature cursors (2 rows x 4 cols)
    card_box = (608, 108, 1212, 542)
    draw.rounded_rectangle(card_box, radius=24, fill=(26, 22, 52, 215), outline=(146, 132, 226, 120), width=2)
    draw.text((642, 132), "Deep Navy & Gold  ·  Dark / Light High Contrast", font=f_sub2, fill=(214, 206, 252, 230))

    featured = [
        ("01_normal.png", "常规", False),
        ("02_help.png", "帮助", False),
        ("03_working_f03.png", "后台", False),
        ("04_busy_f10.png", "加载", True),
        ("06_text.png", "文本", True),
        ("08_unavailable.png", "不可用", False),
        ("15_link_f00.png", "链接", False),
        ("16_pin.png", "位置", True),
    ]
    tw, th = 122, 146
    gx, gy = 18, 20
    sx, sy = 640, 178
    f_tile = load_font(15, bold=True)

    for i, (fname, lbl, is_light) in enumerate(featured):
        r, c = divmod(i, 4)
        x0 = sx + c * (tw + gx)
        y0 = sy + r * (th + gy)
        bg = (246, 244, 252, 255) if is_light else (20, 17, 40, 255)
        bd = (210, 198, 238, 255) if is_light else (86, 76, 142, 255)
        txt_col = (44, 34, 82, 255) if is_light else (228, 222, 255, 255)
        draw.rounded_rectangle((x0, y0, x0 + tw, y0 + th), radius=16, fill=bg, outline=bd, width=2)
        p = os.path.join(WEB_DIR, fname)
        if os.path.exists(p):
            cim = Image.open(p).convert("RGBA").resize((96, 96), Image.Resampling.LANCZOS)
            canvas.alpha_composite(cim, (x0 + 13, y0 + 10))
        bbox = draw.textbbox((0, 0), lbl, font=f_tile)
        lw = bbox[2] - bbox[0]
        draw.text((x0 + (tw - lw) // 2, y0 + 114), lbl, font=f_tile, fill=txt_col)

    # Bottom right pill note (centered)
    pill_box = (660, 558, 1162, 598)
    draw.rounded_rectangle(pill_box, radius=20, fill=(36, 28, 66, 220), outline=(240, 202, 123, 140), width=1)
    pill_txt = "14 Static .cur  +  4 Animated .ani  ·  CC BY-NC-SA 4.0"
    pb = draw.textbbox((0, 0), pill_txt, font=f_chip)
    pw = pb[2] - pb[0]
    draw.text((pill_box[0] + (pill_box[2] - pill_box[0] - pw) // 2, 567), pill_txt, font=f_chip, fill=(255, 244, 212, 255))

    canvas.convert("RGB").save(OUT_PNG, quality=95)
    print(f"Saved Social Preview: {OUT_PNG} ({os.path.getsize(OUT_PNG)/1024:.1f} KB)")


if __name__ == "__main__":
    main()
