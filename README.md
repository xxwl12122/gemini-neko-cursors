<div align="center">

**简体中文** | [English](README.en.md)

# ✨ Gemini Neko Cursors

**Gemini 娘 · 四角星猫耳 Windows 11 全 17 状态 4K 高分屏鼠标指针套装**

*Starlight Catgirl · 14 Static `.cur` + 4 Animated `.ani` (Incl. Optional Breathing Arrow) · 32–128px HiDPI*

[![Live Playground](https://img.shields.io/badge/🎮%20Live%20Playground-在线试玩-ff7eb6?style=flat-square)](https://xxwl12122.github.io/gemini-neko-cursors/)
![Windows 11](https://img.shields.io/badge/Windows-11%20%2F%2010-0078D4?style=flat-square&logo=windows)
![4K HiDPI](https://img.shields.io/badge/HiDPI-32~128px%204K-E5B969?style=flat-square)
![Presets](https://img.shields.io/badge/Size%20Presets-Mini%20%7C%20Standard%20%7C%20Large-C894FF?style=flat-square)
![CI](https://github.com/xxwl12122/gemini-neko-cursors/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-44CC88?style=flat-square)

**[🚀 点此进入在线试玩页（无需下载，网页内直接体验）](https://xxwl12122.github.io/gemini-neko-cursors/)**

<br/>

![Gemini Neko Cursors 17 全状态总览预览](docs/preview_sheet.png)

</div>

---

## 🌟 核心亮点

- **🎮 在线交互试玩页**：通过 [GitHub Pages](https://xxwl12122.github.io/gemini-neko-cursors/) 直接在网页体验全部 18 枚指针（含可涂鸦魔法笔画布、代码文本框、动态按钮与缩放区）。
- **🖥️ 4K 超清多分辨率**：静态 `.cur` 内置 **`32 / 48 / 64 / 96 / 128px`** 五档位图，动态 `.ani` 内置 **`32 / 48 / 64 / 96px`** 四档位图，4K 屏与系统指针放大功能下依旧锐利如矢量。
- **📏 三套尺寸预设自由选**：安装包内置 **迷你 `0.68`（`cursors_mini/`）**、**标准 `0.78`（`cursors/`，推荐）**、**萌系大号 `0.95`（`cursors_large/`）**，安装向导一键切换。
- **✨ 可选「轻呼吸动态主指针」**：彩蛋版 `01_normal_breathe.ani`（RIFF 自定义 `rate` 帧率块），平时稳静不晃眼，每 ~2.8 秒四角星轻轻流光一闪。
- **🛡️ 安全原子安装 + 自动备份还原**：
  - 安装前先完成全部 17 个文件预检，杜绝缺文件留半套状态；
  - 首次安装自动将你原有的鼠标指针方案备份至 `%LOCALAPPDATA%\GeminiChanCursors\backup_previous_cursors.json`，恢复脚本优先一键还原原方案（也支持强制重置为 Windows 默认）；
  - PowerShell 脚本采用 **UTF-8 with BOM** 编码，Windows PowerShell 5.1 零乱码零报错，且与 `Install.inf` 统一方案名为 **`Gemini Neko Cursors`**。
- **全 17 状态完整覆盖**：补齐 Windows 10/11 扩展的 **`位置选择 (Pin)`** 与 **`个人选择 (Person)`**，全部 **54 枚**文件均通过 GitHub Actions CI + Windows `LoadCursorFromFileW` 与 `GetIconInfo` 热点校验。

---

## 🎬 动态指针预览（`.ani`）

<div align="center">

| 呼吸常规彩蛋 (`01_normal_breathe.ani`) | 后台运行 (`03_working.ani`) | 忙 / 加载中 (`04_busy.ani`) | 链接选择 (`15_link.ani`) |
| :---: | :---: | :---: | :---: |
| <img src="docs/demo_normal_breathe.gif" width="136" alt="Breathing normal cursor"/> | <img src="docs/demo_working.gif" width="136" alt="Working animated cursor"/> | <img src="docs/demo_busy.gif" width="136" alt="Busy animated cursor"/> | <img src="docs/demo_link.gif" width="136" alt="Link animated cursor"/> |
| 8 帧（自定义 `rate`）<br/>静停后四角星轻闪呼吸 | 12 帧 / 15 fps<br/>旋转四角星 + 摇晃猫尾 | 16 帧 / 15 fps<br/>提亮异瞳 + 眨眼 & 猫耳轻抖 | 10 帧 / 12 fps<br/>摇动猫尾 + 四角星缎带结 |

</div>

---

## 🎨 精修前后对比

针对小尺寸（32px）实用性与角色表现力，对 **不可用、帮助选择、链接选择、忙/加载中、文本选择** 5 枚指针进行了专门打磨：

<div align="center">

![5 项细节精修前后对比](docs/comparison_before_after.png)

</div>

---

## 🚀 快速安装

### 方式一：双击安装（最推荐，小白友好）

1. 前往 [**Releases**](https://github.com/xxwl12122/gemini-neko-cursors/releases/latest) 下载最新的 `Gemini-Neko-Cursors-v1.1.2.zip` 并**完整解压**到一个普通文件夹（Release 页面同时提供 `SHA256SUMS.txt` 校验值）。
2. 双击运行 **`Install.bat`**，按提示选择：
   - 尺寸预设：`[1] 迷你 0.68` / `[2] 标准 0.78（推荐）` / `[3] 萌系大号 0.95`
   - 主指针样式：`[1] 动静结合（推荐）` / `[2] 全动态呼吸主指针（彩蛋版）`
3. 安装完成后**即时生效**，无需重启电脑，也无需管理员权限。

> 🔒 **安全提示**：首次双击网上下载的 `.bat` 可能会弹出 Windows SmartScreen 拦截，点击「**更多信息 → 仍要运行**」即可。所有脚本均完全开源透明，Release 附带 `SHA256SUMS.txt` 供校验。

### 方式二：PowerShell 命令行安装

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

# 交互向导
.\Install_Gemini_Cursors.ps1

# 或静默指定参数（例如：标准 + 呼吸动态主指针）
.\Install_Gemini_Cursors.ps1 -Size Standard -AnimatedNormal -NoPrompt
```

### 方式三：传统右键 INF 安装

1. 右键点击 [`Install.inf`](./Install.inf) → 选择「**安装**」（需要管理员权限写入 `C:\Windows\Cursors\GeminiChan`）。
2. 打开 `控制面板 → 鼠标 → 指针`，选择方案 **`Gemini Neko Cursors`** 并点击「应用」。

### ↩️ 一键恢复原有方案 / 完全卸载

双击运行 **`Restore_Default.bat`**（若检测到自动备份，默认优先还原你安装前的原指针方案；也可选择重置为 Windows 默认或**完全卸载并删除本地指针文件**），或在 PowerShell 执行：

```powershell
# 恢复安装前的原指针方案（有备份时）
.\Restore_Default_Cursors.ps1

# 强制重置为 Windows 默认指针
.\Restore_Default_Cursors.ps1 -ForceWindowsDefault -NoPrompt

# 完全卸载（恢复原方案 + 删除本地文件与注册表方案记录）
.\Restore_Default_Cursors.ps1 -CleanUninstall -NoPrompt
```

> 💡 **小贴士**：微软中文版 Windows 10/11 的「鼠标属性」面板存在一个已知的显示槽位错位 Bug（「位置选择」与「个人选择」两行的图标预览可能互换显示），本套装严格遵循 Windows 注册表标准顺序（第 16 项 `Pin`、第 17 项 `Person`）。

---

## 📋 指针完整清单（每套预设共 18 个文件）

| 文件名 | 系统状态 | 类型 | 热点 (64px) | 设计亮点 |
| --- | --- | --- | --- | --- |
| `01_normal.cur` | 常规选择（默认） | `.cur` (5档) | `(4, 4)` | 深蓝金边星芒箭头 + 迷你猫耳 + 金色星链小坠饰 |
| `01_normal_breathe.ani` | 常规选择（彩蛋） | `.ani` (8帧) | `(4, 4)` | 稳静无抖动，每 ~2.8 秒四角星轻轻流光一闪 |
| `02_help.cur` | 帮助选择 | `.cur` (5档) | `(4, 4)` | 紧凑主指针 + 高对比香槟金猫耳问号 & 四角星点 |
| `03_working.ani` | 后台运行 | `.ani` (12帧) | `(4, 4)` | 主指针 + 旋转四角星光环 + 摇晃蓬松猫尾 |
| `04_busy.ani` | 忙 / 加载中 | `.ani` (16帧) | `(32, 32)` | Q版提亮异瞳 + 自然眨眼/猫耳轻抖 + 摇尾 & 四星环绕 |
| `05_precision.cur` | 精确选择 | `.cur` (5档) | `(32, 32)` | 星象十字准星 + 中心发光星核 |
| `06_text.cur` | 文本选择 | `.cur` (5档) | `(32, 32)` | 猫耳衬线纤细工字标 + 收窄棱星装饰（不挡视线） |
| `07_handwriting.cur` | 手写 | `.cur` (5档) | `(6, 58)` | 金尖魔法星辰触控笔 + 四角星笔尾 |
| `08_unavailable.cur` | 不可用 | `.cur` (5档) | `(32, 32)` | 纯粹深蓝金边 + 蓝紫猫耳 + 玫红警示斜杠禁行标 |
| `09_size_ns.cur` | 垂直调整 | `.cur` (5档) | `(32, 32)` | 蓝金星矛双向箭头 + 中心四角星 |
| `10_size_we.cur` | 水平调整 | `.cur` (5档) | `(32, 32)` | 蓝金星矛双向箭头 + 中心四角星 |
| `11_size_nwse.cur` | 沿对角线调整 1 | `.cur` (5档) | `(32, 32)` | 蓝金星矛双向箭头 + 中心四角星 |
| `12_size_nesw.cur` | 沿对角线调整 2 | `.cur` (5档) | `(32, 32)` | 蓝金星矛双向箭头 + 中心四角星 |
| `13_move.cur` | 移动 | `.cur` (5档) | `(32, 32)` | 四向星盘罗盘箭头 + 中心四角星 |
| `14_alternate.cur` | 候选选择 | `.cur` (5档) | `(32, 4)` | 竖向星矛指针 + 护手猫耳 |
| `15_link.ani` | 链接选择 | `.ani` (10帧) | `(16, 4)` | 蓝金袖口白手套 + 摇动猫尾 + 闪烁四角星缎带结 |
| `16_pin.cur` | 位置选择 | `.cur` (5档) | `(16, 4)` | 蓝金手套指尖 + 深蓝金边四角星定位图钉 |
| `17_person.cur` | 个人选择 | `.cur` (5档) | `(16, 4)` | 蓝金手套指尖 + 猫耳金框 Q版星眼联系人徽章 |

---

## 🛠️ 自定义大小与重新构建

```powershell
# 安装构建依赖（还需本机安装 Google Chrome 用于 SVG 高清渲染）
pip install -r build/requirements.txt

# 重新生成、校验与制作 GIF
python build/generate_cursors.py --preset all   # 可选 standard / mini / large / all
python build/verify_cursors.py                  # Windows 原生 API 校验全部 54 个文件
python build/make_gifs.py                       # 重新生成 README 动图
```

---

## 📄 开源协议

本项目基于 [MIT License](./LICENSE) 开源。
