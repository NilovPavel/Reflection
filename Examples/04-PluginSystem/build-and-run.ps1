# Собирает решение и копирует плагины в папку plugins хост-приложения
$ErrorActionPreference = "Stop"

dotnet build $PSScriptRoot -c Release

$pluginProjects = "UpperPlugin", "ReversePlugin"
$pluginsDir = "$PSScriptRoot\PluginApp\bin\Release\net10.0\plugins"
New-Item -ItemType Directory -Force $pluginsDir | Out-Null

foreach ($p in $pluginProjects) {
    Copy-Item "$PSScriptRoot\$p\bin\Release\net10.0\$p.dll" $pluginsDir -Force
}

Write-Host "`n=== Запуск хост-приложения ===" -ForegroundColor Cyan
Push-Location "$PSScriptRoot\PluginApp\bin\Release\net10.0"
try {
    dotnet .\PluginApp.dll
} finally {
    Pop-Location
}
