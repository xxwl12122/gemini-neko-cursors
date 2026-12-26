"""Generate a rich Gemini-chan cursor showcase preview sheet (dark + light modes + ANI filmstrips)."""

import argparse
import os
import shutil
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREVIEW_DIR = os.path.join(ROOT, "build", "frames_preview")
OUT_PNG = os.path.join(ROOT, "docs", "preview_sheet.png")
ARTIFACT_PNG = os.environ.get("COPY_ARTIFACT_DIR", "")

# (base_name, cn_label, en_label, is_ani, ani_frames, hx64, hy64)
CURSORS = [
    ("01_normal", "常规选择", "Normal Select", False, [], 4, 4),
    ("02_help", "帮助选择", "Help Select", False, [], 4, 4),
    ("03_working", "后台运行", "Working in BG", True, [0, 3, 6, 9], 4, 4),
    ("04_busy", "忙 / 加载中", "Busy / Wait", True, [0, 3, 10, 13], 32, 32),
    ("05_precision", "精确选择", "Precision", False, [], 32, 32),
    ("06_text", "文本选择", "Text Select", False, [], 32, 32),
    ("07_handwriting", "手写", "Handwriting", False, [], 6, 58),
    ("08_unavailable", "不可用", "Unavailable", False, [], 32, 32),
    ("09_size_ns", "垂直调整", "Resize N-S", False, [], 32, 32),
    ("10_size_we", "水平调整", "Resize W-E", False, [], 32, 32),
    ("11_size_nwse", "沿对角线 1", "Resize NW-SE", False, [], 32, 32),
    ("12_size_nesw", "沿对角线 2", "Resize NE-SW", False, [], 32, 32),
    ("13_move", "移动", "Move", False, [], 32, 32),
    ("14_alternate", "候选选择", "Alternate", False, [], 32, 4),
    ("15_link", "链接选择", "Link Select", True, [0, 2, 5, 7], 16, 4),
    ("16_pin", "位置选择", "Location / Pin", False, [], 16, 4),
    ("17_person", "个人选择", "Person Select", False, [], 16, 4),
]


