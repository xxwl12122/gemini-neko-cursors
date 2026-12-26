"""Generate a clean side-by-side Before vs After comparison sheet for the 5 refined cursors."""

import os
import shutil
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BEFORE_DIR = os.path.join(ROOT, "build", "frames_before")
AFTER_DIR = os.path.join(ROOT, "build", "frames_preview")
OUT_PNG = os.path.join(ROOT, "docs", "comparison_before_after.png")
ARTIFACT_PNG = os.environ.get("COPY_ARTIFACT_DIR", "")

ITEMS = [
    ("08_unavailable", "1. 不可用 (Unavailable)", "深蓝金边 + 猫耳禁行标，32px 锐利不糊", False),
    ("02_help", "2. 帮助选择 (Help Select)", "高对比香槟金问号 + 迷你猫耳 + 四角星点", False),
    ("15_link_f00", "3. 链接选择 (15_link.ani)", "替换头像为摇动猫尾 + 虹彩四角星缎带结", True),
    ("04_busy_f10", "4. 忙 / 加载中 (04_busy.ani)", "单眼眨眼 + 猫耳轻抖 + 提亮红金异瞳高光", True),
    ("06_text", "5. 文本选择 (Text Select)", "收窄中心棱星，写代码/选标点不挡视线", False),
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


def paste_pair(canvas: Image.Image, img_path: str, x0: int, y0: int):
    draw = ImageDraw.Draw(canvas)
    # Dark cell + Light cell + actual 32px cell
    draw.rounded_rectangle((x0, y0, x0 + 116, y0 + 116), radius=10, fill=(20, 18, 38, 255), outline=(64, 58, 108, 255), width=1)
    draw.rounded_rectangle((x0 + 124, y0, x0 + 240, y0 + 116), radius=10, fill=(246, 245, 252, 255), outline=(210, 204, 238, 255), width=1)
    draw.rounded_rectangle((x0 + 248, y0 + 28, x0 + 308, y0 + 88), radius=8, fill=(28, 25, 52, 255), outline=(92, 82, 148, 255), width=1)
    if os.path.exists(img_path):
        im = Image.open(img_path).convert("RGBA")
        im_big = im.resize((98, 98), Image.Resampling.LANCZOS)
        im_32 = im.resize((32, 32), Image.Resampling.LANCZOS)
        canvas.alpha_composite(im_big, (x0 + 9, y0 + 9))
        canvas.alpha_composite(im_big, (x0 + 133, y0 + 9))
        canvas.alpha_composite(im_32, (x0 + 262, y0 + 42))


def main():
    W = 1220
    H = 980
    canvas = Image.new("RGBA", (W, H), (16, 14, 32, 255))
    draw = ImageDraw.Draw(canvas)

    # Header bar
    for y in range(106):
        t = y / 106.0
        draw.line([(0, y), (W, y)], fill=(int(34 + t * 16), int(28 + t * 12), int(76 + t * 24), 255))
    draw.rectangle([(0, 104), (W, 108)], fill=(230, 188, 110, 255))

    f_title = load_font(32, bold=True)
    f_sub = load_font(16, bold=False)
    f_name = load_font(18, bold=True)
    f_desc = load_font(14, bold=False)
    f_col = load_font(15, bold=True)

    draw.text((34, 20), "Gemini 娘指针精修前后对比（5 项细节优化）", font=f_title, fill=(255, 246, 224, 255))
    draw.text((34, 66), "保持 VISUAL_SCALE = 0.78 与全 17 状态配色不变  |  每组从左到右：深色主题 / 浅色主题 / 32px 实际大小", font=f_sub, fill=(198, 190, 245, 255))

    # Column labels
    col_before_x = 420
    col_after_x = 876
    draw.text((col_before_x + 112, 122), "修改前 (Before)", font=f_col, fill=(195, 165, 200, 255))
    draw.text((col_after_x + 112, 122), "精修后 (After)", font=f_col, fill=(166, 244, 212, 255))

    y = 152
    row_h = 152
    for key, title, desc, is_ani in ITEMS:
        draw.rounded_rectangle((28, y, W - 28, y + row_h - 12), radius=14, fill=(28, 25, 54, 255), outline=(74, 66, 128, 255), width=2)
        draw.text((48, y + 36), title, font=f_name, fill=(255, 246, 232, 255))
        draw.text((48, y + 70), desc, font=f_desc, fill=(184, 178, 226, 255))

        # Before image fallback (04_busy_f10 -> before f00)
        b_file = "04_busy_f00.png" if key == "04_busy_f10" else f"{key}.png"
        paste_pair(canvas, os.path.join(BEFORE_DIR, b_file), col_before_x, y + 12)

        # Arrow between Before and After
        ax = col_before_x + 340
        ay = y + 70
        draw.polygon([(ax, ay - 8), (ax + 40, ay - 8), (ax + 40, ay - 18), (ax + 68, ay), (ax + 40, ay + 18), (ax + 40, ay + 8), (ax, ay + 8)], fill=(230, 188, 110, 255))

        paste_pair(canvas, os.path.join(AFTER_DIR, f"{key}.png"), col_after_x, y + 12)

        # Label subtle note neatly in left description column (no card border collision)
        if key == "04_busy_f10":
            draw.text((48, y + 100), "右侧展示 F10 眨眼关键帧（共 16 帧含猫耳轻抖）", font=load_font(12), fill=(176, 232, 212, 235))
        elif key == "15_link_f00":
            draw.text((48, y + 100), "右侧展示 F0（共 10 帧含猫尾摇摆与星芒呼吸）", font=load_font(12), fill=(176, 232, 212, 235))

        y += row_h

    draw.text((34, H - 36), "提示：12 个未提及指针（常规/精确/手写/四向调整/移动/候选/位置/个人）均原样保留。", font=f_sub, fill=(162, 156, 206, 255))

    os.makedirs(os.path.dirname(OUT_PNG), exist_ok=True)
    canvas.convert("RGB").save(OUT_PNG, quality=95)
    print(f"Saved comparison sheet: {OUT_PNG}")
    if ARTIFACT_PNG and os.path.isdir(ARTIFACT_PNG):
        dst = os.path.join(ARTIFACT_PNG, "comparison_before_after.png")
        shutil.copy2(OUT_PNG, dst)
        print(f"Copied to artifact dir: {dst}")


if __name__ == "__main__":
    main()
