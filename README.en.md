<div align="center">

[简体中文](README.md) | **English**

# ✨ Gemini Neko Cursors

**Starlight Catgirl Windows 11 / 10 Complete 17-State 4K HiDPI Cursor Pack**

*14 Static `.cur` + 4 Animated `.ani` (Incl. Optional Breathing Arrow) · 32–128px HiDPI*

[![Live Playground](https://img.shields.io/badge/🎮%20Live%20Playground-Try%20Online-ff7eb6?style=flat-square)](https://xxwl12122.github.io/gemini-neko-cursors/)
![Windows 11](https://img.shields.io/badge/Windows-11%20%2F%2010-0078D4?style=flat-square&logo=windows)
![4K HiDPI](https://img.shields.io/badge/HiDPI-32~128px%204K-E5B969?style=flat-square)
![Presets](https://img.shields.io/badge/Size%20Presets-Mini%20%7C%20Standard%20%7C%20Large-C894FF?style=flat-square)
![CI](https://github.com/xxwl12122/gemini-neko-cursors/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-44CC88?style=flat-square)

**[🚀 Launch Live Playground (try all 18 cursors right in your browser)](https://xxwl12122.github.io/gemini-neko-cursors/)**

<br/>

![Gemini Neko Cursors 17-Cursor Overview](docs/preview_sheet.png)

</div>

---

## 🌟 Highlights

- **🎮 Interactive Live Playground**: Test every cursor directly on [GitHub Pages](https://xxwl12122.github.io/gemini-neko-cursors/) with an interactive code box, glowing doodle canvas, hover buttons, resize cells, and live `.ani` frame cycling.
- **🖥️ 4K HiDPI Multi-Resolution**: Static `.cur` files embed **`32 / 48 / 64 / 96 / 128px`** uncompressed 32-bit BGRA DIB bitmaps; animated `.ani` files embed **`32 / 48 / 64 / 96px`**.
- **📏 3 Size Presets Included**: Choose between **Mini (`0.68`, `cursors_mini/`)**, **Standard (`0.78`, `cursors/`, recommended)**, and **Large (`0.95`, `cursors_large/`)**.
- **✨ Optional Breathing Normal Arrow**: `01_normal_breathe.ani` uses a custom RIFF `rate` chunk—calm and steady at rest, with a gentle starlight shimmer every ~2.8 seconds.
- **🛡️ Safe Atomic Install & Auto Backup**:
  - Pre-validates all 17 source files before modifying any registry keys.
  - Automatically backs up your previous cursor scheme to `%LOCALAPPDATA%\GeminiChanCursors\backup_previous_cursors.json` so restoring won't wipe your custom cursors.
  - PowerShell scripts are saved with **UTF-8 BOM** for clean Windows PowerShell 5.1 compatibility, and both PowerShell and INF register the unified scheme name **`Gemini Neko Cursors`**.
- **Full 17-State Windows 11 Set**: Includes Windows 10/11 extended **`Pin` (Location Select)** and **`Person` (Person Select)** cursors. All **54 files** pass automated Windows API verification (`LoadCursorFromFileW` + `GetIconInfo`) in GitHub Actions CI.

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

Five cursors (**Unavailable, Help Select, Link Select, Busy/Wait, Text Select**) were carefully refined for crisp 32px legibility and character charm:

<div align="center">

![Before vs After Comparison](docs/comparison_before_after.png)

</div>

---

## 🚀 Quick Install

### Option 1: Double-Click Installer (Recommended, No Admin Needed)

1. Download and **fully extract** `Gemini-Neko-Cursors-v1.1.2.zip` from [**Releases**](https://github.com/xxwl12122/gemini-neko-cursors/releases/latest) (verified via `SHA256SUMS.txt`).
2. Double-click **`Install.bat`** and pick your preferred size (`Mini` / `Standard` / `Large`) and arrow style (`Static` / `Breathing Animated`).
3. Changes apply **immediately** via `SystemParametersInfoW`—no reboot required.

> 🔒 **SmartScreen note**: Windows may show a SmartScreen warning the first time you run a downloaded `.bat` file. Click **More info → Run anyway**. Every script is open-source and verifiable via `SHA256SUMS.txt`.

### Option 2: PowerShell CLI

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

# Interactive wizard
.\Install_Gemini_Cursors.ps1

# Silent install example (Standard + Breathing Normal Arrow)
.\Install_Gemini_Cursors.ps1 -Size Standard -AnimatedNormal -NoPrompt
```

### Option 3: Classic INF Install

Right-click [`Install.inf`](./Install.inf) → **Install** (admin required to write `C:\Windows\Cursors\GeminiChan`), then select **`Gemini Neko Cursors`** in `Control Panel → Mouse → Pointers`.

### ↩️ Restore Previous Scheme / Clean Uninstall

Double-click **`Restore_Default.bat`**, or run:

```powershell
# Restores your backed-up previous scheme if present
.\Restore_Default_Cursors.ps1

# Force reset to built-in Windows Default cursors
.\Restore_Default_Cursors.ps1 -ForceWindowsDefault -NoPrompt

# Clean uninstall (restore previous + delete local files & registry scheme)
.\Restore_Default_Cursors.ps1 -CleanUninstall -NoPrompt
```

---

## 🛠️ Customize & Rebuild

```powershell
pip install -r build/requirements.txt   # Also requires Google Chrome for SVG rendering
python build/generate_cursors.py --preset all
python build/verify_cursors.py
python build/make_gifs.py
```

---

## 📄 License

Released under the [MIT License](./LICENSE).