def load_font(size: int, bold: bool = False):
    candidates = [
        r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        r"C:\Windows\Fonts\segoeui.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def round_rect(draw: ImageDraw.ImageDraw, xy, r: int, fill, outline=None, width: int = 1):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)


def build_preview(theme: str = "navy") -> None:
    global PREVIEW_DIR, OUT_PNG
    if theme == "pink":
        PREVIEW_DIR = os.path.join(ROOT, "build", "frames_preview_pink")
        OUT_PNG = os.path.join(ROOT, "docs", "preview_sheet_pink.png")
    else:
        PREVIEW_DIR = os.path.join(ROOT, "build", "frames_preview")
        OUT_PNG = os.path.join(ROOT, "docs", "preview_sheet.png")

    W = 1520
    H = 1318
    canvas = Image.new("RGBA", (W, H), (34, 18, 32, 255) if theme == "pink" else (16, 14, 32, 255))
    draw = ImageDraw.Draw(canvas)

    # Subtle gradient header bar
    for y in range(118):
        t = y / 118.0
        if theme == "pink":
            r = int(84 + t * 24)
            g = int(34 + t * 14)
            b = int(66 + t * 22)
        else:
            r = int(34 + t * 18)
            g = int(28 + t * 12)
            b = int(76 + t * 24)
        draw.line([(0, y), (W, y)], fill=(r, g, b, 255))
    # Gold bottom accent line on header
    draw.rectangle([(0, 116), (W, 120)], fill=(247, 194, 162, 255) if theme == "pink" else (230, 188, 110, 255))

    f_title = load_font(36, bold=True)
    f_sub = load_font(18, bold=False)
    f_card_cn = load_font(17, bold=True)
    f_card_en = load_font(13, bold=False)
    f_badge = load_font(12, bold=True)
    f_sec = load_font(20, bold=True)

    title_str = (
        "Gemini 娘 · 粉白樱星配色 鼠标指针套装（17 全状态）"
        if theme == "pink"
        else "Gemini 娘 · 深蓝星穹配色 鼠标指针套装（17 全状态）"
    )
    sub_str = (
        "Sakura Pink-White  |  14 个静态 .cur + 4 个动态 .ani  |  32–128px 4K 超清  |  深浅双主题高对比"
        if theme == "pink"
        else "Starlight Navy  |  14 个静态 .cur + 4 个动态 .ani  |  32–128px 4K 超清  |  深浅双主题高对比"
    )
    draw.text((40, 24), title_str, font=f_title, fill=(255, 246, 250, 255))
    draw.text((40, 74), sub_str, font=f_sub, fill=(245, 206, 228, 255) if theme == "pink" else (198, 190, 245, 255))

    # 3x5 Grid of cards
    cols = 5
    card_w = 276
    card_h = 204
    gap_x = 18
    gap_y = 18
    start_x = 34
    start_y = 148

    for idx, (base, cn, en, is_ani, _, hx, hy) in enumerate(CURSORS):
        row = idx // cols
        col = idx % cols
        x0 = start_x + col * (card_w + gap_x)
        y0 = start_y + row * (card_h + gap_y)
        x1 = x0 + card_w
        y1 = y0 + card_h

        round_rect(draw, (x0, y0, x1, y1), 14, fill=(29, 26, 56, 255), outline=(78, 69, 134, 255), width=2)

        # Dark preview square (left) & Light preview square (right)
        dark_box = (x0 + 12, y0 + 12, x0 + 134, y0 + 134)
        light_box = (x0 + 142, y0 + 12, x0 + 264, y0 + 134)
        round_rect(draw, dark_box, 10, fill=(20, 18, 38, 255), outline=(58, 52, 98, 255), width=1)
        round_rect(draw, light_box, 10, fill=(246, 245, 252, 255), outline=(212, 206, 238, 255), width=1)

        img_file = f"{base}_f00.png" if is_ani else f"{base}.png"
        img_path = os.path.join(PREVIEW_DIR, img_file)
        if os.path.exists(img_path):
            im = Image.open(img_path).convert("RGBA")
            im_big = im.resize((96, 96), Image.Resampling.LANCZOS)
            canvas.alpha_composite(im_big, (dark_box[0] + 13, dark_box[1] + 13))
            canvas.alpha_composite(im_big, (light_box[0] + 13, light_box[1] + 13))

            # Draw subtle 32px actual-size thumbnail in bottom-right of light box
            im_32 = im.resize((26, 26), Image.Resampling.LANCZOS)
            canvas.alpha_composite(im_32, (light_box[2] - 28, light_box[3] - 28))

        # Labels
        draw.text((x0 + 14, y0 + 146), cn, font=f_card_cn, fill=(252, 248, 255, 255))
        draw.text((x0 + 14, y0 + 172), f"{en}  ·  ({hx},{hy})", font=f_card_en, fill=(176, 170, 218, 255))

        # Badge (.ANI vs .CUR)
        badge_text = "ANI" if is_ani else "CUR"
        badge_col = (212, 74, 152, 255) if is_ani else (82, 118, 205, 255)
        bx0, by0, bx1, by1 = x1 - 56, y0 + 146, x1 - 12, y0 + 168
        round_rect(draw, (bx0, by0, bx1, by1), 6, fill=badge_col)
        draw.text((bx0 + 10, by0 + 3), badge_text, font=f_badge, fill=(255, 255, 255, 255))

    # Info summary card occupying columns 2..4 of row 4 (clean balance alongside cards 16 & 17)
    info_x0 = start_x + 2 * (card_w + gap_x)
    info_y0 = start_y + 3 * (card_h + gap_y)
    info_x1 = start_x + 5 * card_w + 4 * gap_x
    info_y1 = info_y0 + card_h
    round_rect(draw, (info_x0, info_y0, info_x1, info_y1), 14, fill=(29, 26, 56, 255), outline=(128, 98, 196, 255), width=2)
    draw.text((info_x0 + 26, info_y0 + 22), "Windows 11 全 17 状态完整适配", font=f_sec, fill=(255, 240, 196, 255))
    draw.text((info_x0 + 26, info_y0 + 62), "• 已补齐扩展状态：16_pin.cur（位置选择）/ 17_person.cur（个人选择）", font=f_sub, fill=(224, 218, 255, 255))
    draw.text((info_x0 + 26, info_y0 + 94), "• 绘制比例：0.78（热点精准锚定，贴近 Windows 原生指针手感）", font=f_sub, fill=(205, 198, 245, 255))
    palette_line = (
        "• 配色：奶白樱粉 #FFE4F2 + 玫瑰香槟金 + 虹彩四角星 + 粉白猫耳/猫尾"
        if theme == "pink"
        else "• 配色：深蓝金边 #24224F + 香槟金 + 虹彩四角星 + 蓝紫猫耳/猫尾"
    )
    draw.text((info_x0 + 26, info_y0 + 126), palette_line, font=f_sub, fill=(205, 198, 245, 255))
    draw.text((info_x0 + 26, info_y0 + 158), "• 原设：ZipZipPipe（胖次狐） / 图集：lmy414/ai-chan-sheets · CC BY-NC-SA 4.0", font=load_font(15), fill=(192, 186, 232, 255))

    # Bottom section: Animation Filmstrips for the 3 .ani cursors
    sec_y = start_y + 4 * (card_h + gap_y) + 18
    draw.text((38, sec_y), "动态指针关键帧预览（ANI Filmstrip）", font=f_sec, fill=(255, 240, 196, 255))

    ani_items = [c for c in CURSORS if c[3]]
    strip_w = 468
    strip_h = 166
    strip_y = sec_y + 38
    for i, (base, cn, en, _, f_idxs, _, _) in enumerate(ani_items):
        sx0 = start_x + i * (strip_w + 22)
        round_rect(draw, (sx0, strip_y, sx0 + strip_w, strip_y + strip_h), 14, fill=(29, 26, 56, 255), outline=(128, 98, 196, 255), width=2)
        draw.text((sx0 + 16, strip_y + 12), f"{cn}  ({base}.ani)", font=f_card_cn, fill=(255, 232, 248, 255))
        for j, fi in enumerate(f_idxs):
            fx0 = sx0 + 16 + j * 110
            fy0 = strip_y + 46
            round_rect(draw, (fx0, fy0, fx0 + 96, fy0 + 96), 10, fill=(20, 18, 38, 255), outline=(88, 78, 138, 255), width=1)
            fp = os.path.join(PREVIEW_DIR, f"{base}_f{fi:02d}.png")
            if os.path.exists(fp):
                fim = Image.open(fp).convert("RGBA").resize((80, 80), Image.Resampling.LANCZOS)
                canvas.alpha_composite(fim, (fx0 + 8, fy0 + 12))
            draw.text((fx0 + 8, fy0 + 2), f"F{fi}", font=f_badge, fill=(215, 208, 255, 245))

    # Footer caption
    draw.text((38, H - 40), "提示：每张卡片左侧为深色主题效果，右侧为浅色主题效果；右下角为实际小尺寸缩略预览。", font=f_sub, fill=(162, 156, 206, 255))

    os.makedirs(os.path.dirname(OUT_PNG), exist_ok=True)
    canvas.convert("RGB").save(OUT_PNG, quality=95)
    print(f"Saved preview sheet: {OUT_PNG}")
    if ARTIFACT_PNG and os.path.isdir(ARTIFACT_PNG):
        dst = os.path.join(ARTIFACT_PNG, "preview_sheet.png")
        shutil.copy2(OUT_PNG, dst)
        print(f"Copied to artifact dir: {dst}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--theme", choices=["navy", "pink"], default="navy")
    args = ap.parse_args()
    build_preview(args.theme)
