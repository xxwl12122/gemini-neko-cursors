# 一键恢复 Windows 11 / 10 默认鼠标指针
$ErrorActionPreference = "Stop"

$CursorKey = "HKCU:\Control Panel\Cursors"
$CursorNames = @(
    "Arrow", "Help", "AppStarting", "Wait", "Crosshair",
    "IBeam", "NWPen", "No", "SizeNS", "SizeWE",
    "SizeNWSE", "SizeNESW", "SizeAll", "UpArrow", "Hand",
    "Pin", "Person"
)

foreach ($name in $CursorNames) {
    Set-ItemProperty -Path $CursorKey -Name $name -Value "" -Type ExpandString
}
if (Get-ItemProperty -Path $CursorKey -Name "precisionhair" -ErrorAction SilentlyContinue) {
    Remove-ItemProperty -Path $CursorKey -Name "precisionhair" -ErrorAction SilentlyContinue
}
Set-ItemProperty -Path $CursorKey -Name "(Default)" -Value ""
Set-ItemProperty -Path $CursorKey -Name "Scheme Source" -Value 0 -Type DWord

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
    Write-Host "已恢复 Windows 默认鼠标指针！" -ForegroundColor Green
} else {
    Write-Warning "注册表已重置，如未生效请重新打开鼠标设置或注销重登。"
}
