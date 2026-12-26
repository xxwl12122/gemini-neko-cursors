# Gemini 娘 · 四角星猫耳 鼠标指针一键安装脚本 (Windows 11)
# 用法：在 PowerShell 中运行 .\Install_Gemini_Cursors.ps1
# 不会修改系统管理员目录，仅安装在当前用户目录并即时刷新生效。

$ErrorActionPreference = "Stop"

$SourceDir = Join-Path $PSScriptRoot "cursors"
$InstallDir = Join-Path $env:LOCALAPPDATA "GeminiChanCursors"
$SchemeName = "Gemini-chan (四角星猫耳)"

if (-not (Test-Path $SourceDir)) {
    throw "找不到指针目录：$SourceDir"
}

Write-Host "正在复制指针文件到：$InstallDir" -ForegroundColor Cyan
New-Item -ItemType Directory -Force -Path $InstallDir | Out-Null
Copy-Item -Path (Join-Path $SourceDir "*") -Destination $InstallDir -Force

# 17 个 Windows 11 完整指针映射（顺序必须严格对应 Schemes 注册表值）
$CursorMap = [ordered]@{
    "Arrow"       = "01_normal.cur"
    "Help"        = "02_help.cur"
    "AppStarting" = "03_working.ani"
    "Wait"        = "04_busy.ani"
    "Crosshair"   = "05_precision.cur"
    "IBeam"       = "06_text.cur"
    "NWPen"       = "07_handwriting.cur"
    "No"          = "08_unavailable.cur"
    "SizeNS"      = "09_size_ns.cur"
    "SizeWE"      = "10_size_we.cur"
    "SizeNWSE"    = "11_size_nwse.cur"
    "SizeNESW"    = "12_size_nesw.cur"
    "SizeAll"     = "13_move.cur"
    "UpArrow"     = "14_alternate.cur"
    "Hand"        = "15_link.ani"
    "Pin"         = "16_pin.cur"
    "Person"      = "17_person.cur"
}

$CursorKey = "HKCU:\Control Panel\Cursors"
$SchemesKey = "HKCU:\Control Panel\Cursors\Schemes"

if (-not (Test-Path $SchemesKey)) {
    New-Item -Path $SchemesKey -Force | Out-Null
}

$FullPaths = @()
foreach ($entry in $CursorMap.GetEnumerator()) {
    $targetFile = Join-Path $InstallDir $entry.Value
    if (-not (Test-Path $targetFile)) {
        throw "缺少指针文件：$targetFile"
    }
    Set-ItemProperty -Path $CursorKey -Name $entry.Key -Value $targetFile -Type ExpandString
    $FullPaths += $targetFile
}

$SchemeValue = ($FullPaths -join ",")
Set-ItemProperty -Path $SchemesKey -Name $SchemeName -Value $SchemeValue -Type ExpandString
Set-ItemProperty -Path $CursorKey -Name "(Default)" -Value $SchemeName
Set-ItemProperty -Path $CursorKey -Name "Scheme Source" -Value 1 -Type DWord

# 调用 SystemParametersInfoW(SPI_SETCURSORS = 0x0057) 让系统即时刷新鼠标指针
Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
public static class CursorRefresher {
    [DllImport("user32.dll", SetLastError = true, CharSet = CharSet.Unicode)]
    public static extern bool SystemParametersInfoW(uint uiAction, uint uiParam, IntPtr pvParam, uint fWinIni);
}
"@

$ok = [CursorRefresher]::SystemParametersInfoW(0x0057, 0, [IntPtr]::Zero, 2)
if ($ok) {
    Write-Host "安装完成！已切换为「$SchemeName」，老大可以立即体验。" -ForegroundColor Green
} else {
    Write-Warning "注册表已更新，但即时刷新返回 false。可注销重新登录或在「鼠标设置」中点击应用。"
}
