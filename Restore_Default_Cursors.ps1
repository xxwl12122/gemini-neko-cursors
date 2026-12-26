# Gemini Neko Cursors 一键恢复脚本 (Windows 11 / 10)
# 若存在安装前自动备份的原方案，默认优先还原原方案；也可指定 -ForceWindowsDefault 重置为系统默认。

param(
    [switch]$ForceWindowsDefault,
    [switch]$NoPrompt
)

$ErrorActionPreference = "Stop"

$CursorKey = "HKCU:\Control Panel\Cursors"
$BackupPath = Join-Path $env:LOCALAPPDATA "GeminiChanCursors\backup_previous_cursors.json"
$CursorNames = @(
    "Arrow", "Help", "AppStarting", "Wait", "Crosshair",
    "IBeam", "NWPen", "No", "SizeNS", "SizeWE",
    "SizeNWSE", "SizeNESW", "SizeAll", "UpArrow", "Hand",
    "Pin", "Person"
)

$UseBackup = $false
if ((Test-Path $BackupPath -PathType Leaf) -and (-not $ForceWindowsDefault)) {
    if ($NoPrompt) {
        $UseBackup = $true
    } else {
        Write-Host ""
        Write-Host "=== Gemini Neko Cursors 恢复向导 ===" -ForegroundColor Cyan
        Write-Host "检测到你安装前自动备份的原指针方案：" -ForegroundColor Yellow
        Write-Host "  [1] 恢复安装前的原指针方案（推荐）"
        Write-Host "  [2] 重置为 Windows 系统默认指针"
        $choice = Read-Host "输入数字 (默认 1)"
        if ($choice -ne "2") {
            $UseBackup = $true
        }
        Write-Host ""
    }
}

if (Get-ItemProperty -Path $CursorKey -Name "precisionhair" -ErrorAction SilentlyContinue) {
    Remove-ItemProperty -Path $CursorKey -Name "precisionhair" -ErrorAction SilentlyContinue
}

if ($UseBackup) {
    $Backup = Get-Content -Path $BackupPath -Raw -Encoding UTF8 | ConvertFrom-Json
    foreach ($name in $CursorNames) {
        $val = ""
        if ($Backup.Cursors.PSObject.Properties.Name -contains $name) {
            $val = [string]$Backup.Cursors.$name
        }
        Set-ItemProperty -Path $CursorKey -Name $name -Value $val -Type ExpandString
    }
    $defName = if ($null -eq $Backup.Default) { "" } else { [string]$Backup.Default }
    $srcVal = if ($null -eq $Backup.SchemeSource) { 0 } else { [int]$Backup.SchemeSource }
    Set-ItemProperty -Path $CursorKey -Name "(Default)" -Value $defName
    Set-ItemProperty -Path $CursorKey -Name "Scheme Source" -Value $srcVal -Type DWord
    $ResultMsg = if ($defName) { "已还原安装前的指针方案「$defName」！" } else { "已还原安装前的指针配置！" }
} else {
    foreach ($name in $CursorNames) {
        Set-ItemProperty -Path $CursorKey -Name $name -Value "" -Type ExpandString
    }
    Set-ItemProperty -Path $CursorKey -Name "(Default)" -Value ""
    Set-ItemProperty -Path $CursorKey -Name "Scheme Source" -Value 0 -Type DWord
    $ResultMsg = "已重置为 Windows 默认鼠标指针！"
}

Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
public static class CursorRefresherRestore {
    [DllImport("user32.dll", SetLastError = true, CharSet = CharSet.Unicode)]
    public static extern bool SystemParametersInfoW(uint uiAction, uint uiParam, IntPtr pvParam, uint fWinIni);
}
"@

$ok = [CursorRefresherRestore]::SystemParametersInfoW(0x0057, 0, [IntPtr]::Zero, 2)
if ($ok) {
    Write-Host $ResultMsg -ForegroundColor Green
} else {
    Write-Warning "注册表已更新，如未生效请重新打开鼠标设置或注销重登。"
}
