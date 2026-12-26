<div align="center">

[简体中文](README.md) | **English**

# ✨ Gemini Neko Cursors

**Starlight Catgirl Windows 11 / 10 Complete 17-State Dual-Theme 4K HiDPI Cursor Pack**

*Starlight Navy & Sakura Pink-White · 108 Verified Files · 32–128px HiDPI*

<br/>

[![Live Playground](https://img.shields.io/badge/🎮_Live_Playground-Try_Online-ff7eb6?style=for-the-badge)](https://xxwl12122.github.io/gemini-neko-cursors/)&nbsp;&nbsp;[![Download v1.2.1](https://img.shields.io/badge/⬇_Download_v1.2.1_ZIP-7C69EF?style=for-the-badge)](https://github.com/xxwl12122/gemini-neko-cursors/releases/latest)

<br/>

![Windows 11](https://img.shields.io/badge/Windows-11%20%2F%2010-0078D4?style=flat-square&logo=windows)
![4K HiDPI](https://img.shields.io/badge/HiDPI-32~128px%204K-E5B969?style=flat-square)
![Themes](https://img.shields.io/badge/Themes-Navy%20%26%20Sakura%20Pink-FF9EC7?style=flat-square)
![Verified](https://img.shields.io/badge/Verified%20Files-108%20%282%20Themes%20×%203%20Sizes%29-C894FF?style=flat-square)
![CI](https://github.com/xxwl12122/gemini-neko-cursors/actions/workflows/ci.yml/badge.svg)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC_BY--NC--SA_4.0-555555?style=flat-square)](./LICENSE)

<br/>

<!-- AI-CHAN-FAMILY-BANNER-START -->
### 🌟 AI-Chan 18-Pack Cursor Collection (15 Characters + 3 Special Skins)
> Part of the **18-pack AI-Chan 4K cursor collection (1,944 verified cursors)** · Browse the other 17 packs in the collection table below or on [GitHub Profile](https://github.com/xxwl12122)

![AI-Chan 18-Pack Cursor Collection](docs/family.png)
<!-- AI-CHAN-FAMILY-BANNER-END -->

<br/>

### 🌌 Starlight Navy (Default)
![Starlight Navy 17-Cursor Overview](docs/preview_sheet.png)

### 🌸 Sakura Pink-White (New Theme)
![Sakura Pink-White 17-Cursor Overview](docs/preview_sheet_pink.png)

</div>

---

## 🌟 Highlights

- **🎨 Two Hand-Crafted Color Themes**:
  - **Starlight Navy (`cursors/`)**: Deep indigo navy + champagne gold + iridescent 4-point star + blue-lavender cat ears & tail.
  - **Sakura Pink-White (`cursors_pink/`)**: Pearl white to sakura pink + rose-champagne gold + crisp plum-rose outline + fluffy pink tail.
- **🎮 Upgraded Live Playground**: Try every cursor in your browser on [GitHub Pages](https://xxwl12122.github.io/gemini-neko-cursors/) with **Dark/Light background toggle**, **Navy/Pink theme switcher**, **side-by-side 3-size comparison**, **doodle canvas**, and **one-click Copy CSS `cursor` code** on every card.
- **🖥️ 4K HiDPI Multi-Resolution**: Static `.cur` files embed **`32 / 48 / 64 / 96 / 128px`** uncompressed 32-bit BGRA DIB bitmaps; animated `.ani` files embed **`32 / 48 / 64 / 96px`**.
- **📏 3 Size Presets × 2 Themes (108 Verified Files)**: **Mini (`0.68`)**, **Standard (`0.78`, recommended)**, and **Large (`0.95`)** for both palettes—all validated via GitHub Actions CI + native Windows `LoadCursorFromFileW` / `GetIconInfo`.
- **✨ Optional Breathing Arrow**: `01_normal_breathe.ani` uses a custom RIFF `rate` chunk—calm at rest with a subtle starlight shimmer every ~2.8 seconds.
- **🛡️ Safe Atomic Install & Auto Backup**: Pre-validates all 17 files before touching the registry, backs up your previous cursor scheme automatically, and supports clean uninstallation via `Restore_Default.bat`.

---

## 🎬 Animated Cursors (`.ani`)

<div align="center">

| Breathing Arrow (`01_normal_breathe.ani`) | Working in BG (`03_working.ani`) | Busy / Wait (`04_busy.ani`) | Link Select (`15_link.ani`) |
| :---: | :---: | :---: | :---: |
| <img src="docs/demo_normal_breathe.gif" width="136" alt="Breathing normal cursor"/> | <img src="docs/demo_working.gif" width="136" alt="Working animated cursor"/> | <img src="docs/demo_busy.gif" width="136" alt="Busy animated cursor"/> | <img src="docs/demo_link.gif" width="136" alt="Link animated cursor"/> |
| 8 frames (custom `rate`)<br/>Gentle starlight shimmer | 12 frames / 15 fps<br/>Spinning star + wagging tail | 16 frames / 15 fps<br/>Vivid heterochromia + wink & ear twitch | 10 frames / 12 fps<br/>Wagging tail + star ribbon bow |

</div>

---

## 🎨 Refinement Comparison

![Before vs After Comparison](docs/comparison_before_after.png)

---

## 🚀 Quick Install

### Option 1: Double-Click Installer (Recommended, No Admin Needed)

1. Download and **fully extract** `Gemini-Neko-Cursors-v1.2.1.zip` from [**Releases**](https://github.com/xxwl12122/gemini-neko-cursors/releases/latest) (verified via `SHA256SUMS.txt`).
2. Double-click **`Install.bat`** and choose your **Theme** (`Navy` / `Pink`), **Size** (`Mini` / `Standard` / `Large`), and **Arrow Mode** (`Static` / `Breathing Animated`).
3. Applies **immediately** via `SystemParametersInfoW`—no reboot required.

> 🔒 **SmartScreen note**: Windows may show a SmartScreen warning the first time you run a downloaded `.bat` file. Click **More info → Run anyway**. Scripts are pure ASCII `.bat` + UTF-8 BOM `.ps1`, fully open-source and verifiable via `SHA256SUMS.txt`.

### Option 2: PowerShell CLI

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

# Interactive wizard
.\Install_Gemini_Cursors.ps1

# Silent install example: Sakura Pink-White + Standard + Breathing Arrow
.\Install_Gemini_Cursors.ps1 -Theme Pink -Size Standard -AnimatedNormal -NoPrompt
```

### Option 3: Classic INF Install (Starlight Navy Standard)

Right-click [`Install.inf`](./Install.inf) → **Install**, then choose **`Gemini Neko Cursors`** in `Control Panel → Mouse → Pointers`.

### ↩️ Restore Previous Scheme / Clean Uninstall

Double-click **`Restore_Default.bat`** (`[1] Restore previous`, `[2] Windows default`, `[3] Clean uninstall`), or run:

```powershell
.\Restore_Default_Cursors.ps1 -CleanUninstall -NoPrompt
```

---

## 🛠️ Rebuild & Verify

```powershell
pip install -r build/requirements.txt   # Requires Chrome or Edge
python build/generate_cursors.py --preset all
python build/export_size_demos.py
python build/make_preview.py --theme pink
python build/verify_cursors.py          # Verifies all 108 files via Windows API
```

---

## 📄 Attribution, Credits & License (CC BY-NC-SA 4.0)

This project is a **non-commercial derivative work**. Credits and source references:

- **Original Character Design & Artwork**: [ZipZipPipe (胖次狐)](https://space.bilibili.com/4168597)
- **Horizontal Reference Sheet ("Gemini-chan · Starlight Catgirl")**: [lmy414/ai-chan-sheets](https://github.com/lmy414/ai-chan-sheets) (licensed under **CC BY-NC-SA 4.0**)

In compliance with the reference sheet license, this repository (all `.cur` / `.ani` cursors, scripts, web playground, previews, and docs) is licensed under **[CC BY-NC-SA 4.0 (Attribution-NonCommercial-ShareAlike 4.0 International)](./LICENSE)**:

- **Non-commercial use only**;
- **Attribution required** (credit ZipZipPipe / 胖次狐, `lmy414/ai-chan-sheets`, and this repository);
- **ShareAlike** — distribute derivatives under the same CC BY-NC-SA 4.0 license.

All rights to the original character design remain with the original creator(s). If any rights holder has concerns, please open an [Issue](https://github.com/xxwl12122/gemini-neko-cursors/issues) and we will promptly update or remove the content.

<!-- AI-CHAN-COLLECTION-START -->
---

## 🌟 AI-Chan Cursor Collection (18 Packs · 15 Characters + 3 Skins)

> All 18 packs include **all 17 Windows 11/10 cursor states**, **2 themes × 3 sizes (108 verified 4K `.cur`/`.ani` files each — 1,944 total)**, and **interactive GitHub Pages playgrounds**. Original character artists and license statuses are credited individually; see each repo's `LICENSE` for exact scope.

| Character / Skin & Motif | Themes | Original Artist | GitHub | Playground | Release |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **🐱 Gemini-chan · Starlight Catgirl** ⭐ Current Repo | Starlight Navy / Sakura Pink | ZipZipPipe | [GitHub](https://github.com/xxwl12122/gemini-neko-cursors) | [Try Online](https://xxwl12122.github.io/gemini-neko-cursors/) | [Latest ZIP](https://github.com/xxwl12122/gemini-neko-cursors/releases/latest) |
| 🐳 DeepSeek-chan · Whale Maid | Deep Ocean / Seafoam Pearl | ZipZipPipe | [GitHub](https://github.com/xxwl12122/deepseek-whale-cursors) | [Try Online](https://xxwl12122.github.io/deepseek-whale-cursors/) | [Latest ZIP](https://github.com/xxwl12122/deepseek-whale-cursors/releases/latest) |
| 🦇 Grok-chan · Gothic Vampire | Gothic Gold / Crimson Moon | ZipZipPipe | [GitHub](https://github.com/xxwl12122/grok-xai-cursors) | [Try Online](https://xxwl12122.github.io/grok-xai-cursors/) | [Latest ZIP](https://github.com/xxwl12122/grok-xai-cursors/releases/latest) |
| 🐉 GPT-chan · White Dragon | Sacred Pearl / Royal Amethyst | ZipZipPipe | [GitHub](https://github.com/xxwl12122/gpt-dragon-cursors) | [Try Online](https://xxwl12122.github.io/gpt-dragon-cursors/) | [Latest ZIP](https://github.com/xxwl12122/gpt-dragon-cursors/releases/latest) |
| 🌼 Claude-chan · Amber Chrysanthemum | Amber / Cream Parchment | ZipZipPipe | [GitHub](https://github.com/xxwl12122/claude-sunburst-cursors) | [Try Online](https://xxwl12122.github.io/claude-sunburst-cursors/) | [Latest ZIP](https://github.com/xxwl12122/claude-sunburst-cursors/releases/latest) |
| 🪭 Qwen-chan · Folding Fan | Indigo Fan / Porcelain Moon | ZipZipPipe | [GitHub](https://github.com/xxwl12122/qwen-fan-cursors) | [Try Online](https://xxwl12122.github.io/qwen-fan-cursors/) | [Latest ZIP](https://github.com/xxwl12122/qwen-fan-cursors/releases/latest) |
| 🐰 MiMo-chan · Bunny Maid | Energetic Orange / Cream Bow | @Immyxxr | [GitHub](https://github.com/xxwl12122/mimo-bunny-cursors) | [Try Online](https://xxwl12122.github.io/mimo-bunny-cursors/) | [Latest ZIP](https://github.com/xxwl12122/mimo-bunny-cursors/releases/latest) |
| 🫧 Seed-chan · Doubao Ring | Sky Cyan / Neon Violet | ZipZipPipe | [GitHub](https://github.com/xxwl12122/seed-doubao-cursors) | [Try Online](https://xxwl12122.github.io/seed-doubao-cursors/) | [Latest ZIP](https://github.com/xxwl12122/seed-doubao-cursors/releases/latest) |
| 🌙 Kimi-chan · Crescent Prism | Midnight Prism / Lunar Silver | ZipZipPipe | [GitHub](https://github.com/xxwl12122/kimi-moonshot-cursors) | [Try Online](https://xxwl12122.github.io/kimi-moonshot-cursors/) | [Latest ZIP](https://github.com/xxwl12122/kimi-moonshot-cursors/releases/latest) |
| 🦊 GLM-chan · Fennec Fox | Obsidian Fox / Ivory Frost | ZipZipPipe | [GitHub](https://github.com/xxwl12122/glm-fox-cursors) | [Try Online](https://xxwl12122.github.io/glm-fox-cursors/) | [Latest ZIP](https://github.com/xxwl12122/glm-fox-cursors/releases/latest) |
| 〰️ MiniMax-chan · Soundwave Director | Coral Wave / Cyber Tech | @甶丶 | [GitHub](https://github.com/xxwl12122/minimax-wave-cursors) | [Try Online](https://xxwl12122.github.io/minimax-wave-cursors/) | [Latest ZIP](https://github.com/xxwl12122/minimax-wave-cursors/releases/latest) |
| 🦉 Muse-chan · Snowy Owl | Snowy Cream / Nocturne Lantern | unknown | [GitHub](https://github.com/xxwl12122/muse-owl-cursors) | [Try Online](https://xxwl12122.github.io/muse-owl-cursors/) | [Latest ZIP](https://github.com/xxwl12122/muse-owl-cursors/releases/latest) |
| 🧊 ERNIE-chan · Azure Cube | Azure Cube / Ivory Ribbon | ZipZipPipe | [GitHub](https://github.com/xxwl12122/ernie-cube-cursors) | [Try Online](https://xxwl12122.github.io/ernie-cube-cursors/) | [Latest ZIP](https://github.com/xxwl12122/ernie-cube-cursors/releases/latest) |
| 🐱 LongCat-chan · Neon Neko | Citron Volt / Neon Tech | @甶丶 | [GitHub](https://github.com/xxwl12122/longcat-neko-cursors) | [Try Online](https://xxwl12122.github.io/longcat-neko-cursors/) | [Latest ZIP](https://github.com/xxwl12122/longcat-neko-cursors/releases/latest) |
| 🥖 Mistral-chan · Baguette Cat | Ember Baguette / Cream Royale | ZipZipPipe | [GitHub](https://github.com/xxwl12122/mistral-baguette-cursors) | [Try Online](https://xxwl12122.github.io/mistral-baguette-cursors/) | [Latest ZIP](https://github.com/xxwl12122/mistral-baguette-cursors/releases/latest) |
| ⚡ MiMo-chan · Techwear Bunny | Techwear Orange / Arctic Mecha | @甶丶 | [GitHub](https://github.com/xxwl12122/mimo-techwear-cursors) | [Try Online](https://xxwl12122.github.io/mimo-techwear-cursors/) | [Latest ZIP](https://github.com/xxwl12122/mimo-techwear-cursors/releases/latest) |
| 🐙 MiniMax-chan · Octopus Trench | Coral Octopus / Slate Press | unknown | [GitHub](https://github.com/xxwl12122/minimax-octopus-cursors) | [Try Online](https://xxwl12122.github.io/minimax-octopus-cursors/) | [Latest ZIP](https://github.com/xxwl12122/minimax-octopus-cursors/releases/latest) |
| ❄️ DeepSeek-chan · Winter Whale | Winter Navy / Snowy Fluff | unknown | [GitHub](https://github.com/xxwl12122/deepseek-winter-cursors) | [Try Online](https://xxwl12122.github.io/deepseek-winter-cursors/) | [Latest ZIP](https://github.com/xxwl12122/deepseek-winter-cursors/releases/latest) |
<!-- AI-CHAN-COLLECTION-END -->
