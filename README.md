<div align="center">

# ✨ Gemini Neko Cursors

**Gemini 娘 · 四角星猫耳 Windows 11 全 17 状态高分屏鼠标指针套装**

*Starlight Catgirl · 14 Static `.cur` + 3 Animated `.ani` · 32 / 48 / 64px HiDPI*

![Windows 11](https://img.shields.io/badge/Windows-11%20%2F%2010-0078D4?style=flat-square&logo=windows)
![Cursors](https://img.shields.io/badge/Cursors-17%20Complete%20Set-7C69EF?style=flat-square)
![Resolution](https://img.shields.io/badge/Resolution-32%20%2F%2048%20%2F%2064px-E5B969?style=flat-square)
![Scale](https://img.shields.io/badge/Visual%20Scale-0.78-C894FF?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-44CC88?style=flat-square)

<br/>

![Gemini Neko Cursors 17 全状态总览预览](docs/preview_sheet.png)

</div>

---

## 🌟 特色亮点

- **全 17 状态完整适配**：不仅包含经典 15 个系统状态，还补齐了 Windows 10/11 新增的 **`位置选择 (Pin)`** 与 **`个人选择 (Person)`** 扩展指针，控制面板列表不再留白。
- **混合流精致美学**：以深蓝金边（`#24224F` + 香槟金）、虹彩四角星徽记与蓝紫猫耳猫尾构建高频日常指针；在加载动画与个人选择状态融入红金异瞳 Q 版表情，可爱且不挡视线。
- **深浅双主题高对比**：所有指针均配备珍珠白外轮廓 + 深蓝靛描边，无论纯黑终端、代码编辑器还是浅色浏览器页面都能清晰锐利地辨认。
- **高分屏多分辨率无损封装**：每枚 `.cur` / `.ani` 均内含 `32×32`、`48×48`、`64×64` 无压缩 32 位 BGRA DIB 位图，热点坐标经 Windows `LoadCursorFromFileW` 与 `GetIconInfo` API 逐一校验。
- **自然手感比例 (`0.78`)**：围绕精确热点等比缩放，贴近 Windows 原生指针视觉尺寸，免管理员一键即时生效。

---

## 🎬 动态指针预览（`.ani`）

<div align="center">

| 后台运行 (`03_working.ani`) | 忙 / 加载中 (`04_busy.ani`) | 链接选择 (`15_link.ani`) |
| :---: | :---: | :---: |
| <img src="docs/demo_working.gif" width="144" alt="Working animated cursor"/> | <img src="docs/demo_busy.gif" width="144" alt="Busy animated cursor"/> | <img src="docs/demo_link.gif" width="144" alt="Link animated cursor"/> |
| 12 帧 / 15 fps<br/>旋转四角星 + 摇晃蓬松猫尾 | 16 帧 / 15 fps<br/>提亮异瞳 + 自然眨眼 & 猫耳轻抖 | 10 帧 / 12 fps<br/>摇动猫尾 + 闪烁四角星缎带结 |

</div>

---

## 🎨 精修前后对比

针对小尺寸（32px）实用性与角色表现力，对 **不可用、帮助选择、链接选择、忙/加载中、文本选择** 5 枚指针进行了专门打磨：

<div align="center">

![5 项细节精修前后对比](docs/comparison_before_after.png)

</div>

---

## 🚀 快速安装

### 方式一：PowerShell 一键安装（推荐，免管理员权限）

1. 前往 [**Releases**](../../releases) 下载最新的 `Gemini-Neko-Cursors-v1.0.0.zip` 并解压（或直接 `git clone` 本仓库）。
2. 在解压目录打开 PowerShell，执行：

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\Install_Gemini_Cursors.ps1
```

脚本会自动将指针复制到 `%LOCALAPPDATA%\GeminiChanCursors`，注册为方案 `Gemini-chan (四角星猫耳)`，并调用 `SystemParametersInfoW` **即时生效**，无需重启。

### 方式二：传统右键 INF 安装

1. 右键点击 [`Install.inf`](./Install.inf) → 选择「**安装**」（需要管理员权限写入 `C:\Windows\Cursors\GeminiChan`）。
2. 打开 `控制面板 → 鼠标 → 指针`，在方案下拉列表中选择 `Gemini-chan (Star Catgirl)` 并点击「应用」。

### ↩️ 一键恢复默认指针

```powershell
.\Restore_Default_Cursors.ps1
```

> 💡 **小贴士**：微软中文版 Windows 10/11 的「鼠标属性」面板存在一个已知的显示槽位错位 Bug（「位置选择」与「个人选择」两行的图标预览可能互换显示），本套装严格遵循 Windows 注册表标准顺序（第 16 项 `Pin`、第 17 项 `Person`）。

---

## 📋 17 指针完整清单

| 文件名 | 系统状态 | 类型 | 热点 (64px) | 设计亮点 |
| --- | --- | --- | --- | --- |
| `01_normal.cur` | 常规选择 | `.cur` | `(4, 4)` | 深蓝金边星芒箭头 + 迷你猫耳 + 金色星链小坠饰 |
| `02_help.cur` | 帮助选择 | `.cur` | `(4, 4)` | 紧凑主指针 + 高对比香槟金猫耳问号 & 四角星点 |
| `03_working.ani` | 后台运行 | `.ani` (12帧/15fps) | `(4, 4)` | 主指针 + 旋转四角星光环 + 摇晃蓬松猫尾 |
| `04_busy.ani` | 忙 / 加载中 | `.ani` (16帧/15fps) | `(32, 32)` | Q版提亮异瞳 + 自然眨眼/猫耳轻抖 + 摇尾 & 四星环绕 |
| `05_precision.cur` | 精确选择 | `.cur` | `(32, 32)` | 星象十字准星 + 中心发光星核 |
| `06_text.cur` | 文本选择 | `.cur` | `(32, 32)` | 猫耳衬线纤细工字标 + 收窄棱星装饰（不挡视线） |
| `07_handwriting.cur` | 手写 | `.cur` | `(6, 58)` | 金尖魔法星辰触控笔 + 四角星笔尾 |
| `08_unavailable.cur` | 不可用 | `.cur` | `(32, 32)` | 纯粹深蓝金边 + 蓝紫猫耳 + 玫红警示斜杠禁行标 |
| `09_size_ns.cur` | 垂直调整 | `.cur` | `(32, 32)` | 蓝金星矛双向箭头 + 中心四角星 |
| `10_size_we.cur` | 水平调整 | `.cur` | `(32, 32)` | 蓝金星矛双向箭头 + 中心四角星 |
| `11_size_nwse.cur` | 沿对角线调整 1 | `.cur` | `(32, 32)` | 蓝金星矛双向箭头 + 中心四角星 |
| `12_size_nesw.cur` | 沿对角线调整 2 | `.cur` | `(32, 32)` | 蓝金星矛双向箭头 + 中心四角星 |
| `13_move.cur` | 移动 | `.cur` | `(32, 32)` | 四向星盘罗盘箭头 + 中心四角星 |
| `14_alternate.cur` | 候选选择 | `.cur` | `(32, 4)` | 竖向星矛指针 + 护手猫耳 |
| `15_link.ani` | 链接选择 | `.ani` (10帧/12fps) | `(16, 4)` | 蓝金袖口白手套 + 摇动猫尾 + 闪烁四角星缎带结 |
| `16_pin.cur` | 位置选择 | `.cur` | `(16, 4)` | 蓝金手套指尖 + 深蓝金边四角星定位图钉 |
| `17_person.cur` | 个人选择 | `.cur` | `(16, 4)` | 蓝金手套指尖 + 猫耳金框 Q版星眼联系人徽章 |

---

## 🛠️ 自定义大小与重新构建

如果你想微调指针大小（例如改得更小 `0.70` 或更大 `0.88`），只需修改 [`build/generate_cursors.py`](./build/generate_cursors.py) 中的 `VISUAL_SCALE`（默认 `0.78`），然后运行：

```powershell
# 环境需求：Python 3 + Pillow + numpy + scipy + Google Chrome
python build/generate_cursors.py
python build/verify_cursors.py
.\Install_Gemini_Cursors.ps1
```

---

## 📄 开源协议

本项目基于 [MIT License](./LICENSE) 开源。
