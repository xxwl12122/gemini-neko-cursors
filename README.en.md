<div align="center">

[简体中文](README.md) | **English**

# ✨ Gemini Neko Cursors

**Starlight Catgirl Windows 11 / 10 Complete 17-State Dual-Theme 4K HiDPI Cursor Pack**

*Starlight Navy & Sakura Pink-White · 108 Verified Files · 32–128px HiDPI*

<br/>

[![Live Playground](https://img.shields.io/badge/🎮_Live_Playground-Try_Online-ff7eb6?style=for-the-badge)](https://xxwl12122.github.io/gemini-neko-cursors/)&nbsp;&nbsp;[![Download v1.2.0](https://img.shields.io/badge/⬇_Download_v1.2.0_ZIP-7C69EF?style=for-the-badge)](https://github.com/xxwl12122/gemini-neko-cursors/releases/latest)

<br/>

![Windows 11](https://img.shields.io/badge/Windows-11%20%2F%2010-0078D4?style=flat-square&logo=windows)
![4K HiDPI](https://img.shields.io/badge/HiDPI-32~128px%204K-E5B969?style=flat-square)
![Themes](https://img.shields.io/badge/Themes-Navy%20%26%20Sakura%20Pink-FF9EC7?style=flat-square)
![Verified](https://img.shields.io/badge/Verified%20Files-108%20%282%20Themes%20×%203%20Sizes%29-C894FF?style=flat-square)
![CI](https://github.com/xxwl12122/gemini-neko-cursors/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-44CC88?style=flat-square)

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

1. Download and **fully extract** `Gemini-Neko-Cursors-v1.2.0.zip` from [**Releases**](https://github.com/xxwl12122/gemini-neko-cursors/releases/latest) (verified via `SHA256SUMS.txt`).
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

## 📄 License

Released under the [MIT License](./LICENSE).
